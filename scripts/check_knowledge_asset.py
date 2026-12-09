#!/usr/bin/env python3
"""Zero-dependency Seam 2A Knowledge Asset & Merge-Preservation offline contract checker (Python 3.9+ stdlib)."""

from __future__ import annotations

import argparse
from contextlib import redirect_stdout
import datetime
import io
import json
import re
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import unquote


SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HTML_COMMENT_RE = re.compile(r"<!--[\s\S]*?-->")

REQUIRED_FRONTMATTER_KEYS = (
    "asset_type",
    "topic_slug",
    "concept_slug",
    "tags",
    "updated_at",
    "target_sink",
)
VALID_ASSET_TYPES = {"concept", "playbook"}
VALID_TRACKS = {"general", "professional"}
VALID_TARGET_SINKS = {"local-markdown", "obsidian", "feishu", "feishu-lark-cli"}
CLOUD_SINKS = {"feishu", "feishu-lark-cli"}
VALID_SYNC_STATUSES = {"synced", "pending"}
MANAGED_YAML_KEYS = {
    "asset_type",
    "track",
    "topic_slug",
    "concept_slug",
    "asset_id",
    "title",
    "tags",
    "updated_at",
    "target_sink",
    "source_ref",
    "sync_status",
    "remote_node_token",
    "remote_node_id",
}
MANAGED_BEGIN_MARKER = "<!-- zsh-learn:begin -->"
MANAGED_END_MARKER = "<!-- zsh-learn:end -->"

CONCEPT_SECTION_1_SPEC: Tuple[str, re.Pattern[str]] = (
    "Core Mental Model / 核心心智模型",
    re.compile(r"(?:core\s+mental\s+model|mental\s+model|核心心智模型|心智模型)", re.IGNORECASE),
)
CONCEPT_SECTION_2_SPEC: Tuple[str, re.Pattern[str]] = (
    "Boundary Traps & Decision/Safety Criteria / 边界陷阱与决策/安全标准",
    re.compile(
        r"(?:boundary\s+traps?|decision\s+criteria|safety\s+criteria|safety\s+traps?|边界陷阱|决策标准|安全标准|安全边界|边界与决策|避坑与安全)",
        re.IGNORECASE,
    ),
)
CONCEPT_SECTION_3_PRO_PATTERN = re.compile(
    r"(?:terminology|ai[- ]steering|high[- ]leverage\s+terms?|参考术语|术语.*指挥|指挥短语|核心术语)",
    re.IGNORECASE,
)
CONCEPT_SECTION_3_GENERAL_PATTERN = re.compile(
    r"(?:practical\s+action|action\s+checklist|key\s+takeaways?|actionable\s+steps?|实操行动|行动清单|关键要点|核心要点|实操清单|操作清单|实操步骤)",
    re.IGNORECASE,
)
CONCEPT_SECTION_3_PRO_SPEC: Tuple[str, re.Pattern[str]] = (
    "Reference Terminology & AI-Steering Phrases / 参考术语与 AI 指挥短语",
    CONCEPT_SECTION_3_PRO_PATTERN,
)
CONCEPT_SECTION_3_GENERAL_SPEC: Tuple[str, re.Pattern[str]] = (
    "Practical Action Checklist & Key Takeaways / 实操行动清单与关键要点",
    CONCEPT_SECTION_3_GENERAL_PATTERN,
)
CONCEPT_SECTION_3_ANY_SPEC: Tuple[str, re.Pattern[str]] = (
    "Practical Action Checklist & Key Takeaways OR Reference Terminology & AI-Steering Phrases",
    re.compile(
        f"(?:{CONCEPT_SECTION_3_PRO_PATTERN.pattern}|{CONCEPT_SECTION_3_GENERAL_PATTERN.pattern})",
        re.IGNORECASE,
    ),
)
CONCEPT_SECTION_4_SPEC: Tuple[str, re.Pattern[str]] = (
    "Verified Sources & Real Session Pitfalls / 权威参考与本次真实踩坑",
    re.compile(r"(?:verified\s+sources?|session\s+pitfalls?|权威参考|真实踩坑|参考来源|踩坑)", re.IGNORECASE),
)


def _concept_section_specs(track: Optional[str]) -> List[Tuple[str, re.Pattern[str]]]:
    if track == "general":
        sec3 = CONCEPT_SECTION_3_GENERAL_SPEC
    elif track == "professional":
        sec3 = CONCEPT_SECTION_3_PRO_SPEC
    else:
        sec3 = CONCEPT_SECTION_3_ANY_SPEC
    return [CONCEPT_SECTION_1_SPEC, CONCEPT_SECTION_2_SPEC, sec3, CONCEPT_SECTION_4_SPEC]

PLAYBOOK_SECTION_SPECS: List[Tuple[str, re.Pattern[str]]] = [
    (
        "Context & Reuse Scope / 背景与复用范围",
        re.compile(r"(?:context|reuse\s+scope|graduation\s+artifact|背景|复用范围|毕业产物)", re.IGNORECASE),
    ),
    (
        "Confirmed Craft Rules / 已确认工艺规则",
        re.compile(r"(?:confirmed\s+craft\s+rules?|craft\s+rules?|已确认工艺规则|工艺规则)", re.IGNORECASE),
    ),
    (
        "Confirmed Trade-Offs & Rejections / 已确认权衡与否决",
        re.compile(r"(?:trade-?offs?|rejections?|权衡|否决)", re.IGNORECASE),
    ),
]

FENCED_CODE_RE = re.compile(r"(?m)^[ \t]*(?:```|~~~)[\s\S]*?^[ \t]*(?:```|~~~)[ \t]*$")
INLINE_CODE_RE = re.compile(r"(?<!`)(`+)(?!`)([^\n]+?)(?<!`)\1(?!`)")
INFERRED_MARKER_RE = re.compile(r"(?i)(?:\*inferred\*|_inferred_|\*\*inferred\*\*|待确认推断|未经确认)")
BACKTICKED_INFERRED_RE = re.compile(r"(?i)`\*inferred\*`")
TABLE_SEP_LINE_RE = re.compile(r"^\s*\|?(?:\s*:?-{3,}:?\s*\|)+\s*:?-{3,}:?\s*\|?\s*$")

MAX_CURATED_LOCAL_IMAGES = 2
IMAGE_EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".gif",
    ".svg",
    ".avif",
    ".bmp",
    ".ico",
    ".tif",
    ".tiff",
    ".heic",
}
MD_IMAGE_RE = re.compile(r"!\[([^\]\n]*)\]\(((?:[^()\n]|\([^()\n]*\))*)\)")
OBSIDIAN_EMBED_RE = re.compile(r"!\[\[([^\]\n]+)\]\]")
HTML_IMG_RE = re.compile(r"<img\b([^>]*)>", re.IGNORECASE)
HTML_IMG_SRC_RE = re.compile(r"""\bsrc\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>`]+))""", re.IGNORECASE)
WINDOWS_ABS_IMAGE_RE = re.compile(r"^(?:[A-Za-z]:[\\/]|\\\\)")
URI_SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
HTTPS_URL_RE = re.compile(r"^https://[^\s/]+(?:/[^\s]*)?$", re.IGNORECASE)
UUID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$", re.IGNORECASE)
ALWAYS_TRANSIENT_IMAGE_SEGMENTS = {
    ".gemini",
    ".codex",
    "codex-images",
    "codex_tmp",
    "openai-codex",
    "claude",
    ".claude",
    "appdata",
    "generated-images",
    "generated_images",
    "image_gen",
    ".artifacts",
    ".tmp",
    "learning-workspaces",
    ".learn",
}
OUTSIDE_ASSETS_TRANSIENT_SEGMENTS = {
    "antigravity",
    "artifacts",
    "brain",
    "tmp",
    "temp",
}
TRANSIENT_IMAGE_PAIRS = {
    ("var", "folders"),
    ("private", "var"),
    ("private", "tmp"),
    ("appdata", "local"),
    ("local", "temp"),
}

# [INV-NO-PUBLIC-LEAK] local filesystem path leak patterns (enforced on target == "cloud")
CLOUD_PATH_LEAK_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("file:// URI", re.compile(r"file://[^\s`'\")>\]]+", re.IGNORECASE)),
    (
        "Unix absolute machine/user path",
        re.compile(
            r"(?<![A-Za-z0-9._:/-])/(?:Users|home|private/var|private/tmp|var/folders|Volumes|root|tmp)/[^\s`'\")>\]）」。，；]+"
        ),
    ),
    (
        "Windows absolute path",
        re.compile(
            r"(?<![A-Za-z0-9._/-])(?:[A-Za-z]:\\[^\s`'\")>\]）」。，；]+|[A-Za-z]:/Users/[^\s`'\")>\]）」。，；]+|\\\\[A-Za-z0-9._-]+\\[^\s`'\")>\]）」。，；]+)"
        ),
    ),
    (
        "local workspace/sink path",
        re.compile(
            r"(?<![A-Za-z0-9._/-])(?:~/[^\s`'\")>\]）」。，；]+|\./\.learn(?:/[^\s`'\")>\]）」。，；]*)?)"
        ),
    ),
]

