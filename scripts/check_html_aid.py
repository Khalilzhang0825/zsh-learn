#!/usr/bin/env python3
"""Zero-dependency Seam 2 HTML Interactive Teaching Aid contract checker (Python 3.9+ stdlib + node --check)."""

from __future__ import annotations

import argparse
import math
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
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

SVG_VISIBLE_ELEMENTS: Set[str] = {
    "rect",
    "circle",
    "ellipse",
    "line",
    "polyline",
    "polygon",
    "path",
    "text",
    "use",
    "image",
    "foreignobject",
}

SVG_NON_RENDERED_CONTAINERS: Set[str] = {
    "defs",
    "marker",
    "symbol",
    "clippath",
    "mask",
    "pattern",
    "lineargradient",
    "radialgradient",
    "filter",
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
        self.overview_svgs: List[Dict[str, object]] = []

        self._stack: List[Tuple[str, Optional[str]]] = []
        self._active_overview_svg: Optional[Dict[str, object]] = None
        self._active_overview_svg_stack_idx: Optional[int] = None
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

        if (
            self._active_overview_svg is not None
            and self._active_overview_svg_stack_idx is not None
            and tag_l in SVG_VISIBLE_ELEMENTS
        ):
            inner_ancestors = self._stack[self._active_overview_svg_stack_idx + 1 :]
            if not any(anc_tag in SVG_NON_RENDERED_CONTAINERS for anc_tag, _ in inner_ancestors):
                self._active_overview_svg["graphic_count"] = (
                    int(self._active_overview_svg["graphic_count"]) + 1  # type: ignore[arg-type]
                )

        if tag_l == "svg" and attr_map.get("data-role", "").strip().lower() == "overview-svg":
            entry: Dict[str, object] = {
                "viewbox": attr_map.get("viewbox", "").strip(),
                "graphic_count": 0,
            }
            self.overview_svgs.append(entry)
            if self._active_overview_svg is None:
                self._active_overview_svg = entry
                self._active_overview_svg_stack_idx = len(self._stack)

        if tag_l not in VOID_ELEMENTS:
            self._stack.append((tag_l, elem_id))

    def handle_startendtag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        self.handle_starttag(tag, attrs)
        tag_l = tag.lower()
        if tag_l not in VOID_ELEMENTS and self._stack and self._stack[-1][0] == tag_l:
            self._stack.pop()
            if (
                self._active_overview_svg_stack_idx is not None
                and len(self._stack) <= self._active_overview_svg_stack_idx
            ):
                self._active_overview_svg = None
                self._active_overview_svg_stack_idx = None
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
        if (
            self._active_overview_svg_stack_idx is not None
            and len(self._stack) <= self._active_overview_svg_stack_idx
        ):
            self._active_overview_svg = None
            self._active_overview_svg_stack_idx = None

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
            try:
                proc = subprocess.run(
                    ["node", "--check", tmp.name],
                    capture_output=True,
                    text=True,
                    check=False,
                )
            except FileNotFoundError:
                errors.append(
                    "js_syntax: 'node' executable not found on PATH; install Node.js to validate inline <script> syntax"
                )
                break
            if proc.returncode != 0:
                detail = (proc.stderr or proc.stdout).strip().splitlines()
                summary = " | ".join(detail[:3]) if detail else "syntax error"
                errors.append(f"js_syntax: inline <script> #{idx} failed node --check: {summary}")
    return errors


def check_dom_id_integrity(html_ids: Set[str], inline_scripts: List[str]) -> List[str]:
    """Check 3: Static DOM ID integrity for literal getElementById / querySelector('#id')."""
    errors: List[str] = []
    combined_js = "\n".join(strip_js_comments(s) for s in inline_scripts)

    # Also allow literal id="..." defined inside HTML tags in JS template markup (e.g., tab-rendered panels)
    known_ids: Set[str] = set(html_ids)
    for m in re.finditer(r"""<[A-Za-z][^>]*\bid\s*=\s*(['"])([A-Za-z_][A-Za-z0-9_-]*)\1""", combined_js):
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
        declared: Dict[str, str] = {}
        for block in root_blocks:
            for m in re.finditer(r"(--[a-z0-9-]+)\s*:\s*([^;}]+)(?:;|$)", block, re.IGNORECASE):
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


def _extract_js_expr(text: str, stop_on_comma: bool) -> str:
    """Extract a single JS expression up to a statement/argument boundary, respecting strings and nesting."""
    depth_paren = 0
    depth_brace = 0
    depth_bracket = 0
    in_str: Optional[str] = None
    escaped = False
    start = 0
    while start < len(text) and text[start].isspace():
        start += 1
    for idx in range(start, len(text)):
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
        elif ch == "(":
            depth_paren += 1
        elif ch == ")":
            if depth_paren == 0:
                return text[start:idx]
            depth_paren -= 1
        elif ch == "{":
            depth_brace += 1
        elif ch == "}":
            if depth_brace == 0:
                return text[start:idx]
            depth_brace -= 1
        elif ch == "[":
            depth_bracket += 1
        elif ch == "]":
            if depth_bracket == 0:
                return text[start:idx]
            depth_bracket -= 1
        elif depth_paren == 0 and depth_brace == 0 and depth_bracket == 0:
            if ch == ";" or ch == "\n" or (stop_on_comma and ch == ","):
                return text[start:idx]
    return text[start:]


def _resolve_input_handler_bodies(js_clean: str, funcs: Dict[str, str]) -> List[str]:
    """Resolve immediate 'input' event callbacks/references and follow 1-level helper calls uniformly."""
    initial_bodies: List[str] = []

    def _consume_immediate_handler(rest: str, in_call_arg: bool) -> None:
        trimmed = rest.lstrip()
        if not trimmed:
            return
        # 1. Inline function expression: [async] function [name](...) { ... }
        fn_expr = re.match(r"(?:async\s+)?function(?:\s+[A-Za-z_$][A-Za-z0-9_$]*)?\s*\([^)]*\)\s*\{", trimmed)
        if fn_expr:
            initial_bodies.append(_extract_balanced_block(trimmed, fn_expr.end() - 1))
            return
        # 2. Inline block arrow function: [async] (args) => { ... } or arg => { ... }
        arrow_block = re.match(r"(?:async\s+)?(?:\([^)]*\)|[A-Za-z_$][A-Za-z0-9_$]*)\s*=>\s*\{", trimmed)
        if arrow_block:
            initial_bodies.append(_extract_balanced_block(trimmed, arrow_block.end() - 1))
            return
        # 3. Inline expression arrow function: [async] (args) => expr
        arrow_expr = re.match(r"(?:async\s+)?(?:\([^)]*\)|[A-Za-z_$][A-Za-z0-9_$]*)\s*=>\s*", trimmed)
        if arrow_expr:
            expr = _extract_js_expr(trimmed[arrow_expr.end() :], stop_on_comma=in_call_arg)
            if expr.strip():
                initial_bodies.append(expr)
            return
        # 4. Direct named function reference: handlerName[,;)\n]
        fn_ref = re.match(r"([A-Za-z_$][A-Za-z0-9_$]*)(?:\s*\.bind\s*\([^)]*\))?\s*(?=[,;)\n]|$)", trimmed)
        if fn_ref:
            ref_name = fn_ref.group(1)
            if ref_name in funcs:
                initial_bodies.append(funcs[ref_name])
            return

    for m in re.finditer(r"""addEventListener\s*\(\s*(['"])input\1\s*,\s*""", js_clean):
        _consume_immediate_handler(js_clean[m.end() :], in_call_arg=True)

    for m in re.finditer(r"\.oninput\s*=\s*", js_clean):
        _consume_immediate_handler(js_clean[m.end() :], in_call_arg=False)

    # Expand 1-level direct helper calls uniformly across all handler forms
    resolved: List[str] = []
    seen: Set[str] = set()
    for body in initial_bodies:
        if body not in seen:
            seen.add(body)
            resolved.append(body)
        for call_m in re.finditer(r"\b([A-Za-z_$][A-Za-z0-9_$]*)\s*\(", body):
            callee_body = funcs.get(call_m.group(1))
            if callee_body and callee_body not in seen:
                seen.add(callee_body)
                resolved.append(callee_body)
    return resolved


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
        handler_bodies = _resolve_input_handler_bodies(js_clean, funcs)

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
            # Case B: innerHTML/outerHTML assignment re-emitting an <input ... type="range">
            if re.search(r"\.\s*(?:innerHTML|outerHTML)\s*=", body) and re.search(
                r"<input[^>]*type\s*=\s*['\"]?range", body, re.IGNORECASE
            ):
                errors.append(
                    "layout_and_slider_hygiene: destructive innerHTML rebuild re-creating <input type='range'> inside input handler"
                )
                destructive_found = True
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


def _is_valid_viewbox(viewbox: str) -> bool:
    """Return True if viewBox has exactly 4 finite numeric tokens with positive width and height."""
    cleaned = viewbox.strip()
    if not cleaned:
        return False
    tokens = [tok for tok in re.split(r"[\s,]+", cleaned) if tok]
    if len(tokens) != 4:
        return False
    try:
        vals = [float(tok) for tok in tokens]
    except ValueError:
        return False
    if not all(math.isfinite(v) for v in vals):
        return False
    return vals[2] > 0 and vals[3] > 0


def check_overview_svg(parser: AidHTMLParser) -> List[str]:
    """Check 8: Mandatory non-empty inline <svg data-role='overview-svg'> with valid viewBox."""
    errors: List[str] = []
    if not parser.overview_svgs:
        errors.append('overview_svg: missing required inline <svg data-role="overview-svg">')
        return errors

    for idx, entry in enumerate(parser.overview_svgs, start=1):
        viewbox = str(entry.get("viewbox", "")).strip()
        if not viewbox:
            errors.append(f'overview_svg: <svg data-role="overview-svg"> #{idx} is missing required viewBox attribute')
        elif not _is_valid_viewbox(viewbox):
            errors.append(
                f'overview_svg: <svg data-role="overview-svg"> #{idx} has invalid viewBox="{viewbox}" (expected 4 finite numbers with positive width and height)'
            )
        graphic_count = int(entry["graphic_count"])  # type: ignore[arg-type]
        if graphic_count <= 0:
            errors.append(
                f'overview_svg: <svg data-role="overview-svg"> #{idx} contains no visible graphic elements outside <defs>'
            )
    return errors


def check_html_text(html_text: str, label: str = "<memory>", layout: str = "auto") -> Dict[str, object]:
    """Run all 8 Seam 2 contract checks against standalone HTML source text."""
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
    failures.extend(check_overview_svg(parser))

    return {
        "file": label,
        "layout": effective_layout,
        "passed": len(failures) == 0,
        "failures": failures,
    }


def check_svg_text(svg_text: str, label: str = "<memory>") -> Dict[str, object]:
    """Run lightweight Seam 2 contract checks against a standalone Concept Blueprint SVG."""
    failures: List[str] = []
    try:
        root = ET.fromstring(svg_text)
    except ET.ParseError as exc:
        return {"file": label, "layout": "svg-blueprint", "passed": False, "failures": [f"svg_xml: invalid XML ({exc})"]}

    if not root.tag.lower().endswith("svg"):
        failures.append("svg_xml: root element must be <svg>")
    if not root.attrib.get("viewBox"):
        failures.append("svg_layout: missing viewBox attribute on root <svg>")

    # External URL check (allow standard W3C SVG/XLink namespace URIs only)
    for m in re.finditer(r"""(?:href|xlink:href|src)\s*=\s*['"]([^'"]+)['"]""", svg_text, re.IGNORECASE):
        val = m.group(1).strip()
        if re.match(r"^(?:https?:|//)", val, re.IGNORECASE):
            failures.append(f"external_urls: external reference '{val}' is disallowed in offline SVG")
    for m in re.finditer(r"@import\s+(?:url\s*\(\s*)?['\"]?([^'\")\s]+)", svg_text, re.IGNORECASE):
        if re.match(r"^(?:https?:|//)", m.group(1), re.IGNORECASE):
            failures.append(f"external_urls: external @import '{m.group(1)}' is disallowed")

    # SVG marker safety inside <defs>
    failures.extend(check_svg_marker_safety(svg_text))

    # Light-first paper-white & anti-AI-Slop checks
    lower = svg_text.lower()
    if "#ffffff" not in lower and "#fff" not in lower:
        failures.append("tokens_and_print: SVG blueprint must use light-first paper-white (#ffffff) background")
    if "#f4f1ea" in lower:
        failures.append("anti_ai_slop: banned Gen-2 warm-beige cliché (#F4F1EA) detected")
    if re.search(r"#6366f1|#7c3aed|#1e1b4b", lower):
        failures.append("anti_ai_slop: banned Gen-1 dark purple-blue palette detected")
    if re.search(r"prefers-color-scheme\s*:\s*dark", lower):
        failures.append("anti_ai_slop: automatic prefers-color-scheme: dark inversion is disallowed")

    return {
        "file": label,
        "layout": "svg-blueprint",
        "passed": len(failures) == 0,
        "failures": failures,
    }


def check_html_file(path: Path, layout: str = "auto") -> Dict[str, object]:
    """Run Seam 2 contract checks against a standalone HTML aid or Concept Blueprint SVG."""
    raw_text = path.read_text(encoding="utf-8")
    if layout == "svg-blueprint" or (layout == "auto" and path.suffix.lower() == ".svg"):
        return check_svg_text(raw_text, label=str(path))
    return check_html_text(raw_text, label=str(path), layout=layout)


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
        ("neg-missing-overview-svg.html", "essay-flow", "overview_svg"),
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

    # Inline regression checks (built on minimal valid Essay Flow HTML skeleton)
    valid_skeleton = """<!DOCTYPE html>
<html lang="en" data-layout="essay-flow">
<head>
  <meta charset="UTF-8" />
  <style>
    :root {
      --bg: #ffffff; --bg-subtle: #f7f7f5; --bg-stage: #fafaf8;
      --ink: #171715; --ink-secondary: #4e4e48; --ink-muted: #64645c;
      --border: #e5e5df; --border-strong: #c8c8be;
      --blue: #006ba6; --blue-bg: #eef6fb;
      --green: #007554; --green-bg: #edf8f4;
      --orange: #945700; --orange-bg: #fdf6e9; --orange-stroke: #c97a00;
      --red: #b84200; --red-bg: #fdf1ec;
      --serif: "Iowan Old Style", Georgia, "Songti SC", serif;
      --sans: -apple-system, "Segoe UI", "PingFang SC", sans-serif;
      --mono: ui-monospace, Menlo, monospace;
      --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
    }
    .col { max-width: 660px; }
    .num { font-variant-numeric: tabular-nums; }
    @media (min-width: 1080px) { .col { margin-left: 80px; } }
    @media print { .controls { display: none; } }
  </style>
</head>
<body>
  <main class="col">
    <svg data-role="overview-svg" viewBox="0 0 200 40" role="img" aria-label="Overview"><rect x="4" y="4" width="192" height="32" fill="var(--bg-subtle)" stroke="var(--border)" /></svg>
    <div id="stage"></div>
    <section id="ctrl">
      <span id="readout" class="num">0</span>
      <input id="slider" type="range" min="0" max="10" value="5" />
    </section>
  </main>
  <script>__SCRIPT__</script>
</body>
</html>"""

    # Regression 5a: .oninput = safeFn with an unrelated later function must pass
    checks_run += 1
    html_5a = valid_skeleton.replace(
        "__SCRIPT__",
        """
        const slider = document.getElementById('slider');
        const readout = document.getElementById('readout');
        function safeFn() { readout.textContent = slider.value; }
        slider.oninput = safeFn;
        function unrelatedReset() { document.body.innerHTML = ''; }
        """,
    )
    res_5a = check_html_text(html_5a, label="regression-oninput-safeFn", layout="essay-flow")
    if not res_5a["passed"]:
        test_failures.append(f"regression-oninput-safeFn unexpectedly failed: {res_5a['failures']}")

    # Regression 5b: 2-hop addEventListener('input', onSlide) calling wipe() must fail
    checks_run += 1
    html_5b = valid_skeleton.replace(
        "__SCRIPT__",
        """
        const slider = document.getElementById('slider');
        function wipe() { document.body.innerHTML = '<p>wiped</p>'; }
        function onSlide() { wipe(); }
        slider.addEventListener('input', onSlide);
        """,
    )
    res_5b = check_html_text(html_5b, label="regression-2hop-input", layout="essay-flow")
    fails_5b: List[str] = res_5b["failures"]  # type: ignore[assignment]
    if res_5b["passed"] or not any(f.startswith("layout_and_slider_hygiene:") for f in fails_5b):
        test_failures.append(f"regression-2hop-input should have failed layout_and_slider_hygiene: {fails_5b}")

    # Regression 5c: innerHTML with inline CSS semicolons before <input type="range"> must fail
    checks_run += 1
    html_5c = valid_skeleton.replace(
        "__SCRIPT__",
        """
        const slider = document.getElementById('slider');
        const stage = document.getElementById('stage');
        slider.addEventListener('input', () => {
          stage.innerHTML = '<div style="padding:8px; color:#171715"><input type="range" value="1" /></div>';
        });
        """,
    )
    res_5c = check_html_text(html_5c, label="regression-innerhtml-semicolon", layout="essay-flow")
    fails_5c: List[str] = res_5c["failures"]  # type: ignore[assignment]
    if res_5c["passed"] or not any(f.startswith("layout_and_slider_hygiene:") for f in fails_5c):
        test_failures.append(f"regression-innerhtml-semicolon should have failed layout_and_slider_hygiene: {fails_5c}")

    # Regression 8a: final :root CSS variable without trailing semicolon must pass
    checks_run += 1
    html_8a = valid_skeleton.replace(
        "--ease-out: cubic-bezier(0.23, 1, 0.32, 1);",
        "--ease-out: cubic-bezier(0.23, 1, 0.32, 1)",
    ).replace("__SCRIPT__", "const slider = document.getElementById('slider');")
    res_8a = check_html_text(html_8a, label="regression-root-no-trailing-semi", layout="essay-flow")
    if not res_8a["passed"]:
        test_failures.append(f"regression-root-no-trailing-semi unexpectedly failed: {res_8a['failures']}")

    # Regression 8b: JS `const id = 'typoId'` must NOT mask a missing DOM ID
    checks_run += 1
    html_8b = valid_skeleton.replace(
        "__SCRIPT__",
        """
        const id = 'typoId';
        const missing = document.getElementById('typoId');
        """,
    )
    res_8b = check_html_text(html_8b, label="regression-js-id-var-mask", layout="essay-flow")
    fails_8b: List[str] = res_8b["failures"]  # type: ignore[assignment]
    if res_8b["passed"] or not any(f.startswith("dom_id_integrity:") for f in fails_8b):
        test_failures.append(f"regression-js-id-var-mask should have failed dom_id_integrity: {fails_8b}")

    # Regression 8c: HTML tag id="..." inside JS template markup still resolves
    checks_run += 1
    html_8c = valid_skeleton.replace(
        "__SCRIPT__",
        """
        const stage = document.getElementById('stage');
        stage.innerHTML = '<div class="box" id="dynPanel">ok</div>';
        const dyn = document.getElementById('dynPanel');
        """,
    )
    res_8c = check_html_text(html_8c, label="regression-js-template-dom-id", layout="essay-flow")
    if not res_8c["passed"]:
        test_failures.append(f"regression-js-template-dom-id unexpectedly failed: {res_8c['failures']}")

    # Regression 9a: empty <svg data-role="overview-svg"> must fail strictly on overview_svg
    checks_run += 1
    default_overview = '<svg data-role="overview-svg" viewBox="0 0 200 40" role="img" aria-label="Overview"><rect x="4" y="4" width="192" height="32" fill="var(--bg-subtle)" stroke="var(--border)" /></svg>'
    html_9a = valid_skeleton.replace(
        default_overview,
        '<svg data-role="overview-svg" viewBox="0 0 200 40"></svg>',
    ).replace("__SCRIPT__", "const slider = document.getElementById('slider');")
    res_9a = check_html_text(html_9a, label="regression-overview-svg-empty", layout="essay-flow")
    fails_9a: List[str] = res_9a["failures"]  # type: ignore[assignment]
    if res_9a["passed"] or not fails_9a or not all(f.startswith("overview_svg:") for f in fails_9a):
        test_failures.append(f"regression-overview-svg-empty should have failed strictly on overview_svg: {fails_9a}")

    # Regression 9b: self-closing empty overview-svg followed by another non-overview SVG must still fail overview_svg
    checks_run += 1
    html_9b = valid_skeleton.replace(
        default_overview,
        '<svg data-role="overview-svg" viewBox="0 0 200 40" /><svg viewBox="0 0 100 40"><rect x="0" y="0" width="50" height="20" /></svg>',
    ).replace("__SCRIPT__", "const slider = document.getElementById('slider');")
    res_9b = check_html_text(html_9b, label="regression-overview-svg-self-closing", layout="essay-flow")
    fails_9b: List[str] = res_9b["failures"]  # type: ignore[assignment]
    if res_9b["passed"] or not fails_9b or not all(f.startswith("overview_svg:") for f in fails_9b):
        test_failures.append(f"regression-overview-svg-self-closing should have failed strictly on overview_svg: {fails_9b}")

    # Regression 9c: <defs>-only overview-svg (no visible graphic elements) must fail overview_svg
    checks_run += 1
    html_9c = valid_skeleton.replace(
        default_overview,
        '<svg data-role="overview-svg" viewBox="0 0 200 40"><defs><marker id="ov-m"><path d="M0 0 L5 5" fill="var(--blue)" /></marker></defs></svg>',
    ).replace("__SCRIPT__", "const slider = document.getElementById('slider');")
    res_9c = check_html_text(html_9c, label="regression-overview-svg-defs-only", layout="essay-flow")
    fails_9c: List[str] = res_9c["failures"]  # type: ignore[assignment]
    if res_9c["passed"] or not fails_9c or not all(f.startswith("overview_svg:") for f in fails_9c):
        test_failures.append(f"regression-overview-svg-defs-only should have failed strictly on overview_svg: {fails_9c}")

    # Regression 9d: overview-svg missing viewBox must fail strictly on overview_svg
    checks_run += 1
    html_9d = valid_skeleton.replace(
        default_overview,
        '<svg data-role="overview-svg"><rect x="4" y="4" width="192" height="32" fill="var(--bg-subtle)" /></svg>',
    ).replace("__SCRIPT__", "const slider = document.getElementById('slider');")
    res_9d = check_html_text(html_9d, label="regression-overview-svg-missing-viewbox", layout="essay-flow")
    fails_9d: List[str] = res_9d["failures"]  # type: ignore[assignment]
    if res_9d["passed"] or not fails_9d or not all(f.startswith("overview_svg:") for f in fails_9d):
        test_failures.append(
            f"regression-overview-svg-missing-viewbox should have failed strictly on overview_svg: {fails_9d}"
        )

    # Regression 9e: overview-svg with non-positive / malformed viewBox must fail strictly on overview_svg
    checks_run += 1
    html_9e = valid_skeleton.replace(
        default_overview,
        '<svg data-role="overview-svg" viewBox="0 0 0 40"><rect x="4" y="4" width="192" height="32" fill="var(--bg-subtle)" /></svg>',
    ).replace("__SCRIPT__", "const slider = document.getElementById('slider');")
    res_9e = check_html_text(html_9e, label="regression-overview-svg-invalid-viewbox", layout="essay-flow")
    fails_9e: List[str] = res_9e["failures"]  # type: ignore[assignment]
    if res_9e["passed"] or not fails_9e or not all(f.startswith("overview_svg:") for f in fails_9e):
        test_failures.append(
            f"regression-overview-svg-invalid-viewbox should have failed strictly on overview_svg: {fails_9e}"
        )

    # Positive starter SVG blueprint + negative SVG regression
    svg_tpl = repo_root / "templates" / "blueprint-anatomy.svg"
    checks_run += 1
    if not svg_tpl.exists():
        test_failures.append(f"positive SVG starter missing: {svg_tpl}")
    else:
        res_svg = check_html_file(svg_tpl, layout="auto")
        if not res_svg["passed"] or res_svg["layout"] != "svg-blueprint":
            test_failures.append(f"templates/blueprint-anatomy.svg failed: {res_svg}")

    checks_run += 1
    bad_svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect fill="#F4F1EA" width="100" height="100"/></svg>'
    res_bad_svg = check_svg_text(bad_svg, label="regression-svg-gen2-cliche")
    if res_bad_svg["passed"]:
        test_failures.append("regression-svg-gen2-cliche should have failed anti_ai_slop/tokens_and_print")

    if test_failures:
        print("SEAM 2 SELF-TEST FAILED:")
        for item in test_failures:
            print(f"  - {item}")
        return 1

    print(
        f"SEAM 2 SELF-TEST PASSED ({checks_run}/{checks_run} checks green: "
        f"{len(starter_templates)} HTML starters + 1 SVG starter + {len(expected_negatives)} negative fixtures + "
        f"{checks_run - len(starter_templates) - 1 - len(expected_negatives)} regression checks)"
    )
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Seam 2 black-box contract checker for zsh-learn visual aids (SVG blueprints & HTML aids)"
    )
    parser.add_argument("file", nargs="?", type=Path, help="Path to standalone HTML or SVG teaching aid")
    parser.add_argument(
        "--layout",
        choices=["auto", "essay-flow", "split-lab", "svg-blueprint"],
        default="auto",
        help="Layout contract to verify (default: auto)",
    )
    default_root = Path(__file__).resolve().parent.parent
    parser.add_argument("--self-test", action="store_true", help="Run starter template & negative fixture self-test")
    parser.add_argument("--root", type=Path, default=default_root, help="Repository root for --self-test")

    args = parser.parse_args(argv)
    if args.self_test:
        return run_self_test(args.root)

    if not args.file:
        parser.print_help()
        return 2

    try:
        res = check_html_file(args.file, layout=args.layout)
    except OSError as exc:
        print(f"FAIL | cannot read file '{args.file}': {exc.strerror or exc}")
        return 1
    status = "PASS" if res["passed"] else "FAIL"
    print(f"{status} | layout={res['layout']} | file={res['file']}")
    for fail in res["failures"]:  # type: ignore[union-attr]
        print(f"  - {fail}")
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
