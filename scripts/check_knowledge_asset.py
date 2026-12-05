#!/usr/bin/env python3
"""Zero-dependency Seam 3A Knowledge Asset & Merge-Preservation offline contract checker (Python 3.9+ stdlib)."""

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
VALID_TARGET_SINKS = {"local-markdown", "obsidian", "feishu", "feishu-lark-cli"}
CLOUD_SINKS = {"feishu", "feishu-lark-cli"}
VALID_SYNC_STATUSES = {"synced", "pending"}
MANAGED_YAML_KEYS = {
    "asset_type",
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

CONCEPT_SECTION_SPECS: List[Tuple[str, re.Pattern[str]]] = [
    (
        "Core Mental Model / 核心心智模型",
        re.compile(r"(?:core\s+mental\s+model|mental\s+model|核心心智模型|心智模型)", re.IGNORECASE),
    ),
    (
        "60→90 Boundary Traps & Decision Criteria / 边界陷阱与决策标准",
        re.compile(r"(?:boundary\s+traps?|decision\s+criteria|边界陷阱|决策标准|边界与决策)", re.IGNORECASE),
    ),
    (
        "Reference Terminology & AI-Steering Phrases / 参考术语与 AI 指挥短语",
        re.compile(r"(?:terminology|ai[- ]steering|参考术语|术语.*指挥|指挥短语)", re.IGNORECASE),
    ),
    (
        "Verified Sources & Real Session Pitfalls / 权威参考与本次真实踩坑",
        re.compile(r"(?:verified\s+sources?|session\s+pitfalls?|权威参考|真实踩坑|参考来源|踩坑)", re.IGNORECASE),
    ),
]

PLAYBOOK_SECTION_SPECS: List[Tuple[str, re.Pattern[str]]] = [
    (
        "Context & Graduation Artifact / 背景与毕业产物",
        re.compile(r"(?:context|graduation\s+artifact|背景|毕业产物)", re.IGNORECASE),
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
INFERRED_MARKER_RE = re.compile(r"(?i)(?:\*inferred\*|待确认推断|未经确认)")
BACKTICKED_INFERRED_RE = re.compile(r"(?i)`\*inferred\*`")
TABLE_SEP_LINE_RE = re.compile(r"^\s*\|?(?:\s*:?-{3,}:?\s*\|)+\s*:?-{3,}:?\s*\|?\s*$")

# [INV-NO-PUBLIC-LEAK] local filesystem path leak patterns (enforced on target == "cloud")
CLOUD_PATH_LEAK_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("file:// URI", re.compile(r"file://[^\s`'\")>\]]+", re.IGNORECASE)),
    (
        "Unix absolute machine/user path",
        re.compile(
            r"(?<![A-Za-z0-9._:/-])/(?:Users|home|private/var|var/folders|Volumes|root)/[^\s`'\")>\]）」。，；]+"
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


def _validate_sections(asset_type: Optional[str], body: str) -> List[str]:
    if asset_type not in VALID_ASSET_TYPES:
        return []
    specs = CONCEPT_SECTION_SPECS if asset_type == "concept" else PLAYBOOK_SECTION_SPECS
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
            "errors": errors,
            "warnings": warnings,
        }

    resolved_target = _resolve_target(target, fm)
    asset_type = fm.get("asset_type") if isinstance(fm.get("asset_type"), str) else None

    errors.extend(_validate_frontmatter(fm))
    errors.extend(_validate_sections(asset_type, body))
    if resolved_target == "cloud":
        errors.extend(_validate_cloud_paths(fm, raw_blocks, body))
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
        "errors": errors,
        "warnings": warnings,
    }


def check_asset_file(
    path: Path,
    *,
    target: str = "auto",
    previous_path: Optional[Path] = None,
) -> Dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    prev_text = previous_path.read_text(encoding="utf-8") if previous_path is not None else None
    return check_asset_text(text, label=str(path), target=target, previous_text=prev_text)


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

    # 2. Positive EN concept asset (cloud target)
    checks += 1
    res_en = check_asset_text(VALID_CONCEPT_EN, label="pos-concept-en", target="cloud")
    if not res_en["passed"] or res_en["errors"] or res_en["warnings"]:
        failures.append(f"pos-concept-en expected clean PASS, got {res_en}")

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

    # 8. Positive EN playbook asset
    checks += 1
    res_pb = check_asset_text(VALID_PLAYBOOK_EN, label="pos-playbook-en", target="cloud")
    if not res_pb["passed"] or res_pb["errors"] or res_pb["warnings"]:
        failures.append(f"pos-playbook-en expected clean PASS, got {res_pb}")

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

    # 33. End-to-end CLI invocation with --previous, --target, --json (exit 0 on soft warning, exit 1 on hard error)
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

    if failures:
        print("SEAM 3A SELF-TEST FAILED:")
        for item in failures:
            print(f"  - {item}")
        return 1

    print(f"SEAM 3A SELF-TEST PASSED ({checks}/{checks} checks green)")
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Seam 3A offline contract checker for zsh-learn Knowledge Assets and non-destructive merges"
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
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON output")
    parser.add_argument("--self-test", action="store_true", help="Run built-in Seam 3A self-test suite")

    args = parser.parse_args(argv)
    if args.self_test:
        return run_self_test()

    if not args.file:
        parser.print_help()
        return 2

    try:
        res = check_asset_file(args.file, target=args.target, previous_path=args.previous)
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