# Credential / secret hygiene (explicitly allows remote_node_token, parent_node_token, root_node_token, space_id)
NON_SECRET_STRUCTURAL_KEYS = {
    "remote_node_token",
    "remote_node_id",
    "parent_node_token",
    "root_node_token",
    "node_token",
    "space_id",
    "kb_spec_path",
}
SECRET_KEY_RE = re.compile(
    r"(?:^|_)(?:app_secret|api_key|access_token|refresh_token|client_secret|private_key|secret_key|auth_token|bearer_token|password|passwd|secret)$",
    re.IGNORECASE,
)
SECRET_VALUE_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("OpenAI/Anthropic sk- key", re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{16,}\b")),
    ("GitHub personal access token", re.compile(r"\b(?:ghp|gho|ghu|ghs)_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("AWS access key ID", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("PEM private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("Feishu/Lark app/token credential", re.compile(r"\bcli_[a-fA-F0-9]{12,}\b|\b[ut]-(?=[A-Za-z0-9_]*\d)[A-Za-z0-9_]{14,}\b")),
    ("Bearer auth token", re.compile(r"\bBearer\s+[A-Za-z0-9._-]{20,}\b")),
    (
        "inline credential assignment",
        re.compile(
            r"(?i)\b(?:app_secret|api_key|access_token|refresh_token|client_secret|password)\s*[:=]\s*['\"]?[A-Za-z0-9._/+-]{8,}"
        ),
    ),
]

# Unresolved template placeholder patterns (checked in frontmatter & prose outside fenced code/HTML comments)
PLACEHOLDER_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("mustache placeholder", re.compile(r"\{\{\s*[A-Za-z0-9_.-]+\s*\}\}")),
    (
        "bracket TODO/TBD placeholder",
        re.compile(r"\[\s*(?:TODO|TBD|FIXME|PLACEHOLDER|INSERT\s+[^\]]+|FILL\s+[^\]]+)\s*\]", re.IGNORECASE),
    ),
    ("TODO/FIXME marker", re.compile(r"(?:^|[\s(|])(?:TODO|FIXME)\s*[:：]|待补充|待填写")),
    (
        "unresolved template slot",
        re.compile(
            r"<(?:topic-slug|concept-slug|YYYY-MM-DD|slug|title|term|your-[a-z0-9-]+|insert-[a-z0-9-]+|placeholder)>",
            re.IGNORECASE,
        ),
    ),
]

# Soft Warning de-AI cliché patterns (NEVER cause non-zero exit when Hard Errors == 0)
STYLE_WARNING_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    (
        "zh_corporate_cliche",
        re.compile(r"(?:赋能|抓手|闭环|底层逻辑|降维打击|生态位|全链路|痛点)"),
    ),
    (
        "zh_hollow_transition",
        re.compile(r"(?:值得注意的是|总而言之|综上所述|不难发现|毋庸置疑|显而易见的是)"),
    ),
    (
        "zh_chat_leftover",
        re.compile(r"(?:非常好的问题|这是一个很棒的问题|让我们(?:一起)?(?:深入了解一下|探索一下)|你太聪明了|不仅[^。\n]{1,24}而且[^。\n]{1,24}更是)"),
    ),
    (
        "en_ai_cliche",
        re.compile(
            r"\b(?:delve\s+into|tapestry|game-changer|seamless|unlock\s+the\s+power|elevate\s+your|closed-loop)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "en_hollow_transition",
        re.compile(
            r"\b(?:it\s+is\s+worth\s+noting|in\s+conclusion|needless\s+to\s+say|it\s+goes\s+without\s+saying|in\s+today['’]s\s+fast-paced)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "en_chat_leftover",
        re.compile(
            r"\b(?:great\s+question|let['’]s\s+dive\s+(?:right\s+)?in|let['’]s\s+unpack|spot\s+on(?=!|\b)|absolutely\s+brilliant)\b",
            re.IGNORECASE,
        ),
    ),
]


def _unquote_scalar(val: str) -> str:
    s = val.strip()
    if len(s) >= 2 and ((s[0] == '"' and s[-1] == '"') or (s[0] == "'" and s[-1] == "'")):
        return s[1:-1]
    return s


def _strip_yaml_comment(line: str) -> str:
    in_single = False
    in_double = False
    for idx, ch in enumerate(line):
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if idx == 0 or line[idx - 1].isspace():
                return line[:idx].rstrip()
    return line.rstrip()


def _parse_inline_list(raw: str) -> Optional[List[str]]:
    s = raw.strip()
    if not (s.startswith("[") and s.endswith("]")):
        return None
    inner = s[1:-1].strip()
    if not inner:
        return []
    items: List[str] = []
    buf: List[str] = []
    in_single = False
    in_double = False
    for ch in inner:
        if ch == "'" and not in_double:
            in_single = not in_single
            buf.append(ch)
        elif ch == '"' and not in_single:
            in_double = not in_double
            buf.append(ch)
        elif ch == "," and not in_single and not in_double:
            item = _unquote_scalar("".join(buf))
            if item:
                items.append(item)
            buf = []
        else:
            buf.append(ch)
    tail = _unquote_scalar("".join(buf))
    if tail:
        items.append(tail)
    return items


def parse_frontmatter(text: str) -> Tuple[Optional[Dict[str, Any]], Optional[Dict[str, str]], str, Optional[str]]:
    """Parse leading YAML frontmatter into (parsed_dict, raw_blocks_by_key, body, error)."""
    norm = text.replace("\r\n", "\n").replace("\r", "\n")
    if not norm.startswith("---\n"):
        return None, None, norm, "frontmatter: missing opening '---' YAML frontmatter delimiter"

    lines = norm.split("\n")
    end_idx: Optional[int] = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return None, None, norm, "frontmatter: missing closing '---' YAML frontmatter delimiter"

    fm_lines = lines[1:end_idx]
    body = "\n".join(lines[end_idx + 1 :])

    raw_blocks: Dict[str, List[str]] = {}
    key_order: List[str] = []
    current_key: Optional[str] = None

    top_key_re = re.compile(r"^([A-Za-z0-9_.-]+)\s*:(.*)$")
    for raw_line in fm_lines:
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            if current_key is not None:
                raw_blocks[current_key].append(raw_line)
            continue
        if not raw_line[0].isspace():
            m = top_key_re.match(raw_line)
            if not m:
                return None, None, body, f"frontmatter: invalid top-level YAML line: {raw_line!r}"
            key = m.group(1)
            if key in raw_blocks:
                return None, None, body, f"frontmatter: duplicate YAML key '{key}'"
            current_key = key
            key_order.append(key)
            raw_blocks[key] = [raw_line]
        else:
            if current_key is None:
                return None, None, body, f"frontmatter: unexpected indented line before any key: {raw_line!r}"
            raw_blocks[current_key].append(raw_line)

    parsed: Dict[str, Any] = {}
    normalized_blocks: Dict[str, str] = {}
    for key in key_order:
        block_lines = raw_blocks[key]
        normalized_blocks[key] = "\n".join(l.rstrip() for l in block_lines).strip()
        first_line = _strip_yaml_comment(block_lines[0])
        _, first_val = first_line.split(":", 1)
        first_val = first_val.strip()
        cont_lines = [
            _strip_yaml_comment(l) for l in block_lines[1:] if _strip_yaml_comment(l).strip()
        ]
        if first_val and not cont_lines:
            inline_list = _parse_inline_list(first_val)
            if inline_list is not None:
                parsed[key] = inline_list
            else:
                parsed[key] = _unquote_scalar(first_val)
        elif not first_val and cont_lines and all(l.lstrip().startswith("- ") for l in cont_lines):
            parsed[key] = [_unquote_scalar(l.lstrip()[2:]) for l in cont_lines]
        elif not first_val and not cont_lines:
            parsed[key] = ""
        else:
            parsed[key] = normalized_blocks[key]

    return parsed, normalized_blocks, body, None


def extract_h2_sections(body: str) -> List[Tuple[str, str]]:
    """Extract (heading_text, section_content) pairs for level-2 Markdown headings outside fenced code."""
    sections: List[Tuple[str, str]] = []
    in_fence = False
    fence_char = ""
    current_heading: Optional[str] = None
    buf: List[str] = []

    for line in body.split("\n"):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
            elif marker[0] == fence_char:
                in_fence = False
                fence_char = ""
            if current_heading is not None:
                buf.append(line)
            continue

        if not in_fence and re.match(r"^##\s+\S", line):
            if current_heading is not None:
                sections.append((current_heading, "\n".join(buf)))
            current_heading = line.lstrip("#").strip()
            buf = []
        elif current_heading is not None:
            buf.append(line)

    if current_heading is not None:
        sections.append((current_heading, "\n".join(buf)))
    return sections


def _validate_frontmatter(fm: Dict[str, Any]) -> List[str]:
    errors: List[str] = []
    for key in REQUIRED_FRONTMATTER_KEYS:
        if key not in fm or fm[key] == "" or fm[key] is None:
            errors.append(f"frontmatter: missing required field '{key}'")

    asset_type = fm.get("asset_type")
    if asset_type and (not isinstance(asset_type, str) or asset_type not in VALID_ASSET_TYPES):
        errors.append(
            f"frontmatter: invalid asset_type '{asset_type}' (expected one of {sorted(VALID_ASSET_TYPES)})"
        )

    if "track" in fm:
        track = fm.get("track")
        if not isinstance(track, str) or track not in VALID_TRACKS:
            errors.append(
                f"frontmatter: invalid track '{track}' (expected one of {sorted(VALID_TRACKS)})"
            )

    for slug_key in ("topic_slug", "concept_slug"):
        val = fm.get(slug_key)
        if val and (not isinstance(val, str) or not SLUG_RE.match(val)):
            errors.append(
                f"frontmatter: invalid {slug_key} '{val}' (expected lowercase kebab-case slug)"
            )

    if "tags" in fm and fm["tags"] not in ("", None):
        tags = fm["tags"]
        if not isinstance(tags, list) or not tags or not all(isinstance(t, str) and t.strip() for t in tags):
            errors.append("frontmatter: 'tags' must be a non-empty YAML list of strings")

    updated_at = fm.get("updated_at")
    if updated_at:
        if not isinstance(updated_at, str) or not DATE_RE.match(updated_at):
            errors.append(f"frontmatter: invalid updated_at '{updated_at}' (expected YYYY-MM-DD)")
        else:
            try:
                datetime.date.fromisoformat(updated_at)
            except ValueError:
                errors.append(f"frontmatter: invalid calendar date in updated_at '{updated_at}'")

    target_sink = fm.get("target_sink")
    if target_sink and (not isinstance(target_sink, str) or target_sink not in VALID_TARGET_SINKS):
        errors.append(
            f"frontmatter: invalid target_sink '{target_sink}' (expected one of {sorted(VALID_TARGET_SINKS)})"
        )

    sync_status = fm.get("sync_status")
    if sync_status and (not isinstance(sync_status, str) or sync_status not in VALID_SYNC_STATUSES):
        errors.append(
            f"frontmatter: invalid sync_status '{sync_status}' (expected one of {sorted(VALID_SYNC_STATUSES)})"
        )

    return errors


def _extract_managed_slice(body: str) -> str:
    """Return the managed region between markers when a valid single marker pair exists; else full body."""
    if body.count(MANAGED_BEGIN_MARKER) == 1 and body.count(MANAGED_END_MARKER) == 1:
        b_idx = body.index(MANAGED_BEGIN_MARKER)
        e_idx = body.index(MANAGED_END_MARKER)
        if b_idx < e_idx:
            return body[b_idx + len(MANAGED_BEGIN_MARKER) : e_idx]
    return body


def _strip_header_backticked_inferred(text: str) -> str:
    """Ignore literal backticked `*inferred*` labels in Markdown headings and table headers."""
    lines = text.split("\n")
    cleaned: List[str] = []
    for idx, line in enumerate(lines):
        is_heading = bool(re.match(r"^\s*#{1,6}\s+", line))
        is_table_header = "|" in line and idx + 1 < len(lines) and bool(TABLE_SEP_LINE_RE.match(lines[idx + 1]))
        if is_heading or is_table_header:
            cleaned.append(BACKTICKED_INFERRED_RE.sub("", line))
        else:
            cleaned.append(line)
    return "\n".join(cleaned)


def _validate_sections(
    asset_type: Optional[str],
    body: str,
    *,
    track: Optional[str] = None,
) -> List[str]:
    if asset_type not in VALID_ASSET_TYPES:
        return []
    specs = _concept_section_specs(track) if asset_type == "concept" else PLAYBOOK_SECTION_SPECS
    managed_body = _extract_managed_slice(body)
    sections = extract_h2_sections(managed_body)
    errors: List[str] = []
    for label, pattern in specs:
        matched_contents = [content for heading, content in sections if pattern.search(heading)]
        if not matched_contents:
            errors.append(f"sections: missing required {asset_type} section '{label}'")
            continue
        if not any(HTML_COMMENT_RE.sub("", c).strip() for c in matched_contents):
            errors.append(f"sections: required {asset_type} section '{label}' has empty body")
    if asset_type == "playbook":
        visible_body = _strip_header_backticked_inferred(
            FENCED_CODE_RE.sub("", HTML_COMMENT_RE.sub("", managed_body))
        )
        if INFERRED_MARKER_RE.search(visible_body):
            errors.append(
                "fabricated_why: finalized playbook asset contains unconfirmed '*inferred*' rationale ([INV-NO-FABRICATED-WHY])"
            )
    return errors


def _strip_non_rendered_for_images(text: str) -> str:
    """Strip fenced code blocks, HTML comments, and inline code spans before scanning image embeds."""
    without_fences = FENCED_CODE_RE.sub("", text)
    without_comments = HTML_COMMENT_RE.sub("", without_fences)
    return INLINE_CODE_RE.sub("", without_comments)


def _parse_md_image_target(raw_inner: str) -> str:
    s = raw_inner.strip()
    if not s:
        return ""
    if s.startswith("<"):
        end = s.find(">")
        if end != -1:
            return s[1:end].strip()
    return s.split(None, 1)[0]


def _is_obsidian_image_target(path_part: str) -> bool:
    cleaned = path_part.strip().replace("\\", "/")
    if not cleaned:
        return False
    lower = cleaned.lower()
    if lower.startswith(("data:image/", "file://", "http://", "https://")):
        return True
    if Path(cleaned).suffix.lower() in IMAGE_EXTENSIONS:
        return True
    if lower.startswith("assets/") or "/assets/" in lower:
        return True
    return False


def _extract_image_embeds(text: str) -> List[Tuple[str, str]]:
    """Return list of (kind, target) image embeds in rendered Markdown/Obsidian/HTML content."""
    visible = _strip_non_rendered_for_images(text)
    embeds: List[Tuple[str, str]] = []

    for m in MD_IMAGE_RE.finditer(visible):
        embeds.append(("markdown", _parse_md_image_target(m.group(2))))

    for m in OBSIDIAN_EMBED_RE.finditer(visible):
        raw = m.group(1).strip()
        target_part = raw.split("|", 1)[0].strip()
        path_part = target_part.split("#", 1)[0].strip()
        if _is_obsidian_image_target(path_part):
            embeds.append(("obsidian", path_part))

    for m in HTML_IMG_RE.finditer(visible):
        attrs = m.group(1)
        src_m = HTML_IMG_SRC_RE.search(attrs)
        if src_m:
            src_val = (src_m.group(1) or src_m.group(2) or src_m.group(3) or "").strip()
        else:
            src_val = ""
        embeds.append(("html", src_val))

    return embeds


def _is_transient_host_image_path(target: str) -> Optional[str]:
    norm = target.replace("\\", "/")
    segs: List[str] = []
    for raw_seg in norm.split("/"):
        if not raw_seg or raw_seg == ".":
            continue
        if raw_seg == ".." and segs and segs[-1] != "..":
            segs.pop()
        else:
            segs.append(raw_seg)
    low_segs = [s.lower() for s in segs]

    for seg in low_segs:
        if seg in ALWAYS_TRANSIENT_IMAGE_SEGMENTS:
            return seg

    for idx in range(len(low_segs) - 1):
        pair = (low_segs[idx], low_segs[idx + 1])
        if pair in TRANSIENT_IMAGE_PAIRS:
            return f"{pair[0]}/{pair[1]}"

    for idx, seg in enumerate(low_segs):
        if seg == "brain" and idx + 1 < len(segs) and UUID_RE.match(segs[idx + 1]):
            return "brain/<uuid>"
        if seg in OUTSIDE_ASSETS_TRANSIENT_SEGMENTS and "assets" not in low_segs[:idx]:
            return seg

    return None


def _is_within(child: Path, parent: Path) -> bool:
    try:
        child.relative_to(parent)
        return True
    except ValueError:
        return False


def _infer_sink_root(note_dir: Path, topic_slug: Optional[str]) -> Path:
    """Infer the Knowledge Sink root upward from a real on-disk note directory."""
    resolved_dir = note_dir.resolve()
    stop_dirs = {
        Path("/").resolve(),
        Path.home().resolve(),
        Path(tempfile.gettempdir()).resolve(),
    }
    for sys_path in ("/tmp", "/private/tmp", "/var", "/private/var"):
        candidate = Path(sys_path)
        stop_dirs.add(candidate.resolve() if candidate.exists() else candidate)

    cur = resolved_dir
    while cur not in stop_dirs:
        if (cur / ".obsidian").is_dir() or (cur / "assets").is_dir():
            return cur
        if cur.parent == cur:
            break
        cur = cur.parent

    if topic_slug and resolved_dir.name == topic_slug and resolved_dir.parent not in stop_dirs:
        return resolved_dir.parent
    return resolved_dir


def _validate_local_images(
    body: str,
    *,
    base_dir: Optional[Path] = None,
    sink_root: Optional[Path] = None,
    topic_slug: Optional[str] = None,
) -> Tuple[List[str], List[str]]:
    """Enforce local-target illustrated asset hygiene inside managed boundaries."""
    errors: List[str] = []
    warnings: List[str] = []
    managed_body = _extract_managed_slice(body)
    embeds = _extract_image_embeds(managed_body)

    if len(embeds) > MAX_CURATED_LOCAL_IMAGES:
        warnings.append(
            f"image_warning: found {len(embeds)} embedded images inside managed boundaries "
            f"(recommended 0-{MAX_CURATED_LOCAL_IMAGES} curated Visual Plates per Knowledge Asset; non-blocking)"
        )

    resolved_base = base_dir.resolve() if base_dir is not None else None
    resolved_root: Optional[Path] = None
    if resolved_base is not None:
        resolved_root = sink_root.resolve() if sink_root is not None else _infer_sink_root(resolved_base, topic_slug)

    for _kind, target in embeds:
        if not target:
            errors.append("local_image: empty image path in managed embed")
            continue

        if WINDOWS_ABS_IMAGE_RE.match(target):
            errors.append(
                f"local_image: forbidden absolute Windows path ({target!r}) in managed image embed; "
                f"use a portable POSIX relative path inside the Knowledge Sink"
            )
            continue

        if URI_SCHEME_RE.match(target):
            errors.append(
                f"local_image: forbidden URI scheme ({target!r}) in managed image embed; "
                f"use a portable POSIX relative path inside the Knowledge Sink"
            )
            continue

        if target.startswith("/") or target == "~" or target.startswith("~/"):
            errors.append(
                f"local_image: forbidden absolute or home filesystem path ({target!r}) in managed image embed; "
                f"use a portable POSIX relative path inside the Knowledge Sink"
            )
            continue

        if "\\" in target:
            errors.append(
                f"local_image: non-POSIX backslash in managed image embed ({target!r}); "
                f"use POSIX forward slashes"
            )
            continue

        transient_hit = _is_transient_host_image_path(target)
        if transient_hit is not None:
            errors.append(
                f"local_image: forbidden transient host/artifact image path ({target!r}, matched {transient_hit!r}); "
                f"copy curated Visual Plates into the Knowledge Sink assets/ folder"
            )
            continue

        if resolved_base is not None and resolved_root is not None:
            rel_part = target.split("#", 1)[0]
            if not rel_part:
                errors.append(f"local_image: invalid relative image path ({target!r})")
                continue
            rel_candidates = [rel_part]
            if "%" in rel_part:
                unquoted_part = unquote(rel_part)
                if unquoted_part != rel_part:
                    rel_candidates.append(unquoted_part)

            escaped = False
            found_file = False
            for cand_rel in rel_candidates:
                candidate = (resolved_base / cand_rel).resolve()
                if not _is_within(candidate, resolved_root):
                    errors.append(
                        f"local_image: relative image path ({target!r}) escapes Knowledge Sink root ({resolved_root})"
                    )
                    escaped = True
                    break
                if candidate.is_file():
                    found_file = True
                    break
            if not escaped and not found_file:
                errors.append(
                    f"local_image: relative image file does not exist on disk ({target!r})"
                )

    return errors, warnings


def _validate_cloud_images(body: str) -> List[str]:
    """Enforce [INV-NO-PUBLIC-LEAK] by blocking relative/Obsidian/non-HTTPS image embeds on cloud assets."""
    errors: List[str] = []
    for kind, target in _extract_image_embeds(body):
        if kind == "obsidian":
            errors.append(
                f"cloud_image_leak: Obsidian wikilink image embed ({target!r}) must be stripped before cloud filing "
                f"([INV-NO-PUBLIC-LEAK])"
            )
        elif kind == "html":
            if not HTTPS_URL_RE.match(target):
                errors.append(
                    f"cloud_image_leak: non-HTTPS HTML <img> tag ({target!r}) is forbidden on cloud-targeted assets "
                    f"([INV-NO-PUBLIC-LEAK])"
                )
        else:
            if not HTTPS_URL_RE.match(target):
                errors.append(
                    f"cloud_image_leak: relative or non-HTTPS Markdown image embed ({target!r}) must be stripped "
                    f"before cloud filing ([INV-NO-PUBLIC-LEAK])"
                )
    return errors


def _validate_cloud_paths(fm: Dict[str, Any], raw_blocks: Dict[str, str], body: str) -> List[str]:
    errors: List[str] = []
    if "source_ref" in fm and fm["source_ref"] not in ("", None):
        errors.append(
            "cloud_path_leak: frontmatter 'source_ref' must be omitted on cloud-targeted assets ([INV-NO-PUBLIC-LEAK])"
        )
    scan_text = "\n".join(raw_blocks.values()) + "\n" + body
    for desc, pattern in CLOUD_PATH_LEAK_PATTERNS:
        m = pattern.search(scan_text)
        if m:
            snippet = m.group(0).strip()
            errors.append(
                f"cloud_path_leak: detected {desc} ({snippet!r}) on cloud-targeted asset ([INV-NO-PUBLIC-LEAK])"
            )
    return errors


def _validate_secrets(fm: Dict[str, Any], raw_blocks: Dict[str, str], body: str) -> List[str]:
    errors: List[str] = []
    for key in fm:
        if key in NON_SECRET_STRUCTURAL_KEYS:
            continue
        if SECRET_KEY_RE.search(key):
            errors.append(f"secret_leak: forbidden credential-like YAML key '{key}' in frontmatter")
    # Scan frontmatter values (excluding forbidden keys already flagged to avoid double error noise) and body
    safe_fm_lines = [
        block for k, block in raw_blocks.items() if k in NON_SECRET_STRUCTURAL_KEYS or not SECRET_KEY_RE.search(k)
    ]
    scan_text = "\n".join(safe_fm_lines) + "\n" + body
    for desc, pattern in SECRET_VALUE_PATTERNS:
        m = pattern.search(scan_text)
        if m:
            errors.append(f"secret_leak: detected {desc} in asset content")
    return errors


def _validate_placeholders(raw_blocks: Dict[str, str], body: str) -> List[str]:
    errors: List[str] = []
    visible_body = FENCED_CODE_RE.sub("", HTML_COMMENT_RE.sub("", body))
    scan_text = "\n".join(raw_blocks.values()) + "\n" + visible_body
    for desc, pattern in PLACEHOLDER_PATTERNS:
        m = pattern.search(scan_text)
        if m:
            errors.append(f"placeholder: unresolved {desc} ({m.group(0).strip()!r})")
    return errors


def _split_managed_regions(body: str) -> Tuple[bool, str, str, Optional[str]]:
    """Split body around <!-- zsh-learn:begin --> ... <!-- zsh-learn:end -->.

    Returns (has_markers, prefix_outside, suffix_outside, error).
    """
    begin_count = body.count(MANAGED_BEGIN_MARKER)
    end_count = body.count(MANAGED_END_MARKER)
    if begin_count == 0 and end_count == 0:
        return False, body, "", None
    if begin_count != 1 or end_count != 1:
        return (
            False,
            "",
            "",
            f"merge_preservation: expected exactly one pair of '{MANAGED_BEGIN_MARKER}' / '{MANAGED_END_MARKER}' markers "
            f"(found begin={begin_count}, end={end_count})",
        )
    b_idx = body.index(MANAGED_BEGIN_MARKER)
    e_idx = body.index(MANAGED_END_MARKER)
    if e_idx < b_idx:
        return (
            False,
            "",
            "",
            f"merge_preservation: '{MANAGED_END_MARKER}' appears before '{MANAGED_BEGIN_MARKER}'",
        )
    prefix = body[:b_idx]
    suffix = body[e_idx + len(MANAGED_END_MARKER) :]
    return True, prefix, suffix, None


def _validate_merge_preservation(
    previous_text: str,
    after_fm: Dict[str, Any],
    after_body: str,
) -> List[str]:
    """Verify [INV-NON-DESTRUCTIVE-MERGE] between previous_text and the merged asset."""
    errors: List[str] = []
    prev_norm = previous_text.replace("\r\n", "\n").replace("\r", "\n")

    if prev_norm.startswith("---\n"):
        prev_fm, _prev_raw, prev_body, prev_fm_err = parse_frontmatter(prev_norm)
        if prev_fm_err is not None or prev_fm is None:
            return [f"merge_preservation: could not parse previous file frontmatter ({prev_fm_err})"]
    else:
        prev_fm = {}
        prev_body = prev_norm

    # 1. Preserve all non-managed user YAML frontmatter keys verbatim
    for key, prev_val in prev_fm.items():
        if key in MANAGED_YAML_KEYS:
            continue
        if key not in after_fm:
            errors.append(
                f"merge_preservation: prior non-managed YAML key '{key}' was dropped ([INV-NON-DESTRUCTIVE-MERGE])"
            )
        elif after_fm[key] != prev_val:
            errors.append(
                f"merge_preservation: prior non-managed YAML key '{key}' was modified "
                f"(before={prev_val!r}, after={after_fm[key]!r}) ([INV-NON-DESTRUCTIVE-MERGE])"
            )

    # 2. Union tags: every prior tag must survive (supports both YAML list and Obsidian scalar string tags)
    prev_tags = prev_fm.get("tags")
    if isinstance(prev_tags, str) and prev_tags.strip():
        prev_tag_list = [t for t in re.split(r"[,\s]+", prev_tags.strip()) if t]
    elif isinstance(prev_tags, list):
        prev_tag_list = [t for t in prev_tags if isinstance(t, str) and t.strip()]
    else:
        prev_tag_list = []
    if prev_tag_list:
        after_tags = after_fm.get("tags")
        after_tag_set = set(after_tags) if isinstance(after_tags, list) else set()
        missing_tags = [t for t in prev_tag_list if t not in after_tag_set]
        if missing_tags:
            errors.append(
                f"merge_preservation: prior tag(s) removed during merge: {missing_tags} ([INV-NON-DESTRUCTIVE-MERGE])"
            )

    # 3. Managed boundary markers & human-authored prose preservation
    prev_has_markers, prev_prefix, prev_suffix, prev_marker_err = _split_managed_regions(prev_body)
    if prev_marker_err:
        errors.append(prev_marker_err)
        return errors

    after_has_markers, after_prefix, after_suffix, after_marker_err = _split_managed_regions(after_body)
    if after_marker_err:
        errors.append(after_marker_err)
        return errors

    if prev_has_markers:
        if not after_has_markers:
            errors.append(
                f"merge_preservation: merged file stripped required managed boundary markers "
                f"'{MANAGED_BEGIN_MARKER}' / '{MANAGED_END_MARKER}' ([INV-NON-DESTRUCTIVE-MERGE])"
            )
            return errors
        if after_prefix.strip() != prev_prefix.strip():
            errors.append(
                "merge_preservation: human-authored content before managed begin marker was altered or deleted "
                "([INV-NON-DESTRUCTIVE-MERGE])"
            )
        if after_suffix.strip() != prev_suffix.strip():
            errors.append(
                "merge_preservation: human-authored content after managed end marker was altered or deleted "
                "([INV-NON-DESTRUCTIVE-MERGE])"
            )
    else:
        prev_human = prev_body.strip()
        if prev_human:
            if after_has_markers:
                outside_preserved = (
                    prev_human in after_prefix.strip() or prev_human in after_suffix.strip()
                )
            else:
                outside_preserved = prev_human in after_body.strip()
            if not outside_preserved:
                errors.append(
                    "merge_preservation: prior human-authored body (without managed markers) was not preserved verbatim "
                    "outside managed boundaries ([INV-NON-DESTRUCTIVE-MERGE])"
                )

    return errors


def _collect_style_warnings(body: str) -> List[str]:
    """Collect non-blocking de-AI cliché Soft Warnings from prose outside fenced code/HTML comments."""
    warnings: List[str] = []
    prose = FENCED_CODE_RE.sub("", HTML_COMMENT_RE.sub("", body))
    for rule_name, pattern in STYLE_WARNING_PATTERNS:
        hits = sorted({m.group(0).strip() for m in pattern.finditer(prose)})
        if hits:
            warnings.append(
                f"style_warning: [{rule_name}] detected potential de-AI cliché(s): {', '.join(repr(h) for h in hits)} "
                f"(non-blocking; keep if technically exact)"
            )
    return warnings


def _resolve_target(requested_target: str, fm: Optional[Dict[str, Any]]) -> str:
    if requested_target in ("local", "cloud"):
        return requested_target
    if fm:
        sink = fm.get("target_sink")
        sync_status = fm.get("sync_status")
        if sink in CLOUD_SINKS and sync_status != "pending":
            return "cloud"
    return "local"


def check_asset_text(
    text: str,
    *,
    label: str = "<memory>",
    target: str = "auto",
    previous_text: Optional[str] = None,
    base_dir: Optional[Path] = None,
    sink_root: Optional[Path] = None,
) -> Dict[str, Any]:
    """Validate a Knowledge Asset Markdown document and optional before/after merge preservation."""
    errors: List[str] = []
    warnings: List[str] = []

    fm, raw_blocks, body, fm_err = parse_frontmatter(text)
    if fm_err is not None or fm is None or raw_blocks is None:
        errors.append(fm_err or "frontmatter: unparseable frontmatter")
        return {
            "passed": False,
            "file": label,
            "target": _resolve_target(target, None),
            "asset_type": None,
            "track": None,
            "errors": errors,
            "warnings": warnings,
        }

    resolved_target = _resolve_target(target, fm)
    asset_type = fm.get("asset_type") if isinstance(fm.get("asset_type"), str) else None
    raw_track = fm.get("track")
    track = raw_track if isinstance(raw_track, str) and raw_track in VALID_TRACKS else None
    topic_slug = fm.get("topic_slug") if isinstance(fm.get("topic_slug"), str) else None

    errors.extend(_validate_frontmatter(fm))
    errors.extend(_validate_sections(asset_type, body, track=track))
    if resolved_target == "cloud":
        errors.extend(_validate_cloud_paths(fm, raw_blocks, body))
        errors.extend(_validate_cloud_images(body))
    else:
        img_errs, img_warns = _validate_local_images(
            body, base_dir=base_dir, sink_root=sink_root, topic_slug=topic_slug
        )
        errors.extend(img_errs)
        warnings.extend(img_warns)
    errors.extend(_validate_secrets(fm, raw_blocks, body))
    errors.extend(_validate_placeholders(raw_blocks, body))
    if previous_text is not None:
        errors.extend(_validate_merge_preservation(previous_text, fm, body))
    warnings.extend(_collect_style_warnings(body))

    return {
        "passed": len(errors) == 0,
        "file": label,
        "target": resolved_target,
        "asset_type": asset_type,
        "track": track,
        "errors": errors,
        "warnings": warnings,
    }


def check_asset_file(
    path: Path,
    *,
    target: str = "auto",
    previous_path: Optional[Path] = None,
    sink_root: Optional[Path] = None,
) -> Dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    prev_text = previous_path.read_text(encoding="utf-8") if previous_path is not None else None
    return check_asset_text(
        text,
        label=str(path),
        target=target,
        previous_text=prev_text,
        base_dir=path.parent,
        sink_root=sink_root,
    )


VALID_CONCEPT_ZH = """---
asset_type: concept
topic_slug: backend-engineering
concept_slug: idempotency
asset_id: backend-engineering/idempotency
tags:
  - backend
  - distributed-systems
updated_at: 2026-12-05
target_sink: local-markdown
source_ref: ~/learning-workspaces/backend-engineering/idempotency.html
---

# 幂等性（Idempotency）

<!-- zsh-learn:begin -->
## 1. 核心心智模型

幂等性不是“防止请求被发送两次”，而是“同一业务意图被重复执行 N 次，服务端持久化状态与对外结果保持等价”。网络超时只表示响应丢失，不能等价于服务端未落库。

## 2. 60→90 边界陷阱与决策标准

- **键粒度过粗**：用 `user_id` 当幂等键会误杀合法连单；应按业务意图生成客户端 `Idempotency-Key`。
- **先查后写竞态**：并发重试会同时通过 `SELECT` 检查，必须由数据库 `UNIQUE` 约束兜底，而不是仅靠应用层判断。
- **不适用场景**：非状态变更的只读查询天然幂等，无需额外幂等表。

## 3. 参考术语与 AI 指挥短语

| 术语 | 核心机制 | 避开模糊词 | 可直接对 AI 说的指挥短语 | 掌握状态 |
| :--- | :--- | :--- | :--- | :--- |
| 幂等键（Idempotency-Key） | 客户端按单次业务意图生成的唯一请求令牌，配合服务端 `UNIQUE` 索引去重 | 不要重复扣款 | 为支付创建接口增加客户端 `Idempotency-Key`，数据库加联合唯一索引并持久化首次响应快照 | `verified` |
| 状态机单向跃迁 | 仅允许 `PENDING -> PAID` 等单调更新，拒绝重放覆盖终态 | 做好状态检查 | 在更新语句上使用条件 `WHERE status = 'PENDING'` 实现乐观并发控制 | `reference` |

## 4. 权威参考与本次真实踩坑

- 参考：RFC 9110 §9.2.2 (Idempotent Methods)；Stripe API Idempotent Requests 规范。
- 真实踩坑：本次调试中发现仅把去重键放进 Redis 缓存且 TTL 过短，会在队列延迟重试时导致重复入账。
<!-- zsh-learn:end -->
"""

VALID_CONCEPT_EN = """---
asset_type: concept
topic_slug: video-editing
concept_slug: j-cut
tags: [video-editing, audio-pacing]
updated_at: 2026-12-05
target_sink: feishu
---

# J-Cut Audio Lead-In

<!-- zsh-learn:begin -->
## 1. Core Mental Model

A J-Cut advances the incoming clip's audio track 10 to 24 frames ahead of the picture cut. Viewers process auditory continuity faster than visual scene shifts, so pre-lapping speech or room tone eliminates jarring edit seams.

## 2. 60→90 Boundary Traps & Decision Criteria

- **Lead-in too long (> 1.5s)**: Viewers lose speaker attribution before the cut lands.
- **Skipping room-tone crossfade**: Hard audio starts produce audible clicks even with a clean picture cut; apply a 2-4 frame constant-power crossfade.
- **When to skip**: Rapid rhythmic montage cuts where hard transient hits are intentionally synced to beats.

## 3. Reference Terminology & AI-Steering Phrases

| Term | Core Mechanism | _Avoid_ | AI-Steering Phrase | Mastery Status |
| :--- | :--- | :--- | :--- | :--- |
| J-Cut | Pre-lap incoming audio before the visual cut point | make the transition smooth | Apply a 12-frame J-Cut on each speaker change with a 3-frame constant-power audio crossfade | `verified` |
| Room Tone | Ambient noise floor used to bridge speech gaps | clean background audio | Preserve continuous room tone under the J-Cut overlap to prevent dead-air drops | `reference` |

## 4. Verified Sources & Real Session Pitfalls

- Primary reference: Walter Murch, *In the Blink of an Eye* (Rule of Six audio-visual cut hierarchy).
- Session pitfall: Splitting stereo dialogue tracks without linking channels left one channel unshifted and caused phase echo.
<!-- zsh-learn:end -->
"""


VALID_PLAYBOOK_EN = """---
asset_type: playbook
topic_slug: video-editing
concept_slug: video-editing-playbook
tags: [video-editing, playbook, audio-pacing]
updated_at: 2026-12-05
target_sink: feishu
---

# PLAYBOOK: Video Editing Pacing

<!-- zsh-learn:begin -->
## 1. Context & Graduation Artifact

- **Audited Graduation Artifact:** 3-minute product walkthrough edit shipped on 2026-12-04.
- **Reuse Scope:** Future talking-head and screen-demo editing scripts.
- **Promoted Terms:** J-Cut, Room Tone, Constant-Power Crossfade.

## 2. Confirmed Craft Rules

| Rule ID | Class Scope | Confirmed Rule & Measurable Bound | Verified Why | Red-Flag Check | AI-Steering Recipe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `R1` | Talking-head speaker transitions | Use 10–16 frame J-Cut with 3-frame constant-power crossfade | Learner confirmed on 2026-12-04 that straight cuts felt abrupt across dialogue turns | Straight audio+video cut with zero pre-lap on speech transitions | Apply a 12-frame J-Cut and 3-frame constant-power audio crossfade on every speaker cut |

## 3. Confirmed Trade-Offs & Rejections

| Rejected Pattern | Chosen Alternative | Verified Why | Observed Source |
| :--- | :--- | :--- | :--- |
| Loud whoosh SFX on every slide cut | Subtle room-tone bed + J-Cut | Learner rejected whoosh SFX as distracting during technical walkthroughs | Stage 3 audio pass |

## 4. Post-Graduation Practitioner Communities

- Frame.io Insider craft breakdowns and local film editor critique circles.
<!-- zsh-learn:end -->
"""


VALID_CONCEPT_GENERAL_ZH = """---
asset_type: concept
track: general
topic_slug: dental-care
concept_slug: wisdom-tooth-ice-pack
asset_id: dental-care/wisdom-tooth-ice-pack
tags:
  - dental-care
  - recovery
updated_at: 2026-12-09
target_sink: local-markdown
---

# 拔智齿后冰敷位置与时机

<!-- zsh-learn:begin -->
## 1. 核心心智模型

拔智齿后前 24–48 小时内，毛细血管渗血与组织水肿处于上升期。冷敷的核心目的是通过脸颊外侧传导降温、收缩局部微血管，从而减少渗出与肿胀。

## 2. 边界陷阱与安全标准

- **禁止口腔内直接含冰**：直接接触拔牙创口会破坏血凝块，诱发干槽症。
- **控制单次时长**：每次外敷 15–20 分钟后需间隔休息，避免皮肤冻伤。
- **48 小时后切忌继续猛冰敷**：急性渗出期过后应按医嘱评估是否转为温敷促进淤血吸收。

## 3. 实操行动清单与关键要点

- 用干净毛巾包裹冰袋，紧贴拔牙侧下颌角外侧皮肤（不要直接压迫创口内侧）。
- 遵循“敷 15 分钟、停 15 分钟”的间歇节奏，前 24 小时效果最明显。
- 避免用力漱口、吸管喝水或吐口水，保护牙槽窝内的血凝块。

## 4. 权威参考与本次真实踩坑

- 参考：American Association of Oral and Maxillofacial Surgeons (AAOMS) 术后护理指南。
- 真实踩坑：误以为冰袋贴得越久消肿越快，连续敷超过 40 分钟会导致面颊皮肤麻木冻伤。
- 免责声明：以上内容仅作通用科普参考，具体术后护理与异常出血请遵医嘱。
<!-- zsh-learn:end -->
"""

VALID_CONCEPT_GENERAL_EN = """---
asset_type: concept
track: general
topic_slug: dental-care
concept_slug: wisdom-tooth-ice-pack
tags: [dental-care, recovery]
updated_at: 2026-12-09
target_sink: feishu
---

# Post-Extraction Ice Pack Placement

<!-- zsh-learn:begin -->
## 1. Core Mental Model

During the first 24–48 hours after wisdom-tooth extraction, local capillaries leak fluid and drive facial swelling. Applying cold externally across the outer jaw constricts microvessels and limits fluid buildup without disturbing the socket clot.

## 2. Boundary Traps & Safety Criteria

- **Never place ice inside the mouth**: Direct cold or suction dislodges the protective blood clot and raises dry-socket risk.
- **Avoid continuous icing**: Sessions longer than 20 minutes risk cold injury to cheek skin.
- **Stop aggressive icing after 48 hours**: Once peak exudation passes, follow clinician guidance on transitioning to gentle warmth.

## 3. Practical Action Checklist & Key Takeaways

- Wrap the cold pack in a clean cloth and rest it against the outer lower jaw on the extraction side.
- Cycle 15 minutes on, 15 minutes off during the first 24 hours.
- Avoid straws, vigorous rinsing, and spitting to keep the socket clot intact.

## 4. Verified Sources & Real Session Pitfalls

- Primary reference: AAOMS post-operative oral surgery care guidance.
- Session pitfall: Pressing the pack too high near the cheekbone missed the lower mandibular swelling zone.
- Disclaimer: General educational information only; follow your oral surgeon's instructions for active bleeding or fever.
<!-- zsh-learn:end -->
"""

VALID_CONCEPT_PRO_EN = """---
asset_type: concept
track: professional
topic_slug: backend-engineering
concept_slug: idempotency-key
tags: [backend, distributed-systems]
updated_at: 2026-12-09
target_sink: feishu
---

# Idempotency Keys in Payment APIs

<!-- zsh-learn:begin -->
## 1. Core Mental Model

Idempotency guarantees that replaying the same client intent N times yields an equivalent persistent server state and response. A network timeout only signals an unknown response, never an uncommitted write.

## 2. Boundary Traps & Decision Criteria

- **Over-broad key scope**: Keying by `user_id` blocks legitimate consecutive orders; scope keys to one logical client intent.
- **Check-then-act race**: Concurrent retries bypass an application-level `SELECT`; enforce uniqueness via a database `UNIQUE` constraint.
- **When to skip**: Pure read-only queries are naturally idempotent and need no ledger table.

## 3. Reference Terminology & AI-Steering Phrases

| Term | Core Mechanism | _Avoid_ | AI-Steering Phrase |
| :--- | :--- | :--- | :--- |
| Idempotency-Key | Client-generated per-intent token paired with a server `UNIQUE` constraint and response snapshot | prevent duplicate charges | Add a client `Idempotency-Key` header backed by a composite `UNIQUE` index and persisted first-response snapshot |
| Monotonic State Transition | Conditional update `WHERE status = 'PENDING'` preventing replay from reverting terminal states | check status safely | Guard payment capture updates with `WHERE status = 'PENDING'` for optimistic concurrency control |

## 4. Verified Sources & Real Session Pitfalls

- Primary reference: RFC 9110 §9.2.2; Stripe Idempotent Requests specification.
- Session pitfall: Storing deduplication keys only in a short-TTL Redis cache allowed duplicate charges after delayed queue retries.
<!-- zsh-learn:end -->
"""


VALID_PLAYBOOK_V2_EN = """---
asset_type: playbook
topic_slug: frontend-prompting
concept_slug: frontend-prompting-playbook
tags: [frontend, playbook, visual-craft]
updated_at: 2026-12-09
target_sink: feishu
---

# PLAYBOOK: Frontend Layout Craft Rules

<!-- zsh-learn:begin -->
## 1. Context & Reuse Scope

- **Observed Session Work:** Landing hero card audit and three prompt rewrites on 2026-12-09.
- **Reuse Scope:** Marketing landing pages and dense technical dashboards steered via AI coding agents.

## 2. Confirmed Craft Rules

| Rule ID | Scope | Confirmed Rule & Measurable Bound | Verified Why | Red-Flag Check | AI-Steering Recipe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `R1` | Card spacing | Keep an 8px spacing rhythm with max 2 type weights per card | Learner confirmed tighter density improved scan speed on real dashboards | Nested boxes with 4+ competing font sizes | Enforce an 8px spacing scale and limit each card to two font weights |

## 3. Confirmed Trade-Offs & Rejections

| Rejected Pattern | Chosen Alternative | Verified Why | Observed Source |
| :--- | :--- | :--- | :--- |
| Decorative gradient hero badges | Single monochrome status pill | Learner rejected gradient badges as visual noise during live critique | Session rewrite #2 |
<!-- zsh-learn:end -->
"""

VALID_PLAYBOOK_V2_ZH = """---
asset_type: playbook
topic_slug: frontend-prompting
concept_slug: frontend-prompting-playbook
tags: [frontend, playbook]
updated_at: 2026-12-09
target_sink: local-markdown
---

# 实践手册：前端布局指挥规则

<!-- zsh-learn:begin -->
## 1. 背景与复用范围

- **来源记录**：2026-12-09 对话中完成的 3 次首页卡片视觉改写与复盘。
- **复用范围**：后续通过 AI 编写高信息密度控制台与文档页的布局提示。

## 2. 已确认工艺规则

| 规则 | 适用场景 | 可度量规则 | 已确认原因 | 红旗自检 | AI 指挥短语 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `R1` | 卡片信息层级 | 单卡片不超过 2 种字重，统一使用 8px 间距栅格 | 用户在对比改写后明确确认更利于快速扫读 | 同一卡片内出现 4 种字号与多层嵌套边框 | 统一采用 8px 间距比例并将单卡片字重限制在 2 级以内 |

## 3. 已确认权衡与否决

| 否决做法 | 采用替代方案 | 已确认原因 | 观察来源 |
| :--- | :--- | :--- | :--- |
| 彩色渐变装饰角标 | 单色低对比状态标签 | 用户在现场评审中明确否决装饰角标干扰主信息 | 第 2 轮改写对比 |
<!-- zsh-learn:end -->
"""


def _expect_single_error(
    res: Dict[str, Any], expected_prefix: str, case_name: str, failures: List[str]
) -> None:
    errs: List[str] = res["errors"]
    if res["passed"]:
        failures.append(f"{case_name}: expected FAIL ({expected_prefix}:), got PASS")
        return
    matched = [e for e in errs if e.startswith(expected_prefix + ":")]
    unexpected = [e for e in errs if not e.startswith(expected_prefix + ":")]
    if not matched:
        failures.append(f"{case_name}: missing expected '{expected_prefix}:' error; got {errs}")
    if unexpected:
        failures.append(f"{case_name}: unexpected extra errors: {unexpected}")


def run_self_test() -> int:
    failures: List[str] = []
    checks = 0

    # 1. Positive ZH concept asset
    checks += 1
    res_zh = check_asset_text(VALID_CONCEPT_ZH, label="pos-concept-zh", target="local")
    if not res_zh["passed"] or res_zh["errors"] or res_zh["warnings"]:
        failures.append(f"pos-concept-zh expected clean PASS, got {res_zh}")

    # 2. Positive EN concept asset (cloud target, legacy omitted track)
    checks += 1
    res_en = check_asset_text(VALID_CONCEPT_EN, label="pos-concept-en", target="cloud")
    if not res_en["passed"] or res_en["errors"] or res_en["warnings"]:
        failures.append(f"pos-concept-en expected clean PASS, got {res_en}")

    # --- Slice 1 (v2): Dual-track concept validation (general, professional, legacy omitted, merge track escalation) ---
    # 2a. Positive ZH general-track concept
    checks += 1
    res_gen_zh = check_asset_text(VALID_CONCEPT_GENERAL_ZH, label="pos-concept-general-zh", target="local")
    if not res_gen_zh["passed"] or res_gen_zh["errors"] or res_gen_zh["warnings"]:
        failures.append(f"pos-concept-general-zh expected clean PASS, got {res_gen_zh}")

    # 2b. Positive EN general-track concept (cloud)
    checks += 1
    res_gen_en = check_asset_text(VALID_CONCEPT_GENERAL_EN, label="pos-concept-general-en", target="cloud")
    if not res_gen_en["passed"] or res_gen_en["errors"] or res_gen_en["warnings"]:
        failures.append(f"pos-concept-general-en expected clean PASS, got {res_gen_en}")

    # 2c. Positive EN professional-track concept without legacy Mastery Status column
    checks += 1
    res_pro_en = check_asset_text(VALID_CONCEPT_PRO_EN, label="pos-concept-pro-en", target="cloud")
    if not res_pro_en["passed"] or res_pro_en["errors"] or res_pro_en["warnings"]:
        failures.append(f"pos-concept-pro-en expected clean PASS, got {res_pro_en}")

    # 2d. Positive legacy omitted-track concept with general action checklist section
    checks += 1
    legacy_general_sec = VALID_CONCEPT_GENERAL_EN.replace("track: general\n", "")
    res_legacy_gen = check_asset_text(legacy_general_sec, label="pos-legacy-omitted-track-general", target="cloud")
    if not res_legacy_gen["passed"] or res_legacy_gen["errors"]:
        failures.append(f"pos-legacy-omitted-track-general expected PASS, got {res_legacy_gen}")

    # 2e. Negative: track: general with only professional terminology section fails
    checks += 1
    general_wrong_sec = VALID_CONCEPT_PRO_EN.replace("track: professional", "track: general")
    _expect_single_error(
        check_asset_text(general_wrong_sec, label="neg-general-wrong-section3", target="cloud"),
        "sections",
        "neg-general-wrong-section3",
        failures,
    )

    # 2f. Negative: track: professional with only general action checklist section fails
    checks += 1
    pro_wrong_sec = VALID_CONCEPT_GENERAL_EN.replace("track: general", "track: professional")
    _expect_single_error(
        check_asset_text(pro_wrong_sec, label="neg-pro-wrong-section3", target="cloud"),
        "sections",
        "neg-pro-wrong-section3",
        failures,
    )

    # 2g. Negative: invalid track value & empty track value fail frontmatter
    checks += 1
    invalid_track = VALID_CONCEPT_PRO_EN.replace("track: professional", "track: hobby")
    _expect_single_error(
        check_asset_text(invalid_track, label="neg-invalid-track", target="cloud"),
        "frontmatter",
        "neg-invalid-track",
        failures,
    )
    checks += 1
    empty_track = VALID_CONCEPT_PRO_EN.replace("track: professional", "track:")
    _expect_single_error(
        check_asset_text(empty_track, label="neg-empty-track", target="cloud"),
        "frontmatter",
        "neg-empty-track",
        failures,
    )

    # 2h. Positive: re-merge escalating track: general -> track: professional is allowed (track is managed YAML)
    checks += 1
    escalate_before = VALID_CONCEPT_GENERAL_ZH.replace(
        "target_sink: local-markdown\n",
        "target_sink: obsidian\nrating: 5\n",
    )
    escalate_after = (
        VALID_CONCEPT_PRO_EN.replace(
            "topic_slug: backend-engineering\nconcept_slug: idempotency-key\ntags: [backend, distributed-systems]\nupdated_at: 2026-12-09\ntarget_sink: feishu\n",
            "topic_slug: dental-care\nconcept_slug: wisdom-tooth-ice-pack\ntags: [dental-care, recovery, prompt-craft]\nupdated_at: 2026-12-09\ntarget_sink: obsidian\nrating: 5\n",
        ).replace("# Idempotency Keys in Payment APIs", "# 拔智齿后冰敷位置与时机")
    )
    res_escalate = check_asset_text(
        escalate_after,
        label="pos-merge-track-escalation",
        target="local",
        previous_text=escalate_before,
    )
    if not res_escalate["passed"]:
        failures.append(f"pos-merge-track-escalation unexpectedly failed: {res_escalate}")

    # 3. Negative: missing frontmatter
    checks += 1
    no_fm = VALID_CONCEPT_EN.split("---\n", 2)[2]
    _expect_single_error(
        check_asset_text(no_fm, label="neg-missing-frontmatter", target="local"),
        "frontmatter",
        "neg-missing-frontmatter",
        failures,
    )

    # 4. Negative: missing required frontmatter key
    checks += 1
    missing_key = VALID_CONCEPT_EN.replace("updated_at: 2026-12-05\n", "")
    _expect_single_error(
        check_asset_text(missing_key, label="neg-missing-updated-at", target="cloud"),
        "frontmatter",
        "neg-missing-updated-at",
        failures,
    )

    # 5. Negative: invalid slug & date
    checks += 1
    bad_slug = VALID_CONCEPT_EN.replace("topic_slug: video-editing", "topic_slug: Video Editing!")
    _expect_single_error(
        check_asset_text(bad_slug, label="neg-invalid-slug", target="cloud"),
        "frontmatter",
        "neg-invalid-slug",
        failures,
    )

    # 6. Negative: missing required concept section
    checks += 1
    missing_sec = VALID_CONCEPT_EN.split("## 4. Verified Sources")[0] + "<!-- zsh-learn:end -->\n"
    _expect_single_error(
        check_asset_text(missing_sec, label="neg-missing-section", target="cloud"),
        "sections",
        "neg-missing-section",
        failures,
    )

    # 7. Negative: empty required concept section
    checks += 1
    empty_sec = VALID_CONCEPT_EN.replace(
        "A J-Cut advances the incoming clip's audio track 10 to 24 frames ahead of the picture cut. Viewers process auditory continuity faster than visual scene shifts, so pre-lapping speech or room tone eliminates jarring edit seams.",
        "",
    )
    _expect_single_error(
        check_asset_text(empty_sec, label="neg-empty-section", target="cloud"),
        "sections",
        "neg-empty-section",
        failures,
    )

    # 7b. Positive: empty user heading outside managed markers does not break managed section validation
    checks += 1
    outside_empty_heading = VALID_CONCEPT_ZH.replace(
        "<!-- zsh-learn:begin -->",
        "## 个人踩坑记录\n\n<!-- zsh-learn:begin -->",
    )
    res_outside_empty = check_asset_text(
        outside_empty_heading, label="pos-outside-empty-heading", target="local"
    )
    if not res_outside_empty["passed"]:
        failures.append(f"pos-outside-empty-heading unexpectedly failed: {res_outside_empty}")

    # 7c. Negative: user heading outside managed markers cannot mask a missing managed section
    checks += 1
    outside_masks_missing = (
        VALID_CONCEPT_ZH.replace(
            "<!-- zsh-learn:begin -->",
            "## 个人踩坑记录\n\n手写内容。\n\n<!-- zsh-learn:begin -->",
        ).split("## 4. 权威参考与本次真实踩坑")[0]
        + "<!-- zsh-learn:end -->\n"
    )
    _expect_single_error(
        check_asset_text(outside_masks_missing, label="neg-outside-masks-missing-section", target="local"),
        "sections",
        "neg-outside-masks-missing-section",
        failures,
    )

    # 8. Positive EN playbook asset (legacy 4-section compatibility)
    checks += 1
    res_pb = check_asset_text(VALID_PLAYBOOK_EN, label="pos-playbook-en", target="cloud")
    if not res_pb["passed"] or res_pb["errors"] or res_pb["warnings"]:
        failures.append(f"pos-playbook-en expected clean PASS, got {res_pb}")

    # 8b. Positive v2 3-section EN & ZH on-demand playbooks + Reuse Scope / 复用范围 heading variants
    checks += 1
    res_pb_v2_en = check_asset_text(VALID_PLAYBOOK_V2_EN, label="pos-playbook-v2-en", target="cloud")
    if not res_pb_v2_en["passed"] or res_pb_v2_en["errors"] or res_pb_v2_en["warnings"]:
        failures.append(f"pos-playbook-v2-en expected clean PASS, got {res_pb_v2_en}")

    checks += 1
    res_pb_v2_zh = check_asset_text(VALID_PLAYBOOK_V2_ZH, label="pos-playbook-v2-zh", target="local")
    if not res_pb_v2_zh["passed"] or res_pb_v2_zh["errors"] or res_pb_v2_zh["warnings"]:
        failures.append(f"pos-playbook-v2-zh expected clean PASS, got {res_pb_v2_zh}")

    checks += 1
    pb_reuse_only_en = VALID_PLAYBOOK_V2_EN.replace("## 1. Context & Reuse Scope", "## 1. Reuse Scope")
    res_pb_reuse_en = check_asset_text(pb_reuse_only_en, label="pos-playbook-reuse-scope-en", target="cloud")
    if not res_pb_reuse_en["passed"]:
        failures.append(f"pos-playbook-reuse-scope-en expected PASS, got {res_pb_reuse_en}")

    checks += 1
    pb_reuse_only_zh = VALID_PLAYBOOK_V2_ZH.replace("## 1. 背景与复用范围", "## 1. 复用范围")
    res_pb_reuse_zh = check_asset_text(pb_reuse_only_zh, label="pos-playbook-reuse-scope-zh", target="local")
    if not res_pb_reuse_zh["passed"]:
        failures.append(f"pos-playbook-reuse-scope-zh expected PASS, got {res_pb_reuse_zh}")

    # 8c. Negative: v2 playbook missing Section 1 (Context & Reuse Scope)
    checks += 1
    pb_missing_sec1 = (
        VALID_PLAYBOOK_V2_EN.split("## 1. Context & Reuse Scope")[0]
        + "## 2. Confirmed Craft Rules"
        + VALID_PLAYBOOK_V2_EN.split("## 2. Confirmed Craft Rules")[1]
    )
    _expect_single_error(
        check_asset_text(pb_missing_sec1, label="neg-playbook-v2-missing-sec1", target="cloud"),
        "sections",
        "neg-playbook-v2-missing-sec1",
        failures,
    )

    # 8d. Negative: v2 playbook containing _inferred_ or **inferred** triggers [INV-NO-FABRICATED-WHY]
    for inf_label, inf_tok in [("underscore-inferred", "_inferred_"), ("bold-inferred", "**inferred**")]:
        checks += 1
        pb_inf = VALID_PLAYBOOK_V2_EN.replace(
            "Learner confirmed tighter density improved scan speed on real dashboards",
            f"{inf_tok}: assumed denser cards look cleaner",
        )
        _expect_single_error(
            check_asset_text(pb_inf, label=f"neg-playbook-v2-{inf_label}", target="cloud"),
            "fabricated_why",
            f"neg-playbook-v2-{inf_label}",
            failures,
        )

    # 9. Negative: playbook missing Confirmed Craft Rules section
    checks += 1
    missing_pb_sec = (
        VALID_PLAYBOOK_EN.split("## 2. Confirmed Craft Rules")[0]
        + "## 3. Confirmed Trade-Offs & Rejections"
        + VALID_PLAYBOOK_EN.split("## 3. Confirmed Trade-Offs & Rejections")[1]
    )
    _expect_single_error(
        check_asset_text(missing_pb_sec, label="neg-playbook-missing-section", target="cloud"),
        "sections",
        "neg-playbook-missing-section",
        failures,
    )

    # 10. Negative: playbook containing unconfirmed *inferred* rationale ([INV-NO-FABRICATED-WHY])
    checks += 1
    inferred_pb = VALID_PLAYBOOK_EN.replace(
        "Learner confirmed on 2026-12-04",
        "*inferred*: Learner probably preferred",
    )
    _expect_single_error(
        check_asset_text(inferred_pb, label="neg-playbook-inferred", target="cloud"),
        "fabricated_why",
        "neg-playbook-inferred",
        failures,
    )

    # 10b. Negative: playbook containing Chinese unconfirmed markers (待确认推断 / 未经确认)
    for zh_label, zh_marker in [("zh-pending-inferred", "待确认推断"), ("zh-unconfirmed", "未经确认")]:
        checks += 1
        inferred_pb_zh = VALID_PLAYBOOK_EN.replace("Learner confirmed on 2026-12-04", f"{zh_marker}：可能偏好此风格")
        _expect_single_error(
            check_asset_text(inferred_pb_zh, label=f"neg-playbook-{zh_label}", target="cloud"),
            "fabricated_why",
            f"neg-playbook-{zh_label}",
            failures,
        )

    # 10c. Positive: finalized PLAYBOOK.md with empty `## 4. Pending \`*inferred*\` Rules` scratchpad header passes
    checks += 1
    wrapped_finalized_pb = VALID_PLAYBOOK_EN.replace(
        "## 4. Post-Graduation Practitioner Communities",
        "## 4. Pending `*inferred*` Rules (Propose-Then-Stop Gate)\n\n"
        "| Observed Edit / Choice | Proposed Rationale (`*inferred*`) | Confirmation Status |\n"
        "| :--- | :--- | :--- |\n\n"
        "## 5. Post-Graduation Practitioner Communities",
    )
    res_wrapped_pb = check_asset_text(
        wrapped_finalized_pb, label="pos-playbook-empty-pending-header", target="cloud"
    )
    if not res_wrapped_pb["passed"]:
        failures.append(f"pos-playbook-empty-pending-header unexpectedly failed: {res_wrapped_pb}")

    # 10d. Negative: wrapped PLAYBOOK.md whose Section 4 table still has an unconfirmed data row fails
    checks += 1
    wrapped_pending_row_pb = wrapped_finalized_pb.replace(
        "| :--- | :--- | :--- |\n\n",
        "| :--- | :--- | :--- |\n| Silent trim | *inferred*: Prefers tighter pacing | `pending-confirmation` |\n\n",
    )
    _expect_single_error(
        check_asset_text(wrapped_pending_row_pb, label="neg-playbook-pending-row", target="cloud"),
        "fabricated_why",
        "neg-playbook-pending-row",
        failures,
    )

    # 11. Negative: cloud target with source_ref frontmatter ([INV-NO-PUBLIC-LEAK])
    checks += 1
    cloud_source_ref = VALID_CONCEPT_EN.replace(
        "target_sink: feishu\n",
        "target_sink: feishu\nsource_ref: ~/learning-workspaces/video-editing/j-cut.html\n",
    )
    _expect_single_error(
        check_asset_text(cloud_source_ref, label="neg-cloud-source-ref", target="cloud"),
        "cloud_path_leak",
        "neg-cloud-source-ref",
        failures,
    )

    # 12. Negative: cloud target with file:// URI in body
    checks += 1
    cloud_file_uri = VALID_CONCEPT_EN.replace(
        "- Primary reference:",
        "- Local aid: [workbench](file:///Users/alice/learning-workspaces/video-editing/j-cut.html)\n- Primary reference:",
    )
    _expect_single_error(
        check_asset_text(cloud_file_uri, label="neg-cloud-file-uri", target="cloud"),
        "cloud_path_leak",
        "neg-cloud-file-uri",
        failures,
    )

    # 13. Negative: cloud target with Unix/Windows absolute paths in body
    checks += 1
    cloud_abs_path = VALID_CONCEPT_EN.replace(
        "- Session pitfall:",
        "- Debug trace at `/Users/alice/work/private-repo/edit.py` and `C:\\Users\\alice\\notes.md`\n- Session pitfall:",
    )
    _expect_single_error(
        check_asset_text(cloud_abs_path, label="neg-cloud-abs-path", target="cloud"),
        "cloud_path_leak",
        "neg-cloud-abs-path",
        failures,
    )

    # 14. Positive: pending-sync fallback local file with source_ref passes under target=auto, fails under target=cloud
    checks += 1
    pending_local = VALID_CONCEPT_EN.replace(
        "target_sink: feishu\n",
        "target_sink: feishu\nsync_status: pending\nsource_ref: ~/learning-workspaces/video-editing/j-cut.html\n",
    )
    res_pending_auto = check_asset_text(pending_local, label="pos-pending-auto", target="auto")
    if not res_pending_auto["passed"] or res_pending_auto["target"] != "local":
        failures.append(f"pos-pending-auto expected local PASS, got {res_pending_auto}")
    _expect_single_error(
        check_asset_text(pending_local, label="neg-pending-forced-cloud", target="cloud"),
        "cloud_path_leak",
        "neg-pending-forced-cloud",
        failures,
    )

    # 15. Positive: HTTP path /api/v1/users, https://example.com/Users/guide, and ~50% / ~10ms do not false-positive on cloud
    checks += 1
    cloud_safe_urls = VALID_CONCEPT_EN.replace(
        "- Primary reference:",
        "- API route `/api/v1/users`, docs https://example.com/Users/guide, latency ~10ms (~50% reduction)\n- Primary reference:",
    )
    res_urls = check_asset_text(cloud_safe_urls, label="pos-cloud-http-paths", target="cloud")
    if not res_urls["passed"]:
        failures.append(f"pos-cloud-http-paths unexpectedly failed: {res_urls}")

    # 15b. Negative: cloud target with Chinese-punctuation-preceded local paths & arbitrary ~/ home paths ([INV-NO-PUBLIC-LEAK])
    for sub_label, leak_line in [
        ("zh-colon-unix", "- 参考本地路径：/Users/alice/work/pay-core/ledger.go"),
        ("zh-paren-unix", "- 参考（/Users/alice/work/pay-core/ledger.go）"),
        ("zh-colon-tilde-ws", "- 本地学习页：~/learning-workspaces/backend/idempotency.html"),
        ("zh-colon-win", "- 本地文件：C:\\Users\\alice\\work\\ledger.go"),
        ("zh-colon-dotlearn", "- 沙箱草稿：./.learn/backend/idempotency.html"),
        ("general-tilde-obsidian", "- Obsidian vault `~/notes/dev-vault/backend/idempotency.md`"),
        ("general-tilde-work", "- Private repo `~/work/pay-core-internal/ledger.go`"),
    ]:
        checks += 1
        leak_doc = VALID_CONCEPT_EN.replace("- Session pitfall:", f"{leak_line}\n- Session pitfall:")
        _expect_single_error(
            check_asset_text(leak_doc, label=f"neg-cloud-leak-{sub_label}", target="cloud"),
            "cloud_path_leak",
            f"neg-cloud-leak-{sub_label}",
            failures,
        )

    # 16. Negative: secret token leak in body
    checks += 1
    secret_body = VALID_CONCEPT_EN.replace(
        "- Session pitfall:",
        "- Accidentally pasted `sk-proj-1234567890abcdef1234567890` into log.\n- Session pitfall:",
    )
    _expect_single_error(
        check_asset_text(secret_body, label="neg-secret-body", target="local"),
        "secret_leak",
        "neg-secret-body",
        failures,
    )

    # 17. Negative: secret YAML key in frontmatter
    checks += 1
    secret_fm = VALID_CONCEPT_EN.replace(
        "target_sink: feishu\n",
        "target_sink: feishu\napp_secret: my-tenant-secret-12345\n",
    )
    _expect_single_error(
        check_asset_text(secret_fm, label="neg-secret-fm-key", target="cloud"),
        "secret_leak",
        "neg-secret-fm-key",
        failures,
    )

    # 18. Positive: non-secret Feishu structural identifiers allowed
    checks += 1
    feishu_ids = VALID_CONCEPT_EN.replace(
        "target_sink: feishu\n",
        "target_sink: feishu\nsync_status: synced\nremote_node_token: wikcnABC1234567890\n",
    )
    res_feishu_ids = check_asset_text(feishu_ids, label="pos-non-secret-node-token", target="cloud")
    if not res_feishu_ids["passed"]:
        failures.append(f"pos-non-secret-node-token unexpectedly failed: {res_feishu_ids}")

    # 18b. Positive: hyphenated English technical terms starting with t-/u- do NOT trigger secret_leak
    checks += 1
    hyphenated_terms = VALID_CONCEPT_EN.replace(
        "- Session pitfall:",
        "- Avoid `t-shirt-sizing-estimation`, `u-shaped-performance-curve`, and `t-distribution-approximation` confusion.\n- Session pitfall:",
    )
    res_hyph = check_asset_text(hyphenated_terms, label="pos-hyphenated-t-u-terms", target="cloud")
    if not res_hyph["passed"]:
        failures.append(f"pos-hyphenated-t-u-terms unexpectedly failed: {res_hyph}")

    # 18c. Negative: realistic 16-18 char Feishu t-/u- tokens with digits trigger secret_leak
    for tok_label, tok_val in [
        ("feishu-t-token", "t-g104a1b2c3d4e5f6"),
        ("feishu-u-token", "u-7a8b9c0d1e2f3a4b5c"),
    ]:
        checks += 1
        tok_doc = VALID_CONCEPT_EN.replace(
            "- Session pitfall:",
            f"- Leaked token `{tok_val}` in debug output.\n- Session pitfall:",
        )
        _expect_single_error(
            check_asset_text(tok_doc, label=f"neg-secret-{tok_label}", target="cloud"),
            "secret_leak",
            f"neg-secret-{tok_label}",
            failures,
        )

    # 19. Negative: unresolved template placeholder in body
    checks += 1
    placeholder_body = VALID_CONCEPT_EN.replace(
        "Apply a 12-frame J-Cut",
        "TODO: fill in {{STEERING_PHRASE}}",
    )
    _expect_single_error(
        check_asset_text(placeholder_body, label="neg-placeholder", target="cloud"),
        "placeholder",
        "neg-placeholder",
        failures,
    )

    # 20. Positive: generics and code-fenced template syntax do not false-positive as placeholder
    checks += 1
    code_generics = VALID_CONCEPT_EN.replace(
        "- Session pitfall:",
        "- Uses `List<string>` and `<svg>`.\n```jinja\n{{ template_example }}\n```\n- Session pitfall:",
    )
    res_generics = check_asset_text(code_generics, label="pos-generics-and-fenced-code", target="cloud")
    if not res_generics["passed"]:
        failures.append(f"pos-generics-and-fenced-code unexpectedly failed: {res_generics}")

    # --- Slice 4: --previous non-destructive merge preservation ([INV-NON-DESTRUCTIVE-MERGE]) ---
    merge_before = """---
asset_type: concept
topic_slug: backend-engineering
concept_slug: idempotency
tags:
  - backend
  - my-custom-tag
updated_at: 2026-12-01
target_sink: obsidian
aliases: [幂等, Idempotent]
rating: 5
review:
  interval: 14d
---

# 幂等性（Idempotency）

> 我的置顶批注：支付网关上线前必须复核这一页。

<!-- zsh-learn:begin -->
## 1. 核心心智模型

旧版心智模型说明。

## 2. 60→90 边界陷阱与决策标准

旧版陷阱记录。

## 3. 参考术语与 AI 指挥短语

| 术语 | 核心机制 | 避开模糊词 | 可直接对 AI 说的指挥短语 | 掌握状态 |
| :--- | :--- | :--- | :--- | :--- |
| 幂等键 | 唯一请求令牌 | 不要重复扣款 | 增加客户端幂等键 | `reference` |

## 4. 权威参考与本次真实踩坑

- 参考：RFC 9110。
<!-- zsh-learn:end -->

## 个人实战心得

2026-11-28 线上回调重试把订单状态从 `REFUNDED` 覆盖回 `PAID`，记住加状态机条件更新。
"""

    merge_after_good = """---
asset_type: concept
topic_slug: backend-engineering
concept_slug: idempotency
tags:
  - backend
  - my-custom-tag
  - distributed-systems
updated_at: 2026-12-05
target_sink: obsidian
aliases:
  - 幂等
  - Idempotent
rating: 5
review:
  interval: 14d
---

# 幂等性（Idempotency）

> 我的置顶批注：支付网关上线前必须复核这一页。

<!-- zsh-learn:begin -->
## 1. 核心心智模型

幂等性确保同一业务意图重放 N 次后，服务端状态与结果等价。

## 2. 60→90 边界陷阱与决策标准

- 并发竞态必须由数据库 `UNIQUE` 约束兜底，不能依赖先查后写。

## 3. 参考术语与 AI 指挥短语

| 术语 | 核心机制 | 避开模糊词 | 可直接对 AI 说的指挥短语 | 掌握状态 |
| :--- | :--- | :--- | :--- | :--- |
| 幂等键 | 唯一请求令牌配合数据库唯一约束 | 不要重复扣款 | 为支付创建接口增加客户端 `Idempotency-Key` 并落库唯一索引 | `verified` |

## 4. 权威参考与本次真实踩坑

- 参考：RFC 9110 §9.2.2。
- 真实踩坑：队列延迟重试超过 Redis TTL 导致重复入账。
<!-- zsh-learn:end -->

## 个人实战心得

2026-11-28 线上回调重试把订单状态从 `REFUNDED` 覆盖回 `PAID`，记住加状态机条件更新。
"""

    # 21. Positive: valid non-destructive merge with managed markers
    checks += 1
    res_merge_ok = check_asset_text(
        merge_after_good, label="pos-merge-managed", target="local", previous_text=merge_before
    )
    if not res_merge_ok["passed"]:
        failures.append(f"pos-merge-managed unexpectedly failed: {res_merge_ok}")

    # 22. Positive: first-time non-destructive merge onto markerless human note
    checks += 1
    markerless_before = """---
project: payments
tags: [payments]
---

# 支付幂等随手记

这是我之前手写的笔记，千万不能被覆盖。
"""
    markerless_after_ok = """---
asset_type: concept
topic_slug: backend-engineering
concept_slug: idempotency
tags: [payments, backend]
updated_at: 2026-12-05
target_sink: obsidian
project: payments
---

# 支付幂等随手记

这是我之前手写的笔记，千万不能被覆盖。

<!-- zsh-learn:begin -->
## 1. 核心心智模型

幂等性保证同一业务意图重复提交不产生副作用叠加。

## 2. 60→90 边界陷阱与决策标准

数据库 `UNIQUE` 索引兜底并发重试。

## 3. 参考术语与 AI 指挥短语

| 术语 | 核心机制 | 避开模糊词 | 可直接对 AI 说的指挥短语 | 掌握状态 |
| :--- | :--- | :--- | :--- | :--- |
| 幂等键 | 按意图生成的唯一键 | 防重 | 添加 `Idempotency-Key` 唯一索引 | `reference` |

## 4. 权威参考与本次真实踩坑

- 参考：RFC 9110。
<!-- zsh-learn:end -->
"""
    res_markerless_ok = check_asset_text(
        markerless_after_ok,
        label="pos-merge-markerless-append",
        target="local",
        previous_text=markerless_before,
    )
    if not res_markerless_ok["passed"]:
        failures.append(f"pos-merge-markerless-append unexpectedly failed: {res_markerless_ok}")

    # 23. Negative: dropped non-managed YAML key
    checks += 1
    merge_drop_key = merge_after_good.replace("rating: 5\n", "")
    _expect_single_error(
        check_asset_text(merge_drop_key, label="neg-merge-drop-key", target="local", previous_text=merge_before),
        "merge_preservation",
        "neg-merge-drop-key",
        failures,
    )

    # 24. Negative: mutated non-managed YAML key
    checks += 1
    merge_mutate_key = merge_after_good.replace("rating: 5\n", "rating: 3\n")
    _expect_single_error(
        check_asset_text(merge_mutate_key, label="neg-merge-mutate-key", target="local", previous_text=merge_before),
        "merge_preservation",
        "neg-merge-mutate-key",
        failures,
    )

    # 25. Negative: removed prior tag
    checks += 1
    merge_drop_tag = merge_after_good.replace("  - my-custom-tag\n", "")
    _expect_single_error(
        check_asset_text(merge_drop_tag, label="neg-merge-drop-tag", target="local", previous_text=merge_before),
        "merge_preservation",
        "neg-merge-drop-tag",
        failures,
    )

    # 25b. Negative & Positive: prior scalar tags (Obsidian style `tags: personal-fav`) must survive merge
    checks += 1
    scalar_tags_before = markerless_before.replace("tags: [payments]", "tags: personal-fav, payments")
    _expect_single_error(
        check_asset_text(
            markerless_after_ok,
            label="neg-merge-drop-scalar-tag",
            target="local",
            previous_text=scalar_tags_before,
        ),
        "merge_preservation",
        "neg-merge-drop-scalar-tag",
        failures,
    )
    checks += 1
    scalar_tags_after_ok = markerless_after_ok.replace(
        "tags: [payments, backend]", "tags: [personal-fav, payments, backend]"
    )
    res_scalar_ok = check_asset_text(
        scalar_tags_after_ok,
        label="pos-merge-keep-scalar-tag",
        target="local",
        previous_text=scalar_tags_before,
    )
    if not res_scalar_ok["passed"]:
        failures.append(f"pos-merge-keep-scalar-tag unexpectedly failed: {res_scalar_ok}")

    # 26. Negative: modified human prose after managed end marker
    checks += 1
    merge_alter_suffix = merge_after_good.replace(
        "记住加状态机条件更新。", "（被改写了）"
    )
    _expect_single_error(
        check_asset_text(
            merge_alter_suffix, label="neg-merge-alter-suffix", target="local", previous_text=merge_before
        ),
        "merge_preservation",
        "neg-merge-alter-suffix",
        failures,
    )

    # 27. Negative: modified human prose before managed begin marker
    checks += 1
    merge_alter_prefix = merge_after_good.replace(
        "支付网关上线前必须复核这一页。", "删掉了原有批注。"
    )
    _expect_single_error(
        check_asset_text(
            merge_alter_prefix, label="neg-merge-alter-prefix", target="local", previous_text=merge_before
        ),
        "merge_preservation",
        "neg-merge-alter-prefix",
        failures,
    )

    # 28. Negative: stripped managed boundary markers
    checks += 1
    merge_strip_markers = merge_after_good.replace("<!-- zsh-learn:begin -->\n", "").replace(
        "<!-- zsh-learn:end -->\n", ""
    )
    _expect_single_error(
        check_asset_text(
            merge_strip_markers, label="neg-merge-strip-markers", target="local", previous_text=merge_before
        ),
        "merge_preservation",
        "neg-merge-strip-markers",
        failures,
    )

    # 29. Negative: markerless prior note body overwritten
    checks += 1
    markerless_overwritten = markerless_after_ok.replace(
        "这是我之前手写的笔记，千万不能被覆盖。\n\n", ""
    )
    _expect_single_error(
        check_asset_text(
            markerless_overwritten,
            label="neg-merge-markerless-overwrite",
            target="local",
            previous_text=markerless_before,
        ),
        "merge_preservation",
        "neg-merge-markerless-overwrite",
        failures,
    )

    # --- Slice 3 (v2): Local-target illustrated asset hygiene (0/1/2/>2 images, path hygiene, on-disk & sink-root escape) ---
    with tempfile.TemporaryDirectory() as img_tmpdir:
        kb = Path(img_tmpdir) / "kb"
        note_dir = kb / "dental-care"
        assets_dir = kb / "assets" / "dental-care"
        brain_assets_dir = kb / "assets" / "brain"
        note_dir.mkdir(parents=True)
        assets_dir.mkdir(parents=True)
        brain_assets_dir.mkdir(parents=True)

        img1 = assets_dir / "wisdom-tooth-ice-pack-1.png"
        img2 = assets_dir / "wisdom-tooth-ice-pack-2.webp"
        img3 = assets_dir / "wisdom-tooth-ice-pack-3.jpg"
        brain_img = brain_assets_dir / "synapse-1.jpg"
        outside_img = Path(img_tmpdir) / "outside-secret.png"
        for p in (img1, img2, img3, brain_img, outside_img):
            p.write_bytes(b"fake-image-bytes")

        # 3a. Positive: 0 images on-disk note (Quick Mode / text-only host)
        checks += 1
        note_0 = note_dir / "zero-img.md"
        note_0.write_text(VALID_CONCEPT_GENERAL_ZH, encoding="utf-8")
        res_0 = check_asset_file(note_0, target="local")
        if not res_0["passed"] or res_0["errors"] or res_0["warnings"]:
            failures.append(f"pos-local-0-images expected clean PASS, got {res_0}")

        # 3b. Positive: 1 and 2 valid relative POSIX images on disk (preserving real extensions)
        checks += 1
        note_1_text = VALID_CONCEPT_GENERAL_ZH.replace(
            "## 1. 核心心智模型\n",
            "## 1. 核心心智模型\n\n![拔牙后冰敷外侧位置](../assets/dental-care/wisdom-tooth-ice-pack-1.png)\n",
        )
        note_1 = note_dir / "one-img.md"
        note_1.write_text(note_1_text, encoding="utf-8")
        res_1 = check_asset_file(note_1, target="local")
        if not res_1["passed"] or res_1["errors"] or res_1["warnings"]:
            failures.append(f"pos-local-1-image expected clean PASS, got {res_1}")

        checks += 1
        note_2_text = note_1_text.replace(
            "## 2. 边界陷阱与安全标准\n",
            "![冰敷时长与错误对比](../assets/dental-care/wisdom-tooth-ice-pack-2.webp \"contrast\")\n\n## 2. 边界陷阱与安全标准\n",
        )
        note_2 = note_dir / "two-img.md"
        note_2.write_text(note_2_text, encoding="utf-8")
        res_2 = check_asset_file(note_2, target="local")
        if not res_2["passed"] or res_2["errors"] or res_2["warnings"]:
            failures.append(f"pos-local-2-images expected clean PASS, got {res_2}")

        # 3c. Positive: legitimate topic slugs under assets/ (brain, antigravity, artifacts, tmp, temp) do NOT false-positive
        for slug, img_name, alt_text in (
            ("brain", "synapse-1.jpg", "突触传递"),
            ("antigravity", "plate-1.png", "Antigravity 工作流"),
            ("artifacts", "cache-1.png", "构建产物缓存"),
            ("tmp", "layout-1.png", "Linux tmp 目录结构"),
            ("temp", "demo-1.png", "临时文件生命周期"),
        ):
            checks += 1
            slug_dir = kb / "assets" / slug
            slug_dir.mkdir(parents=True, exist_ok=True)
            (slug_dir / img_name).write_bytes(b"fake-image-bytes")
            slug_note = note_dir / f"{slug}-topic.md"
            slug_note.write_text(
                VALID_CONCEPT_GENERAL_ZH.replace(
                    "## 1. 核心心智模型\n",
                    f"## 1. 核心心智模型\n\n![{alt_text}](../assets/{slug}/{img_name})\n",
                ),
                encoding="utf-8",
            )
            res_slug = check_asset_file(slug_note, target="local")
            if not res_slug["passed"] or res_slug["errors"] or res_slug["warnings"]:
                failures.append(f"pos-local-assets-{slug}-topic expected clean PASS, got {res_slug}")

        # 3d. Positive: deeply nested Obsidian vault with dynamic POSIX relative path (../../../assets/...)
        checks += 1
        vault = Path(img_tmpdir) / "vault"
        (vault / ".obsidian").mkdir(parents=True)
        nested_dir = vault / "Areas" / "Health" / "Dental"
        nested_dir.mkdir(parents=True)
        vault_assets = vault / "assets" / "dental-care"
        vault_assets.mkdir(parents=True)
        (vault_assets / "clot-healing-1.gif").write_bytes(b"GIF89a")
        nested_note = nested_dir / "clot-healing.md"
        nested_note.write_text(
            VALID_CONCEPT_GENERAL_ZH.replace(
                "target_sink: local-markdown", "target_sink: obsidian"
            ).replace(
                "## 1. 核心心智模型\n",
                "## 1. 核心心智模型\n\n![血凝块愈合四格图](../../../assets/dental-care/clot-healing-1.gif)\n",
            ),
            encoding="utf-8",
        )
        res_nested = check_asset_file(nested_note, target="local")
        if not res_nested["passed"] or res_nested["errors"] or res_nested["warnings"]:
            failures.append(f"pos-local-nested-obsidian expected clean PASS, got {res_nested}")

        # 3e. Positive (Soft Warning): >2 images inside managed boundaries emits image_warning and still PASSES
        checks += 1
        note_3_text = note_2_text.replace(
            "## 3. 实操行动清单与关键要点\n",
            "![补充示意图](../assets/dental-care/wisdom-tooth-ice-pack-3.jpg)\n\n## 3. 实操行动清单与关键要点\n",
        )
        note_3 = note_dir / "three-img.md"
        note_3.write_text(note_3_text, encoding="utf-8")
        res_3 = check_asset_file(note_3, target="local")
        if not res_3["passed"] or res_3["errors"]:
            failures.append(f"soft-warn-local-3-images must PASS (non-blocking), got {res_3}")
        elif not any(w.startswith("image_warning:") for w in res_3["warnings"]):
            failures.append(f"soft-warn-local-3-images expected image_warning, got {res_3['warnings']}")

        # 3f. Positive: user-owned images OUTSIDE managed markers do not count toward managed limit or fail hygiene
        checks += 1
        outside_imgs_note = note_dir / "outside-user-imgs.md"
        outside_imgs_note.write_text(
            note_2_text
            + "\n## 个人相册\n\n"
            + "![我的笔记照片](https://example.com/user-photo.png)\n"
            + "![本地截图](/Users/alice/Desktop/my-photo.png)\n",
            encoding="utf-8",
        )
        res_outside_imgs = check_asset_file(outside_imgs_note, target="local")
        if not res_outside_imgs["passed"] or res_outside_imgs["errors"] or res_outside_imgs["warnings"]:
            failures.append(f"pos-local-outside-user-images expected clean PASS, got {res_outside_imgs}")

        # 3g. Positive: fenced code & inline code image examples do not false-positive on local target
        checks += 1
        code_img_text = VALID_CONCEPT_GENERAL_ZH.replace(
            "## 4. 权威参考与本次真实踩坑\n",
            "## 4. 权威参考与本次真实踩坑\n\n语法示例：`![demo](/Users/alice/a.png)`\n```markdown\n![demo](https://example.com/a.png)\n```\n",
        )
        res_code_img = check_asset_text(code_img_text, label="pos-local-code-img-syntax", target="local")
        if not res_code_img["passed"] or res_code_img["errors"]:
            failures.append(f"pos-local-code-img-syntax expected PASS, got {res_code_img}")

        # 3h. Negative: forbidden absolute paths, URI schemes, backslashes, and transient host paths
        bad_local_embeds = [
            ("unix-abs", "![p](/Users/alice/plate.png)"),
            ("root-rel", "![p](/assets/dental-care/plate.png)"),
            ("tilde-home", "![p](~/zsh-learn-kb/assets/dental-care/plate.png)"),
            ("win-abs", r"![p](C:\Users\alice\plate.png)"),
            ("file-uri", "![p](file:///Users/alice/plate.png)"),
            ("http-uri", "![p](http://example.com/plate.png)"),
            ("https-uri", "![p](https://example.com/plate.png)"),
            ("data-uri", "![p](data:image/png;base64,iVBORw0KGgo=)"),
            ("backslash-rel", r"![p](..\assets\dental-care\plate.png)"),
            ("transient-gemini", "![p](../.gemini/antigravity/brain/8138b091-c8df-46cf-8d08-30ccbe04d938/plate.png)"),
            ("transient-gemini-foo", "![p](../.gemini/antigravity/brain/foo.png)"),
            ("transient-brain-uuid", "![p](brain/8138b091-c8df-46cf-8d08-30ccbe04d938/plate.png)"),
            ("transient-brain-non-assets", "![p](../brain/1234/plate.png)"),
            ("transient-antigravity-non-assets", "![p](../antigravity/plate.png)"),
            ("transient-artifacts", "![p](../artifacts/generated.png)"),
            ("transient-tmp", "![p](../tmp/generated.png)"),
            ("transient-abs-tmp", "![p](/tmp/foo.png)"),
            ("transient-temp-non-assets", "![p](../temp/plate.png)"),
            ("transient-assets-traversal-tmp", "![p](../assets/../tmp/plate.png)"),
            ("transient-assets-claude", "![p](../assets/claude/plate.png)"),
            ("transient-assets-appdata", "![p](../assets/appData/plate.png)"),
            ("transient-assets-generated-images", "![p](../assets/generated_images/plate.png)"),
            ("transient-var-folders", "![p](../var/folders/ab/plate.png)"),
            ("transient-codex", "![p](../.codex/images/plate.png)"),
            ("transient-legacy-ws", "![p](../learning-workspaces/dental/plate.png)"),
            ("html-https-local", '<img src="https://example.com/plate.png" alt="p">'),
            ("obsidian-abs-local", "![[/Users/alice/plate.png]]"),
        ]
        for sub_label, embed in bad_local_embeds:
            checks += 1
            bad_doc = VALID_CONCEPT_GENERAL_ZH.replace(
                "## 1. 核心心智模型\n",
                f"## 1. 核心心智模型\n\n{embed}\n",
            )
            _expect_single_error(
                check_asset_text(bad_doc, label=f"neg-local-img-{sub_label}", target="local"),
                "local_image",
                f"neg-local-img-{sub_label}",
                failures,
            )

        # 3i. Negative: on-disk missing relative image file
        checks += 1
        missing_img_note = note_dir / "missing-img.md"
        missing_img_note.write_text(
            VALID_CONCEPT_GENERAL_ZH.replace(
                "## 1. 核心心智模型\n",
                "## 1. 核心心智模型\n\n![缺失图片](../assets/dental-care/does-not-exist.png)\n",
            ),
            encoding="utf-8",
        )
        _expect_single_error(
            check_asset_file(missing_img_note, target="local"),
            "local_image",
            "neg-local-img-missing-file",
            failures,
        )

        # 3j. Negative: on-disk relative path escaping sink root (even though file exists on disk!)
        checks += 1
        escape_note = note_dir / "escape-img.md"
        escape_note.write_text(
            VALID_CONCEPT_GENERAL_ZH.replace(
                "## 1. 核心心智模型\n",
                "## 1. 核心心智模型\n\n![越界图片](../../outside-secret.png)\n",
            ),
            encoding="utf-8",
        )
        _expect_single_error(
            check_asset_file(escape_note, target="local"),
            "local_image",
            "neg-local-img-escape-inferred-root",
            failures,
        )
        checks += 1
        _expect_single_error(
            check_asset_file(escape_note, target="local", sink_root=kb),
            "local_image",
            "neg-local-img-escape-explicit-root",
            failures,
        )

        # 3k. Negative: symlink inside assets/ pointing outside sink root is rejected
        symlink_img = assets_dir / "symlink-escape.png"
        try:
            symlink_img.symlink_to(outside_img)
        except OSError:
            symlink_img = None
        if symlink_img is not None:
            checks += 1
            symlink_note = note_dir / "symlink-img.md"
            symlink_note.write_text(
                VALID_CONCEPT_GENERAL_ZH.replace(
                    "## 1. 核心心智模型\n",
                    "## 1. 核心心智模型\n\n![符号链接越界](../assets/dental-care/symlink-escape.png)\n",
                ),
                encoding="utf-8",
            )
            _expect_single_error(
                check_asset_file(symlink_note, target="local", sink_root=kb),
                "local_image",
                "neg-local-img-symlink-escape",
                failures,
            )

        # --- Slice 4 (v2): Cloud-target image leak blocking ([INV-NO-PUBLIC-LEAK]) & Two-Phase Pending-Sync Flush ---
        # 4a. Negative: relative Markdown, non-HTTPS Markdown, Obsidian wikilink image, and non-HTTPS HTML <img> on cloud
        cloud_img_leaks = [
            ("rel-md-parent", "![plate](../assets/dental-care/wisdom-tooth-ice-pack-1.png)"),
            ("rel-md-direct", "![plate](assets/dental-care/wisdom-tooth-ice-pack-1.png)"),
            ("rel-md-angle", "![plate](<../assets/dental-care/ice pack 1.png>)"),
            ("http-md", "![plate](http://example.com/plate.png)"),
            ("data-md", "![plate](data:image/png;base64,iVBORw0KGgo=)"),
            ("obsidian-rel", "![[assets/dental-care/wisdom-tooth-ice-pack-1.png]]"),
            ("obsidian-bare-sized", "![[wisdom-tooth-ice-pack-1.png|400]]"),
            ("obsidian-parent-webp", "![[../assets/dental-care/wisdom-tooth-ice-pack-2.webp]]"),
            ("html-rel", '<img src="../assets/dental-care/wisdom-tooth-ice-pack-1.png" alt="plate">'),
            ("html-http", '<img src="http://example.com/plate.png" alt="plate">'),
            ("html-data", '<img src="data:image/png;base64,iVBORw0KGgo=" alt="plate">'),
            ("html-missing-src", '<img alt="broken">'),
        ]
        for sub_label, leak_embed in cloud_img_leaks:
            checks += 1
            cloud_leak_doc = VALID_CONCEPT_PRO_EN.replace(
                "## 1. Core Mental Model\n",
                f"## 1. Core Mental Model\n\n{leak_embed}\n",
            )
            _expect_single_error(
                check_asset_text(cloud_leak_doc, label=f"neg-cloud-img-{sub_label}", target="cloud"),
                "cloud_image_leak",
                f"neg-cloud-img-{sub_label}",
                failures,
            )

        # 4b. Negative: /tmp/ and /private/tmp/ paths blocked on cloud target
        for sub_label, tmp_path in [
            ("unix-tmp", "- Temp image `/tmp/codex-image-1.png`"),
            ("unix-private-tmp", "- Temp image `/private/tmp/plate.png`"),
        ]:
            checks += 1
            tmp_leak_doc = VALID_CONCEPT_PRO_EN.replace("- Session pitfall:", f"{tmp_path}\n- Session pitfall:")
            _expect_single_error(
                check_asset_text(tmp_leak_doc, label=f"neg-cloud-path-{sub_label}", target="cloud"),
                "cloud_path_leak",
                f"neg-cloud-path-{sub_label}",
                failures,
            )

        # 4c. Positive: HTTPS Markdown image, HTTPS HTML <img>, non-image Obsidian wikilink, and fenced code on cloud PASS
        checks += 1
        cloud_safe_imgs = VALID_CONCEPT_PRO_EN.replace(
            "## 1. Core Mental Model\n",
            "## 1. Core Mental Model\n\n"
            "![public diagram](https://example.com/idempotency.png)\n"
            '<img src="https://cdn.example.com/idempotency-flow.webp" alt="flow">\n'
            "See also ![[Related Architecture Note]].\n"
            "```markdown\n![example](../assets/demo.png)\n```\n",
        )
        res_cloud_safe = check_asset_text(cloud_safe_imgs, label="pos-cloud-https-and-safe-syntax", target="cloud")
        if not res_cloud_safe["passed"] or res_cloud_safe["errors"]:
            failures.append(f"pos-cloud-https-and-safe-syntax expected PASS, got {res_cloud_safe}")

        # 4d. Two-phase Pending-Sync Flush: pending local note with valid relative image passes target=auto (local),
        #     fails target=cloud with cloud_image_leak until stripped
        checks += 1
        pending_img_note = note_dir / "pending-feishu-illustrated.md"
        pending_img_text = note_1_text.replace(
            "target_sink: local-markdown\n",
            "target_sink: feishu\nsync_status: pending\n",
        )
        pending_img_note.write_text(pending_img_text, encoding="utf-8")
        res_pending_img_auto = check_asset_file(pending_img_note, target="auto")
        if not res_pending_img_auto["passed"] or res_pending_img_auto["target"] != "local":
            failures.append(f"pos-pending-illustrated-auto expected local PASS, got {res_pending_img_auto}")
        _expect_single_error(
            check_asset_file(pending_img_note, target="cloud"),
            "cloud_image_leak",
            "neg-pending-illustrated-forced-cloud",
            failures,
        )

    # --- Slice 5: Soft Warnings (non-blocking exit 0) & CLI --json / --previous ---
    # 30. Soft warning ZH (control-theory 闭环 + 值得注意的是) must WARN without failing
    checks += 1
    soft_warn_zh = VALID_CONCEPT_ZH.replace(
        "网络超时只表示响应丢失，不能等价于服务端未落库。",
        "值得注意的是，在控制论闭环系统中，网络超时只表示响应丢失，不能等价于服务端未落库。",
    )
    res_sw_zh = check_asset_text(soft_warn_zh, label="soft-warn-zh", target="local")
    if not res_sw_zh["passed"] or res_sw_zh["errors"]:
        failures.append(f"soft-warn-zh must PASS (non-blocking), got {res_sw_zh}")
    elif not any(w.startswith("style_warning:") for w in res_sw_zh["warnings"]):
        failures.append(f"soft-warn-zh expected style_warning, got {res_sw_zh['warnings']}")

    # 31. Soft warning EN (closed-loop + delve into) must WARN without failing
    checks += 1
    soft_warn_en = VALID_CONCEPT_EN.replace(
        "Viewers process auditory continuity faster than visual scene shifts",
        "When we delve into closed-loop feedback timing, viewers process auditory continuity faster than visual scene shifts",
    )
    res_sw_en = check_asset_text(soft_warn_en, label="soft-warn-en", target="cloud")
    if not res_sw_en["passed"] or res_sw_en["errors"]:
        failures.append(f"soft-warn-en must PASS (non-blocking), got {res_sw_en}")
    elif not any(w.startswith("style_warning:") for w in res_sw_en["warnings"]):
        failures.append(f"soft-warn-en expected style_warning, got {res_sw_en['warnings']}")

    # 32. Code-fenced cliché terms must NOT emit style_warning
    checks += 1
    fenced_cliche = VALID_CONCEPT_EN.replace(
        "- Session pitfall:",
        "```python\n# closed-loop PID controller (delve into gain)\n```\n- Session pitfall:",
    )
    res_fenced_cliche = check_asset_text(fenced_cliche, label="pos-fenced-no-soft-warn", target="cloud")
    if not res_fenced_cliche["passed"] or res_fenced_cliche["warnings"]:
        failures.append(f"pos-fenced-no-soft-warn expected 0 warnings, got {res_fenced_cliche}")

    # 33. End-to-end CLI invocation with --previous, --target, --sink-root, --json (exit 0 on soft warning, exit 1 on hard error)
    checks += 1
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        before_p = tmp / "before.md"
        after_p = tmp / "after.md"
        sw_p = tmp / "soft_warn.md"
        leak_p = tmp / "cloud_leak.md"
        before_p.write_text(merge_before, encoding="utf-8")
        after_p.write_text(merge_after_good, encoding="utf-8")
        sw_p.write_text(soft_warn_en, encoding="utf-8")
        leak_p.write_text(cloud_abs_path, encoding="utf-8")

        buf = io.StringIO()
        with redirect_stdout(buf):
            rc_merge = main([str(after_p), "--previous", str(before_p), "--target", "local", "--json"])
        payload_merge = json.loads(buf.getvalue())
        if rc_merge != 0 or not payload_merge.get("passed"):
            failures.append(f"cli-merge-json expected rc=0 & passed=True, got rc={rc_merge}, {payload_merge}")

        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            rc_sw = main([str(sw_p), "--target", "cloud", "--json"])
        payload_sw = json.loads(buf2.getvalue())
        if rc_sw != 0 or not payload_sw.get("passed") or not payload_sw.get("warnings"):
            failures.append(f"cli-soft-warn-json expected rc=0 with warnings, got rc={rc_sw}, {payload_sw}")

        buf3 = io.StringIO()
        with redirect_stdout(buf3):
            rc_leak = main([str(leak_p), "--target", "cloud", "--json"])
        payload_leak = json.loads(buf3.getvalue())
        if rc_leak != 1 or payload_leak.get("passed") or not any(
            e.startswith("cloud_path_leak:") for e in payload_leak.get("errors", [])
        ):
            failures.append(f"cli-cloud-leak-json expected rc=1 with cloud_path_leak, got rc={rc_leak}, {payload_leak}")

        # 33b. End-to-end CLI v2 checks: --sink-root containment, >2 image soft warning exit 0, cloud image leak exit 1
        cli_kb = tmp / "kb"
        cli_note_dir = cli_kb / "dental-care"
        cli_assets_dir = cli_kb / "assets" / "dental-care"
        cli_note_dir.mkdir(parents=True)
        cli_assets_dir.mkdir(parents=True)
        for idx in (1, 2, 3):
            (cli_assets_dir / f"plate-{idx}.png").write_bytes(b"png")
        (tmp / "escape.png").write_bytes(b"png")

        cli_3img = cli_note_dir / "three.md"
        cli_3img.write_text(
            VALID_CONCEPT_GENERAL_ZH.replace(
                "## 1. 核心心智模型\n",
                "## 1. 核心心智模型\n\n"
                "![p1](../assets/dental-care/plate-1.png)\n"
                "![p2](../assets/dental-care/plate-2.png)\n"
                "![p3](../assets/dental-care/plate-3.png)\n",
            ),
            encoding="utf-8",
        )
        buf4 = io.StringIO()
        with redirect_stdout(buf4):
            rc_3img = main([str(cli_3img), "--target", "local", "--sink-root", str(cli_kb), "--json"])
        payload_3img = json.loads(buf4.getvalue())
        if (
            rc_3img != 0
            or not payload_3img.get("passed")
            or payload_3img.get("track") != "general"
            or not any(w.startswith("image_warning:") for w in payload_3img.get("warnings", []))
        ):
            failures.append(f"cli-3img-soft-warn expected rc=0 + image_warning + track=general, got rc={rc_3img}, {payload_3img}")

        cli_escape = cli_note_dir / "escape.md"
        cli_escape.write_text(
            VALID_CONCEPT_GENERAL_ZH.replace(
                "## 1. 核心心智模型\n",
                "## 1. 核心心智模型\n\n![esc](../../escape.png)\n",
            ),
            encoding="utf-8",
        )
        buf5 = io.StringIO()
        with redirect_stdout(buf5):
            rc_esc = main([str(cli_escape), "--target", "local", "--sink-root", str(cli_kb), "--json"])
        payload_esc = json.loads(buf5.getvalue())
        if rc_esc != 1 or payload_esc.get("passed") or not any(
            e.startswith("local_image:") for e in payload_esc.get("errors", [])
        ):
            failures.append(f"cli-sink-root-escape expected rc=1 + local_image, got rc={rc_esc}, {payload_esc}")

        buf6 = io.StringIO()
        with redirect_stdout(buf6):
            rc_cloud_img = main([str(cli_3img), "--target", "cloud", "--json"])
        payload_cloud_img = json.loads(buf6.getvalue())
        if rc_cloud_img != 1 or payload_cloud_img.get("passed") or not any(
            e.startswith("cloud_image_leak:") for e in payload_cloud_img.get("errors", [])
        ):
            failures.append(f"cli-cloud-img-leak expected rc=1 + cloud_image_leak, got rc={rc_cloud_img}, {payload_cloud_img}")

    if failures:
        print("SEAM 2A SELF-TEST FAILED:")
        for item in failures:
            print(f"  - {item}")
        return 1

    print(f"SEAM 2A SELF-TEST PASSED ({checks}/{checks} checks green)")
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Seam 2A offline contract checker for zsh-learn Knowledge Assets and non-destructive merges"
    )
    parser.add_argument("file", nargs="?", type=Path, help="Path to Markdown Knowledge Asset")
    parser.add_argument(
        "--target",
        choices=["auto", "local", "cloud"],
        default="auto",
        help="Target sink class for privacy enforcement (default: auto)",
    )
    parser.add_argument(
        "--previous",
        type=Path,
        default=None,
        help="Prior file before merge to verify [INV-NON-DESTRUCTIVE-MERGE]",
    )
    parser.add_argument(
        "--sink-root",
        type=Path,
        default=None,
        help="Optional explicit Knowledge Sink root directory for relative image containment checks",
    )
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON output")
    parser.add_argument("--self-test", action="store_true", help="Run built-in Seam 2A self-test suite")

    args = parser.parse_args(argv)
    if args.self_test:
        return run_self_test()

    if not args.file:
        parser.print_help()
        return 2

    try:
        res = check_asset_file(
            args.file,
            target=args.target,
            previous_path=args.previous,
            sink_root=args.sink_root,
        )
    except OSError as exc:
        if args.json:
            print(json.dumps({"passed": False, "errors": [f"io: {exc}"]}, ensure_ascii=False))
        else:
            print(f"FAIL | cannot read file: {exc}")
        return 1

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if res["passed"] else "FAIL"
        print(
            f"{status} | target={res['target']} | asset_type={res['asset_type']} "
            f"| errors={len(res['errors'])} | warnings={len(res['warnings'])} | file={res['file']}"
        )
        for err in res["errors"]:
            print(f"  ERROR: {err}")
        for warn in res["warnings"]:
            print(f"  WARN:  {warn}")
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
