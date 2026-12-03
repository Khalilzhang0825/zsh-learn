#!/usr/bin/env python3
"""Zero-dependency Seam 2 HTML Interactive Teaching Aid contract checker (Python 3.9+ stdlib + node --check)."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple


VOID_ELEMENTS: Set[str] = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "param",
    "source",
    "track",
    "wbr",
}

# Verified WCAG 2.1 AA token contract from spec.md §5
REQUIRED_TOKENS: Dict[str, Optional[Set[str]]] = {
    "--bg": {"#ffffff", "#fff"},
    "--bg-subtle": {"#f7f7f5"},
    "--bg-stage": {"#fafaf8"},
    "--ink": {"#171715"},
    "--ink-secondary": {"#4e4e48"},
    "--ink-muted": {"#64645c"},
    "--border": {"#e5e5df"},
    "--border-strong": {"#c8c8be"},
    "--blue": {"#006ba6"},
    "--blue-bg": {"#eef6fb"},
    "--green": {"#007554"},
    "--green-bg": {"#edf8f4"},
    "--orange": {"#945700"},
    "--orange-bg": {"#fdf6e9"},
    "--orange-stroke": {"#c97a00"},
    "--red": {"#b84200"},
    "--red-bg": {"#fdf1ec"},
    "--serif": None,
    "--sans": None,
    "--mono": None,
    "--ease-out": None,
}

EXTERNAL_URL_PREFIX_RE = re.compile(r"^\s*(?:https?:)?//", re.IGNORECASE)
CSS_COMMENT_RE = re.compile(r"/\*[\s\S]*?\*/")
HTML_COMMENT_RE = re.compile(r"<!--[\s\S]*?-->")

# JS comment stripper that preserves single, double, and template strings
JS_TOKEN_RE = re.compile(
    r"""
    (?P<string>'(?:\\.|[^'\\])*'|"(?:\\.|[^"\\])*"|`(?:\\.|[^`\\])*`)
    |(?P<block_comment>/\*[\s\S]*?\*/)
    |(?P<line_comment>//[^\n]*)
    """,
    re.VERBOSE,
)

# Gen-1 dark purple-blue gradient detection
PURPLE_GRADIENT_RE = re.compile(
    r"(?:linear|radial|conic)-gradient\s*\([^)]*"
    r"(?:#(?:667eea|764ba2|6366f1|4f46e5|7c3aed|8b5cf6|a855f7|9333ea|5b21b6|312e81|1e1b4b|4338ca|6d28d9|581c87)"
    r"|\b(?:purple|indigo|violet|blueviolet|rebeccapurple|darkslateblue|mediumpurple)\b)",
    re.IGNORECASE,
)


def strip_js_comments(js_code: str) -> str:
    """Strip // and /* */ comments from JS while preserving string and template literals."""
    def _replace(match: re.Match) -> str:
        if match.group("string") is not None:
            return match.group("string")
        return "\n" if match.group("block_comment") and "\n" in match.group("block_comment") else ""

    return JS_TOKEN_RE.sub(_replace, js_code)


class AidHTMLParser(HTMLParser):
    """Single-pass HTML parser extracting structure, IDs, styles, scripts, and range slider ancestors."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.html_ids: Set[str] = set()
        self.external_refs: List[str] = []
        self.styles: List[str] = []
        self.inline_scripts: List[str] = []
        self.range_slider_ids: Set[str] = set()
        self.range_ancestor_ids: Set[str] = set()
        self.has_range_slider: bool = False
        self.border_l4_count: int = 0
        self.declared_layout: Optional[str] = None

        self._stack: List[Tuple[str, Optional[str]]] = []
        self._in_style: bool = False
        self._in_script: bool = False
        self._script_is_inline_js: bool = False
        self._buf: List[str] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        tag_l = tag.lower()
        attr_map: Dict[str, str] = {}
        for k, v in attrs:
            if k is not None:
                attr_map[k.lower()] = v or ""

        elem_id = attr_map.get("id", "").strip() or None
        if elem_id:
            self.html_ids.add(elem_id)

        if tag_l in ("html", "body") and "data-layout" in attr_map:
            self.declared_layout = attr_map["data-layout"].strip().lower()

        classes = attr_map.get("class", "").split()
        if "border-l-4" in classes:
            self.border_l4_count += 1

        # External resource checks on tags
        if tag_l == "script" and "src" in attr_map:
            src = attr_map["src"]
            if EXTERNAL_URL_PREFIX_RE.match(src):
                self.external_refs.append(f"<script src=\"{src}\">")
        elif tag_l == "link" and "href" in attr_map:
            href = attr_map["href"]
            if EXTERNAL_URL_PREFIX_RE.match(href):
                self.external_refs.append(f"<link href=\"{href}\">")
        elif tag_l in ("img", "iframe", "source", "audio", "video") and "src" in attr_map:
            src = attr_map["src"]
            if EXTERNAL_URL_PREFIX_RE.match(src):
                self.external_refs.append(f"<{tag_l} src=\"{src}\">")

        # Track <input type="range"> and its ancestor IDs
        if tag_l == "input" and attr_map.get("type", "").strip().lower() == "range":
            self.has_range_slider = True
            if elem_id:
                self.range_slider_ids.add(elem_id)
            for _, anc_id in self._stack:
                if anc_id:
                    self.range_ancestor_ids.add(anc_id)

        if tag_l == "style":
            self._in_style = True
            self._buf = []
        elif tag_l == "script":
            self._in_script = True
            self._buf = []
            stype = attr_map.get("type", "").strip().lower()
            is_js_type = stype in ("", "text/javascript", "application/javascript", "module")
            self._script_is_inline_js = ("src" not in attr_map) and is_js_type

        if tag_l not in VOID_ELEMENTS:
            self._stack.append((tag_l, elem_id))

    def handle_startendtag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        self.handle_starttag(tag, attrs)
        tag_l = tag.lower()
        if tag_l not in VOID_ELEMENTS and self._stack and self._stack[-1][0] == tag_l:
            self._stack.pop()
            if tag_l == "style":
                self._in_style = False
            elif tag_l == "script":
                self._in_script = False

    def handle_endtag(self, tag: str) -> None:
        tag_l = tag.lower()
        if tag_l == "style" and self._in_style:
            self.styles.append("".join(self._buf))
            self._in_style = False
            self._buf = []
        elif tag_l == "script" and self._in_script:
            if self._script_is_inline_js:
                code = "".join(self._buf)
                if code.strip():
                    self.inline_scripts.append(code)
            self._in_script = False
            self._script_is_inline_js = False
            self._buf = []

        # Pop matching open tag
        for i in range(len(self._stack) - 1, -1, -1):
            if self._stack[i][0] == tag_l:
                del self._stack[i:]
                break

    def handle_data(self, data: str) -> None:
        if self._in_style or self._in_script:
            self._buf.append(data)


def check_external_urls(parser: AidHTMLParser, raw_css: str) -> List[str]:
    """Check 1: Zero external network/CDN/font URLs."""
    errors: List[str] = []
    for ref in parser.external_refs:
        errors.append(f"external_urls: forbidden external resource {ref}")

    css_clean = CSS_COMMENT_RE.sub("", raw_css)
    for m in re.finditer(r"@import\s+(?:url\s*\(\s*)?['\"]?((?:https?:)?//[^'\"\s)]+)", css_clean, re.IGNORECASE):
        errors.append(f"external_urls: forbidden CSS @import '{m.group(1)}'")
    for m in re.finditer(r"url\s*\(\s*['\"]?((?:https?:)?//[^'\"\s)]+)", css_clean, re.IGNORECASE):
        errors.append(f"external_urls: forbidden CSS url('{m.group(1)}')")
    return errors


def check_js_syntax(inline_scripts: List[str]) -> List[str]:
    """Check 2: Extracted inline <script> passes node --check."""
    errors: List[str] = []
    for idx, code in enumerate(inline_scripts, start=1):
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=True) as tmp:
            tmp.write(code)
            tmp.flush()
            proc = subprocess.run(
                ["node", "--check", tmp.name],
                capture_output=True,
                text=True,
                check=False,
            )
            if proc.returncode != 0:
                detail = (proc.stderr or proc.stdout).strip().splitlines()
                summary = " | ".join(detail[:3]) if detail else "syntax error"
                errors.append(f"js_syntax: inline <script> #{idx} failed node --check: {summary}")
    return errors


def check_dom_id_integrity(html_ids: Set[str], inline_scripts: List[str]) -> List[str]:
    """Check 3: Static DOM ID integrity for literal getElementById / querySelector('#id')."""
    errors: List[str] = []
    combined_js = "\n".join(strip_js_comments(s) for s in inline_scripts)

    # Also allow literal id="..." defined inside JS template markup (e.g., tab-rendered panels)
    known_ids: Set[str] = set(html_ids)
    for m in re.finditer(r"""\bid\s*=\s*(['"])([A-Za-z_][A-Za-z0-9_-]*)\1""", combined_js):
        known_ids.add(m.group(2))

    referenced: Set[str] = set()
    for m in re.finditer(r"""getElementById\s*\(\s*(['"])([A-Za-z_][A-Za-z0-9_-]*)\1\s*\)""", combined_js):
        referenced.add(m.group(2))
    for m in re.finditer(
        r"""querySelector(?:All)?\s*\(\s*(['"])#([A-Za-z_][A-Za-z0-9_-]*)(?:[\s,\[.:>+~'"])""",
        combined_js,
    ):
        referenced.add(m.group(2))

    missing = sorted(referenced - known_ids)
    for dom_id in missing:
        errors.append(f"dom_id_integrity: JS references '#{dom_id}' but no matching id=\"{dom_id}\" exists in HTML")
    return errors


def check_svg_marker_safety(html_text: str) -> List[str]:
    """Check 4: No fill='currentColor' or stroke='currentColor' inside <defs> or <marker>."""
    errors: List[str] = []
    cleaned = HTML_COMMENT_RE.sub("", html_text)
    blocks: List[Tuple[str, str]] = []
    for m in re.finditer(r"<defs\b[^>]*>([\s\S]*?)</defs>", cleaned, re.IGNORECASE):
        blocks.append(("<defs>", m.group(1)))
    for m in re.finditer(r"<marker\b[^>]*>([\s\S]*?)</marker>", cleaned, re.IGNORECASE):
        blocks.append(("<marker>", m.group(1)))

    cc_re = re.compile(
        r"""(?:fill|stroke)\s*(?:=\s*['"]\s*currentColor\s*['"]|:\s*currentColor\b)""",
        re.IGNORECASE,
    )
    reported = False
    for tag_name, body in blocks:
        if cc_re.search(body) and not reported:
            errors.append(
                f"svg_marker_safety: forbidden currentColor inside {tag_name}; define explicit colored SVG <marker> IDs"
            )
            reported = True
    return errors


def _strip_at_rules(css_clean: str) -> str:
    """Remove @media / @supports blocks so top-level :root token inspection ignores nested rules."""
    out: List[str] = []
    idx = 0
    for m in re.finditer(r"@(?:media|supports)\b[^{]*\{", css_clean, re.IGNORECASE):
        if m.start() < idx:
            continue
        out.append(css_clean[idx : m.start()])
        block = _extract_balanced_block(css_clean, m.end() - 1)
        idx = m.end() - 1 + len(block)
    out.append(css_clean[idx:])
    return "".join(out)


def check_tokens_and_print(raw_css: str) -> List[str]:
    """Check 5: Presence of verified WCAG AA :root tokens, Latin-first stacks, tabular-nums, and @media print."""
    errors: List[str] = []
    css_clean = CSS_COMMENT_RE.sub("", raw_css)
    top_level_css = _strip_at_rules(css_clean)

    root_blocks = re.findall(r":root\s*\{([^}]*)\}", top_level_css, re.IGNORECASE | re.DOTALL)
    if not root_blocks:
        errors.append("tokens_and_print: missing :root CSS token block")
    else:
        root_body = "\n".join(root_blocks)
        declared: Dict[str, str] = {}
        for m in re.finditer(r"(--[a-z0-9-]+)\s*:\s*([^;]+);", root_body, re.IGNORECASE):
            declared[m.group(1).lower()] = m.group(2).strip()

        missing_tokens: List[str] = []
        wrong_tokens: List[str] = []
        for token, expected_vals in REQUIRED_TOKENS.items():
            if token not in declared:
                missing_tokens.append(token)
            elif expected_vals is not None:
                actual = declared[token].lower()
                if actual not in expected_vals:
                    wrong_tokens.append(f"{token}={actual} (expected {'/'.join(sorted(expected_vals))})")

        if missing_tokens:
            errors.append(f"tokens_and_print: missing required :root tokens: {', '.join(missing_tokens)}")
        if wrong_tokens:
            errors.append(f"tokens_and_print: unverified :root token values: {', '.join(wrong_tokens)}")

        # Latin-first bilingual font stack check
        serif_val = declared.get("--serif", "")
        if serif_val:
            latin_idx = min(
                [idx for idx in (serif_val.lower().find("iowan"), serif_val.lower().find("georgia")) if idx != -1]
                or [len(serif_val)]
            )
            cjk_idx = min(
                [idx for idx in (serif_val.lower().find("songti"), serif_val.lower().find("noto serif cjk")) if idx != -1]
                or [len(serif_val)]
            )
            if cjk_idx < latin_idx:
                errors.append("tokens_and_print: --serif must list Latin serif fonts before CJK fonts")

        sans_val = declared.get("--sans", "")
        if sans_val:
            latin_idx = min(
                [idx for idx in (sans_val.lower().find("-apple-system"), sans_val.lower().find("segoe ui")) if idx != -1]
                or [len(sans_val)]
            )
            cjk_idx = min(
                [idx for idx in (sans_val.lower().find("pingfang"), sans_val.lower().find("microsoft yahei")) if idx != -1]
                or [len(sans_val)]
            )
            if cjk_idx < latin_idx:
                errors.append("tokens_and_print: --sans must list Latin system sans fonts before CJK fonts")

    if not re.search(r"@media\s+print\b", css_clean, re.IGNORECASE):
        errors.append("tokens_and_print: missing @media print stylesheet block")

    if not re.search(r"font-variant-numeric\s*:\s*[^;]*tabular-nums", css_clean, re.IGNORECASE):
        errors.append("tokens_and_print: missing font-variant-numeric: tabular-nums for numeric controls/metrics")

    return errors


def check_anti_ai_slop(parser: AidHTMLParser, raw_css: str, html_text: str) -> List[str]:
    """Check 6: Absence of Gen-1/Gen-2 visual clichés and auto dark-mode inversion."""
    errors: List[str] = []
    css_clean = CSS_COMMENT_RE.sub("", raw_css)
    html_clean = HTML_COMMENT_RE.sub("", html_text)

    if re.search(r"@media\s*[^{]*prefers-color-scheme\s*:\s*dark", css_clean, re.IGNORECASE):
        errors.append("anti_ai_slop: forbidden auto dark-mode inversion via @media (prefers-color-scheme: dark)")

    if re.search(r"#f4f1ea\b", css_clean, re.IGNORECASE) or re.search(r"#f4f1ea\b", html_clean, re.IGNORECASE):
        errors.append("anti_ai_slop: forbidden Gen-2 warm-beige cliché (#F4F1EA)")

    if PURPLE_GRADIENT_RE.search(css_clean) or re.search(r"from-(?:purple|indigo|violet)-\d+", html_clean):
        errors.append("anti_ai_slop: forbidden Gen-1 dark purple-blue gradient cliché")

    css_thick_left = len(re.findall(r"border-left\s*:\s*(?:[4-9]|\d{2,})px", css_clean, re.IGNORECASE))
    if parser.border_l4_count >= 3 or css_thick_left >= 3:
        errors.append(
            f"anti_ai_slop: excessive border-l-4 / thick left-border card overuse "
            f"(border-l-4={parser.border_l4_count}, css={css_thick_left})"
        )

    return errors


def _extract_balanced_block(text: str, open_brace_idx: int) -> str:
    """Return substring inside balanced {...} starting at open_brace_idx."""
    depth = 0
    in_str: Optional[str] = None
    escaped = False
    for idx in range(open_brace_idx, len(text)):
        ch = text[idx]
        if in_str:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == in_str:
                in_str = None
            continue
        if ch in ("'", '"', "`"):
            in_str = ch
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[open_brace_idx : idx + 1]
    return text[open_brace_idx:]


def _collect_js_functions(js_clean: str) -> Dict[str, str]:
    """Extract named JS function bodies (`function foo(...) { ... }` and `const foo = (...) => { ... }`)."""
    funcs: Dict[str, str] = {}
    for m in re.finditer(r"\bfunction\s+([A-Za-z_$][A-Za-z0-9_$]*)\s*\([^)]*\)\s*\{", js_clean):
        funcs[m.group(1)] = _extract_balanced_block(js_clean, m.end() - 1)
    for m in re.finditer(
        r"\b(?:const|let|var)\s+([A-Za-z_$][A-Za-z0-9_$]*)\s*=\s*(?:\([^)]*\)|[A-Za-z_$][A-Za-z0-9_$]*)\s*=>\s*\{",
        js_clean,
    ):
        funcs[m.group(1)] = _extract_balanced_block(js_clean, m.end() - 1)
    return funcs


def _find_var_to_dom_id(js_clean: str) -> Dict[str, str]:
    """Map JS variable names assigned via getElementById/querySelector('#id') to their DOM IDs."""
    mapping: Dict[str, str] = {}
    for m in re.finditer(
        r"""\b(?:const|let|var)\s+([A-Za-z_$][A-Za-z0-9_$]*)\s*=\s*document\.getElementById\s*\(\s*(['"])([A-Za-z_][A-Za-z0-9_-]*)\2\s*\)""",
        js_clean,
    ):
        mapping[m.group(1)] = m.group(3)
    for m in re.finditer(
        r"""\b(?:const|let|var)\s+([A-Za-z_$][A-Za-z0-9_$]*)\s*=\s*document\.querySelector\s*\(\s*(['"])#([A-Za-z_][A-Za-z0-9_-]*)\2\s*\)""",
        js_clean,
    ):
        mapping[m.group(1)] = m.group(3)
    return mapping


def _detect_layout(parser: AidHTMLParser, raw_css: str, requested: str) -> str:
    """Resolve effective layout mode (`essay-flow` or `split-lab`)."""
    if requested != "auto":
        return requested
    if parser.declared_layout in ("essay-flow", "split-lab"):
        return parser.declared_layout
    css_clean = CSS_COMMENT_RE.sub("", raw_css)
    if re.search(r"@media\s*[^{]*min-width\s*:\s*960px", css_clean, re.IGNORECASE) and "42%" in css_clean and "58%" in css_clean:
        return "split-lab"
    return "essay-flow"


def check_layout_and_slider_hygiene(
    parser: AidHTMLParser, raw_css: str, inline_scripts: List[str], requested_layout: str
) -> Tuple[str, List[str]]:
    """Check 7: Layout-specific responsive breakpoints + non-destructive slider input handler check."""
    errors: List[str] = []
    css_clean = CSS_COMMENT_RE.sub("", raw_css)
    layout = _detect_layout(parser, raw_css, requested_layout)

    if layout == "essay-flow":
        if not re.search(r"max-width\s*:\s*660px", css_clean, re.IGNORECASE):
            errors.append("layout_and_slider_hygiene: Essay Flow requires a 660px reading column (max-width: 660px)")
        if not re.search(r"@media\s*[^{]*min-width\s*:\s*1080px", css_clean, re.IGNORECASE):
            errors.append(
                "layout_and_slider_hygiene: Essay Flow requires @media (min-width: 1080px) floating margin sidenote breakpoint"
            )
    elif layout == "split-lab":
        if not re.search(r"@media\s*[^{]*min-width\s*:\s*960px", css_clean, re.IGNORECASE):
            errors.append("layout_and_slider_hygiene: Split Lab requires @media (min-width: 960px) two-pane breakpoint")
        if not ("42%" in css_clean and "58%" in css_clean):
            errors.append("layout_and_slider_hygiene: Split Lab requires 42% / 58% two-pane grid split")
        if not re.search(r"position\s*:\s*sticky", css_clean, re.IGNORECASE):
            errors.append("layout_and_slider_hygiene: Split Lab requires a sticky right workbench pane (position: sticky)")

    # Non-destructive slider input handler check
    if parser.has_range_slider and inline_scripts:
        js_clean = "\n".join(strip_js_comments(s) for s in inline_scripts)
        funcs = _collect_js_functions(js_clean)
        var_to_id = _find_var_to_dom_id(js_clean)

        # Gather bodies executed on 'input' events (inline callbacks + direct helper calls)
        handler_bodies: List[str] = []
        for m in re.finditer(r"""addEventListener\s*\(\s*(['"])input\1\s*,\s*""", js_clean):
            rest = js_clean[m.end() :]
            fn_ref = re.match(r"([A-Za-z_$][A-Za-z0-9_$]*)\s*[,)]", rest)
            if fn_ref and fn_ref.group(1) in funcs:
                handler_bodies.append(funcs[fn_ref.group(1)])
                continue
            brace_pos = rest.find("{")
            paren_pos = rest.find(")")
            # Handle arrow function without braces: (e) => render(e.target.value)
            arrow_match = re.match(r"(?:\([^)]*\)|[A-Za-z_$][A-Za-z0-9_$]*)\s*=>\s*([A-Za-z_$][A-Za-z0-9_$]*)\s*\(", rest)
            if arrow_match and (brace_pos == -1 or arrow_match.end() < brace_pos):
                called = arrow_match.group(1)
                if called in funcs:
                    handler_bodies.append(funcs[called])
                continue
            if brace_pos != -1 and (paren_pos == -1 or brace_pos < paren_pos + 80):
                body = _extract_balanced_block(rest, brace_pos)
                handler_bodies.append(body)
                for call_m in re.finditer(r"\b([A-Za-z_$][A-Za-z0-9_$]*)\s*\(", body):
                    callee = call_m.group(1)
                    if callee in funcs:
                        handler_bodies.append(funcs[callee])

        for m in re.finditer(r"\.oninput\s*=\s*", js_clean):
            rest = js_clean[m.end() :]
            brace_pos = rest.find("{")
            if brace_pos != -1:
                body = _extract_balanced_block(rest, brace_pos)
                handler_bodies.append(body)
                for call_m in re.finditer(r"\b([A-Za-z_$][A-Za-z0-9_$]*)\s*\(", body):
                    if call_m.group(1) in funcs:
                        handler_bodies.append(funcs[call_m.group(1)])

        destructive_found = False
        for body in handler_bodies:
            if destructive_found:
                break
            # Case A: Direct body/parent innerHTML rebuild
            if re.search(
                r"(?:document\.body|parentElement|parentNode|closest\s*\([^)]*\))\s*\.\s*(?:innerHTML|outerHTML)\s*=",
                body,
            ):
                errors.append(
                    "layout_and_slider_hygiene: destructive parent/body innerHTML assignment inside range input handler"
                )
                destructive_found = True
                break
            # Case B: innerHTML assignment re-emitting an <input ... type="range">
            for ih_m in re.finditer(r"\.\s*(?:innerHTML|outerHTML)\s*=\s*([^;]+)", body):
                rhs = ih_m.group(1)
                if re.search(r"<input[^>]*type\s*=\s*['\"]?range", rhs, re.IGNORECASE):
                    errors.append(
                        "layout_and_slider_hygiene: destructive innerHTML rebuild re-creating <input type='range'> inside input handler"
                    )
                    destructive_found = True
                    break
            if destructive_found:
                break
            # Case C: innerHTML assignment on an element ID that is an ancestor of a range slider
            for target_m in re.finditer(r"([A-Za-z_$][A-Za-z0-9_$]*)\s*\.\s*(?:innerHTML|outerHTML)\s*=", body):
                var_name = target_m.group(1)
                target_id = var_to_id.get(var_name)
                if target_id and (target_id in parser.range_ancestor_ids or target_id in parser.range_slider_ids):
                    errors.append(
                        f"layout_and_slider_hygiene: destructive innerHTML update on slider ancestor '#{target_id}' inside input handler"
                    )
                    destructive_found = True
                    break
            if destructive_found:
                break
            for direct_m in re.finditer(
                r"""document\.(?:getElementById\s*\(\s*(['"])([A-Za-z_][A-Za-z0-9_-]*)\1\s*\)|querySelector\s*\(\s*(['"])#([A-Za-z_][A-Za-z0-9_-]*)\3\s*\))\s*\.\s*(?:innerHTML|outerHTML)\s*=""",
                body,
            ):
                target_id = direct_m.group(2) or direct_m.group(4)
                if target_id and (target_id in parser.range_ancestor_ids or target_id in parser.range_slider_ids):
                    errors.append(
                        f"layout_and_slider_hygiene: destructive innerHTML update on slider ancestor '#{target_id}' inside input handler"
                    )
                    destructive_found = True
                    break

    return layout, errors


def check_html_file(path: Path, layout: str = "auto") -> Dict[str, object]:
    """Run all 7 Seam 2 contract checks against a single standalone HTML file."""
    html_text = path.read_text(encoding="utf-8")
    parser = AidHTMLParser()
    parser.feed(html_text)
    parser.close()

    raw_css = "\n".join(parser.styles)

    failures: List[str] = []
    failures.extend(check_external_urls(parser, raw_css))
    failures.extend(check_js_syntax(parser.inline_scripts))
    failures.extend(check_dom_id_integrity(parser.html_ids, parser.inline_scripts))
    failures.extend(check_svg_marker_safety(html_text))
    failures.extend(check_tokens_and_print(raw_css))
    failures.extend(check_anti_ai_slop(parser, raw_css, html_text))
    effective_layout, layout_errors = check_layout_and_slider_hygiene(
        parser, raw_css, parser.inline_scripts, layout
    )
    failures.extend(layout_errors)

    return {
        "file": str(path),
        "layout": effective_layout,
        "passed": len(failures) == 0,
        "failures": failures,
    }


def run_self_test(repo_root: Path) -> int:
    """Verify Essay Flow and Split Lab starters pass and every negative fixture fails with its exact check ID."""
    test_failures: List[str] = []
    checks_run = 0

    starter_templates: List[Tuple[str, str]] = [
        ("aid-essay-flow.html", "essay-flow"),
        ("aid-split-lab.html", "split-lab"),
    ]
    for tpl_name, expected_layout in starter_templates:
        tpl_path = repo_root / "templates" / tpl_name
        checks_run += 1
        if not tpl_path.exists():
            test_failures.append(f"positive template missing: {tpl_path}")
            continue
        for mode in (expected_layout, "auto"):
            res = check_html_file(tpl_path, layout=mode)
            if not res["passed"]:
                test_failures.append(
                    f"templates/{tpl_name} failed under --layout {mode}: {res['failures']}"
                )
            elif res["layout"] != expected_layout:
                test_failures.append(
                    f"templates/{tpl_name} resolved layout='{res['layout']}' under --layout {mode}, expected '{expected_layout}'"
                )

    fixtures_dir = repo_root / "scripts" / "fixtures"
    expected_negatives: List[Tuple[str, str, str]] = [
        ("neg-cdn-leak.html", "essay-flow", "external_urls"),
        ("neg-js-syntax.html", "essay-flow", "js_syntax"),
        ("neg-missing-dom-id.html", "essay-flow", "dom_id_integrity"),
        ("neg-defs-currentcolor.html", "essay-flow", "svg_marker_safety"),
        ("neg-gen2-beige-cliche.html", "essay-flow", "anti_ai_slop"),
        ("neg-gen1-slop.html", "essay-flow", "anti_ai_slop"),
        ("neg-auto-dark-media.html", "essay-flow", "anti_ai_slop"),
        ("neg-destructive-slider.html", "essay-flow", "layout_and_slider_hygiene"),
        ("neg-missing-tokens-print.html", "essay-flow", "tokens_and_print"),
        ("neg-split-lab-breakpoint.html", "split-lab", "layout_and_slider_hygiene"),
    ]

    for fname, layout_mode, expected_check in expected_negatives:
        checks_run += 1
        fpath = fixtures_dir / fname
        if not fpath.exists():
            test_failures.append(f"missing negative fixture: {fpath}")
            continue
        res = check_html_file(fpath, layout=layout_mode)
        fails: List[str] = res["failures"]  # type: ignore[assignment]
        if res["passed"]:
            test_failures.append(f"{fname}: expected failure '{expected_check}', but checker passed")
            continue
        matched = [f for f in fails if f.startswith(expected_check + ":")]
        unexpected = [f for f in fails if not f.startswith(expected_check + ":")]
        if not matched:
            test_failures.append(f"{fname}: expected '{expected_check}', got {fails}")
        if unexpected:
            test_failures.append(f"{fname}: unexpected extra failures outside '{expected_check}': {unexpected}")

    if test_failures:
        print("SEAM 2 SELF-TEST FAILED:")
        for item in test_failures:
            print(f"  - {item}")
        return 1

    print(
        f"SEAM 2 SELF-TEST PASSED ({checks_run}/{checks_run} checks green: "
        f"{len(starter_templates)} starter templates + {len(expected_negatives)} negative fixtures)"
    )
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Seam 2 black-box contract checker for zsh-learn Interactive Teaching Aids"
    )
    parser.add_argument("file", nargs="?", type=Path, help="Path to standalone HTML teaching aid")
    parser.add_argument(
        "--layout",
        choices=["auto", "essay-flow", "split-lab"],
        default="auto",
        help="Layout contract to verify (default: auto)",
    )
    parser.add_argument("--self-test", action="store_true", help="Run starter template & negative fixture self-test")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Repository root for --self-test")

    args = parser.parse_args(argv)
    if args.self_test:
        return run_self_test(args.root)

    if not args.file:
        parser.print_help()
        return 2

    if not args.file.exists():
        print(f"FAIL | file not found: {args.file}")
        return 1

    res = check_html_file(args.file, layout=args.layout)
    status = "PASS" if res["passed"] else "FAIL"
    print(f"{status} | layout={res['layout']} | file={res['file']}")
    for fail in res["failures"]:  # type: ignore[union-attr]
        print(f"  - {fail}")
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
