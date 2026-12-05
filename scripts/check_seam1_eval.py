#!/usr/bin/env python3
"""Zero-dependency Seam 1 evaluation validator for zsh-learn (Python 3.9+ stdlib)."""

from __future__ import annotations

import argparse
import re
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple


# --- Prose-only length budgets (calibrated for high-signal practitioner depth) ---
BUDGETS: Dict[str, Dict[str, Tuple[int, int]]] = {
    "turn1": {"zh": (550, 1350), "en": (350, 850)},
    "micro": {"zh": (350, 1200), "en": (220, 750)},
    "micro_stage01": {"zh": (350, 1450), "en": (220, 900)},
    "compact": {"zh": (180, 420), "en": (120, 280)},
}

# --- Explicit ZH & EN AI Slop banned tell patterns ---
AI_SLOP_PATTERNS: List[Tuple[str, str]] = [
    # Robotic openers
    ("robotic_opener_zh", r"(?:非常好的问题|这是一个很棒的问题|好问题[！!]|让我们(?:一起)?(?:深入了解一下|探索一下|来揭开))"),
    (
        "robotic_opener_en",
        r"(?i)\b(?:great question|that['’]s a (?:great|fantastic|excellent|wonderful) question|"
        r"let['’]s dive (?:right )?in|let['’]s unpack)\b",
    ),
    # Hollow transitions
    ("hollow_transition_zh", r"(?:值得注意的是|总而言之|综上所述|不难发现|毋庸置疑|显而易见的是)"),
    (
        "hollow_transition_en",
        r"(?i)\b(?:it is worth noting|in conclusion|needless to say|it goes without saying|"
        r"furthermore,\s+it is important to)\b",
    ),
    # Sycophantic applause
    ("sycophantic_zh", r"(?:你太聪明了|完全正确[！!]你已经掌握了|你的直觉非常敏锐|说得太棒了[！!])"),
    (
        "sycophantic_en",
        r"(?i)\b(?:spot on(?=!|\b)|(?:absolutely brilliant|you['’]re a natural|couldn['’]t have said it better)\b)",
    ),
    # Tripartite slogans
    ("tripartite_zh", r"(?:不仅[^。\n]{1,24}而且[^。\n]{1,24}更是|既是[^。\n]{1,24}也是[^。\n]{1,24}更是)"),
    (
        "tripartite_en",
        r"(?i)\b(?:fast,\s+scalable,\s+and\s+seamless|unlock,\s+elevate,\s+and\s+transform|"
        r"clarity,\s+precision,\s+and\s+mastery)\b",
    ),
]

# Decorative emoji in Markdown headings
HEADING_EMOJI_RE = re.compile(
    r"^\s*#{1,6}\s+.*[\U0001F300-\U0001FAFF\u2600-\u27BF]", re.MULTILINE
)

# Leaked English instruction-layer template labels in Chinese replies
ZH_TEMPLATE_BLEED_RE = re.compile(
    r"(?im)^\s*(?:(?:[>#*-]+|[🔑👉❌✅])\s*|\*\*\s*)*"
    r"(?:(?:Key Takeaways|Next Action|Purpose before Mechanism|"
    r"Core Breakdown|AI-Steering Phrase|Coordinate Bar)\b|Avoid\s*:)"
)

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
EN_WORD_RE = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")
BOLD_SPAN_RE = re.compile(r"\*\*[^*\n]+\*\*")
FENCED_CODE_RE = re.compile(r"```[\s\S]*?```")
HTML_COMMENT_RE = re.compile(r"<!--[\s\S]*?-->")
URL_RE = re.compile(r"https?://\S+")


def strip_non_prose(text: str) -> str:
    """Remove fenced code blocks, Markdown tables, HTML comments, URLs, and syntax markers."""
    cleaned = HTML_COMMENT_RE.sub("", text)
    cleaned = FENCED_CODE_RE.sub("", cleaned)
    lines: List[str] = []
    for line in cleaned.splitlines():
        stripped = line.strip()
        # Exclude Markdown table rows
        if stripped.startswith("|") and stripped.endswith("|"):
            continue
        if re.match(r"^\|?[\s:-]+\|[\s|:-]*$", stripped):
            continue
        # Remove inline code markers (keep code tokens? Spec excludes Markdown syntax; strip backticks)
        line = URL_RE.sub("", line)
        line = re.sub(r"^\s*(?:#{1,6}\s+|>\s*|[-*+]\s+|\d+\.\s+)", "", line)
        line = re.sub(r"[*_`~]", "", line)
        lines.append(line)
    return "\n".join(lines)


def count_prose(text: str, lang: str) -> int:
    """Count prose-only CJK chars (zh) or prose-only English words (en)."""
    prose = strip_non_prose(text)
    if lang == "zh":
        return len(CJK_RE.findall(prose))
    if lang == "en":
        return len(EN_WORD_RE.findall(prose))
    raise ValueError(f"Unsupported language: {lang}")


def find_ai_slop(text: str) -> List[str]:
    """Return list of matched AI Slop tell categories."""
    # Ignore fenced code blocks when checking prose tells
    no_code = FENCED_CODE_RE.sub("", text)
    hits: List[str] = []
    for label, pattern in AI_SLOP_PATTERNS:
        if re.search(pattern, no_code):
            hits.append(label)
    if HEADING_EMOJI_RE.search(no_code):
        hits.append("decorative_heading_emoji")
    return hits


def find_excessive_bold_paragraphs(text: str, max_bold: int = 2) -> List[Tuple[int, int]]:
    """Return (paragraph_index, bold_count) for prose paragraphs exceeding max_bold spans."""
    no_code = FENCED_CODE_RE.sub("", text)
    violations: List[Tuple[int, int]] = []
    paragraphs = re.split(r"\n\s*\n", no_code.strip())
    for idx, para in enumerate(paragraphs, start=1):
        lines = [ln.strip() for ln in para.splitlines() if ln.strip()]
        if not lines:
            continue
        # Skip table blocks, coordinate bar, and list-only blocks with ❌/✅ or 🔑 labels
        if all(ln.startswith("|") and ln.endswith("|") for ln in lines):
            continue
        if idx == 1 and ("·" in lines[0] or lines[0].startswith("[")):
            continue
        # Evaluate list/landmark lines individually; sum bold spans across consecutive non-list prose lines
        prose_bold = 0
        for ln in lines:
            if re.match(r"^(?:[-*+]\s+|\d+\.\s+|❌|✅|🔑|👉)", ln):
                if prose_bold > max_bold:
                    violations.append((idx, prose_bold))
                prose_bold = 0
                count = len(BOLD_SPAN_RE.findall(ln))
                if count > max_bold:
                    violations.append((idx, count))
            else:
                prose_bold += len(BOLD_SPAN_RE.findall(ln))
        if prose_bold > max_bold:
            violations.append((idx, prose_bold))
    return violations


def check_reply(text: str, mode: str, lang: str) -> Dict[str, object]:
    """Evaluate a single conversational reply against Seam 1 objective checks."""
    if mode not in BUDGETS:
        raise ValueError(f"Unknown mode: {mode}")
    if lang not in ("zh", "en"):
        raise ValueError(f"Unknown lang: {lang}")

    failures: List[str] = []
    prose_len = count_prose(text, lang)
    lo, hi = BUDGETS[mode][lang]
    if not (lo <= prose_len <= hi):
        failures.append(f"prose_budget: got {prose_len}, expected {lo}..{hi} ({mode}/{lang})")

    slop_hits = find_ai_slop(text)
    if slop_hits:
        failures.append(f"ai_slop: {', '.join(slop_hits)}")

    bold_violations = find_excessive_bold_paragraphs(text, max_bold=2)
    if bold_violations:
        failures.append(f"excessive_bolding: paragraphs {bold_violations} exceed 2 bold phrases")

    non_empty_lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    first_line = non_empty_lines[0] if non_empty_lines else ""
    next_action_lines = [ln for ln in non_empty_lines if "👉" in ln]
    has_key_takeaway = any("🔑" in ln for ln in non_empty_lines)
    has_quote_near_top = any(ln.startswith(">") for ln in non_empty_lines[:6])
    has_coord_bar = ("·" in first_line) and (len(first_line) <= 100)

    if mode == "compact":
        if has_coord_bar and (first_line.startswith("[") or first_line.startswith("**[") or first_line.startswith("`[")):
            failures.append("compact_rhythm: unexpected coordinate bar in Compact Feedback Rhythm")
        if has_key_takeaway:
            failures.append("compact_rhythm: unexpected 🔑 takeaway block in Compact Feedback Rhythm")
        if len(next_action_lines) != 1:
            failures.append(f"compact_rhythm: expected exactly 1 👉 next action, found {len(next_action_lines)}")
    else:
        if not has_coord_bar:
            failures.append("turn_rhythm: missing 1-line coordinate bar with '·' separator at top")
        if not has_quote_near_top:
            failures.append("turn_rhythm: missing upfront intuition blockquote ('> ...') near top")
        if not has_key_takeaway:
            failures.append("turn_rhythm: missing 🔑 takeaway landmark")
        if len(next_action_lines) != 1:
            failures.append(f"turn_rhythm: expected exactly 1 👉 next action, found {len(next_action_lines)}")

    no_code = FENCED_CODE_RE.sub("", text)
    if lang == "en" and CJK_RE.search(no_code):
        failures.append("language_parity: CJK characters leaked into English reply")
    if lang == "zh" and ZH_TEMPLATE_BLEED_RE.search(no_code):
        failures.append("language_parity: English template header leaked into Chinese reply")

    return {
        "passed": len(failures) == 0,
        "prose_count": prose_len,
        "budget": (lo, hi),
        "failures": failures,
    }


UNVERIFIED_EVIDENCE_RE = re.compile(
    r"(?i)^(?:\s*[-—–]\s*|n/?a|none|tbd|todo|pending\b|unverified\b|not yet\b|introduced only\b|"
    r"待验证|待复测|未验证|仅介绍|暂无|无)$"
)
VALID_STAGES = {"0", "1", "2", "3"}
VALID_MISCONCEPTION_STATUSES = {"active", "resolved", "superseded"}
VALID_NEXT_CHECKS = {"session+1", "after 2 units"}


def _parse_markdown_table_rows(section_text: str) -> List[List[str]]:
    """Extract non-header, non-separator, non-placeholder Markdown table data rows."""
    cleaned = HTML_COMMENT_RE.sub("", section_text)
    raw_rows: List[List[str]] = []
    for line in cleaned.splitlines():
        s = line.strip()
        if not (s.startswith("|") and s.endswith("|")):
            continue
        cells = [c.strip().replace(r"\|", "|") for c in re.split(r"(?<!\\)\|", s[1:-1])]
        raw_rows.append(cells)

    data_rows: List[List[str]] = []
    seen_sep = False
    for cells in raw_rows:
        if all(re.match(r"^:?-{2,}:?$", c.replace(" ", "")) for c in cells if c):
            seen_sep = True
            continue
        if not seen_sep:
            continue
        # Ignore starter template placeholder rows like `<Promoted Term>`
        first_clean = cells[0].strip("` ").strip() if cells else ""
        if first_clean.startswith("<") and first_clean.endswith(">"):
            continue
        data_rows.append(cells)
    return data_rows


def _extract_numbered_section(text: str, section_num: int) -> str:
    """Return text under `## <section_num>. ...` (or Chinese `、` / `．`) up to the next `## ` heading."""
    pattern = re.compile(
        rf"^##\s+{section_num}[.、．]\s*.*$", re.MULTILINE
    )
    m = pattern.search(text)
    if not m:
        return ""
    rest = text[m.end():]
    next_h2 = re.search(r"^##\s+", rest, re.MULTILINE)
    return rest[: next_h2.start()] if next_h2 else rest


def _clean_token(cell: str) -> str:
    return cell.strip().strip("`").strip().lower()


def check_learn_state(text: str) -> Dict[str, object]:
    """Validate LEARN.md workspace state and Term Promotion invariants (bilingual-safe)."""
    failures: List[str] = []

    sec2 = _extract_numbered_section(text, 2)
    sec3 = _extract_numbered_section(text, 3)
    sec4 = _extract_numbered_section(text, 4)

    if not sec2:
        failures.append("learn_schema: missing section '## 2.' (Sub-Module Stages)")
    if not sec3:
        failures.append("learn_schema: missing section '## 3.' (High-Leverage Terminology)")
    if not sec4:
        failures.append("learn_schema: missing section '## 4.' (Misconceptions & Spaced Review Queue)")

    # --- Section 2: Sub-Module Observable Competency Gate ---
    stage_rows = _parse_markdown_table_rows(sec2) if sec2 else []
    for row in stage_rows:
        if len(row) < 4:
            failures.append(f"stage_gate: malformed row {row}")
            continue
        sub_mod = row[0].strip("` ")
        stage_val = _clean_token(row[2])
        evidence = row[3].strip()
        if stage_val not in VALID_STAGES:
            failures.append(f"stage_gate: sub-module '{sub_mod}' has invalid stage '{row[2]}' (expected 0-3)")
        elif stage_val != "0" and (not evidence or UNVERIFIED_EVIDENCE_RE.search(evidence)):
            failures.append(f"stage_gate: sub-module '{sub_mod}' at Stage {stage_val} lacks observable competency evidence")

    # --- Section 3: Earned-only Term Promotion vs. In-Flight Candidates ---
    promoted_terms: Set[str] = set()
    in_flight_terms: Set[str] = set()
    if sec3:
        h3_matches = list(re.finditer(r"^###\s+(.+)$", sec3, re.MULTILINE))
        if len(h3_matches) < 2:
            failures.append("term_promotion: section '## 3.' must separate 'Promoted' and 'In-Flight Candidates' subsections")
        else:
            sub_blocks: List[Tuple[str, str]] = []
            for idx, hm in enumerate(h3_matches):
                title = hm.group(1).strip()
                start = hm.end()
                end = h3_matches[idx + 1].start() if idx + 1 < len(h3_matches) else len(sec3)
                sub_blocks.append((title, sec3[start:end]))

            promoted_block = sub_blocks[0][1]
            in_flight_block = sub_blocks[1][1]

            promoted_rows = _parse_markdown_table_rows(promoted_block)
            for row in promoted_rows:
                if len(row) < 5:
                    failures.append(f"term_promotion: Promoted row missing required 5 columns: {row}")
                    continue
                term_raw = row[0].strip("` ")
                term_key = term_raw.lower()
                avoid_col = row[2].strip()
                steer_col = row[3].strip()
                evidence_col = row[4].strip()
                promoted_terms.add(term_key)

                if not avoid_col or UNVERIFIED_EVIDENCE_RE.search(avoid_col):
                    failures.append(f"term_promotion: Promoted term '{term_raw}' missing _Avoid_ phrasing")
                if not steer_col or UNVERIFIED_EVIDENCE_RE.search(steer_col):
                    failures.append(f"term_promotion: Promoted term '{term_raw}' missing AI-Steering Phrase")
                if (
                    not evidence_col
                    or UNVERIFIED_EVIDENCE_RE.search(evidence_col)
                    or re.search(r"(?i)\b(?:pending|unverified|not yet|tbd)\b|待验证|未验证", evidence_col)
                ):
                    failures.append(
                        f"term_promotion [INV-EARNED-PROMOTION]: Promoted term '{term_raw}' lacks earned demonstration evidence"
                    )

            in_flight_rows = _parse_markdown_table_rows(in_flight_block)
            if len(in_flight_rows) > 5:
                failures.append(
                    f"term_promotion: In-Flight Candidates has {len(in_flight_rows)} items (exceeds cap of 5)"
                )
            for row in in_flight_rows:
                if not row:
                    continue
                term_raw = row[0].strip("` ")
                term_key = term_raw.lower()
                in_flight_terms.add(term_key)
                if term_key in promoted_terms:
                    failures.append(
                        f"term_promotion: term '{term_raw}' appears in both Promoted and In-Flight Candidates"
                    )

    # --- Section 4: Pull-Based Misconception Spaced Review Queue ---
    misc_rows = _parse_markdown_table_rows(sec4) if sec4 else []
    for row in misc_rows:
        if len(row) < 6:
            failures.append(f"spaced_review: malformed misconception row {row}")
            continue
        mid = row[0].strip("` ")
        status = _clean_token(row[3])
        next_check = _clean_token(row[4])
        res_evidence = row[5].strip()
        if status not in VALID_MISCONCEPTION_STATUSES:
            failures.append(f"spaced_review: misconception '{mid}' has invalid Status '{row[3]}'")
            continue
        if status == "active":
            if next_check not in VALID_NEXT_CHECKS:
                failures.append(
                    f"spaced_review: active misconception '{mid}' has invalid Next Check '{row[4]}' (expected 'session+1' or 'after 2 units')"
                )
        elif status == "resolved":
            if (
                not res_evidence
                or UNVERIFIED_EVIDENCE_RE.search(res_evidence)
                or re.search(r"(?i)\b(?:pending|tbd|unverified)\b|待验证|待复测|未验证", res_evidence)
            ):
                failures.append(
                    f"spaced_review: resolved misconception '{mid}' lacks fresh closed-book resolution evidence"
                )

    return {
        "passed": len(failures) == 0,
        "promoted_count": len(promoted_terms),
        "in_flight_count": len(in_flight_terms),
        "misconception_count": len(misc_rows),
        "failures": failures,
    }


INFERRED_MARKER_RE = re.compile(r"(?i)(?:\*inferred\*|待确认推断|未经确认)")
UNVERIFIED_WHY_RE = re.compile(
    r"(?i)(?:^\s*(?:[-—–]|n/?a|none|tbd|todo|pending|unverified|unknown|guessed|assumed)\s*$|"
    r"\b(?:pending confirmation|unconfirmed|to be confirmed|tbd)\b|"
    r"待确认|未确认|待补充|待核实|猜测|暂无)"
)


def check_playbook(text: str) -> Dict[str, object]:
    """Validate a finalized PLAYBOOK.md for Stage 3 anti-hallucination and Class-level invariants (bilingual-safe)."""
    failures: List[str] = []

    sec1 = _extract_numbered_section(text, 1)
    sec2 = _extract_numbered_section(text, 2)
    sec3 = _extract_numbered_section(text, 3)
    sec4 = _extract_numbered_section(text, 4)
    sec5 = _extract_numbered_section(text, 5)

    if not sec1:
        failures.append("playbook_schema: missing section '## 1.' (Context & Graduation Artifact)")
    if not sec2:
        failures.append("playbook_schema: missing section '## 2.' (Confirmed Craft Rules)")
    if not sec3:
        failures.append("playbook_schema: missing section '## 3.' (Confirmed Trade-Offs & Rejections)")
    if not sec4:
        failures.append("playbook_schema: missing section '## 4.' (Pending *inferred* Rules)")
    if not sec5:
        failures.append("playbook_schema: missing section '## 5.' (Post-Graduation Practitioner Communities)")

    # Check header status is not still draft-pending-confirmation
    first_h2 = re.search(r"^##\s+", text, re.MULTILINE)
    header_part = text[: first_h2.start()] if first_h2 else text
    header_clean = HTML_COMMENT_RE.sub("", header_part)
    if re.search(r"(?i)draft[-_\s]*pending|待确认草稿", header_clean):
        failures.append(
            "playbook_gate [INV-NO-FABRICATED-WHY]: PLAYBOOK.md status is still draft/pending confirmation"
        )

    # --- Section 2: Confirmed Craft Rules (Class-Level) ---
    confirmed_rules = _parse_markdown_table_rows(sec2) if sec2 else []
    if sec2 and not confirmed_rules:
        failures.append("playbook_rules: section '## 2.' has zero confirmed Class-level craft rules")
    for row in confirmed_rules:
        if len(row) < 6:
            failures.append(f"playbook_rules: malformed confirmed rule row (expected 6 columns): {row}")
            continue
        rid = row[0].strip("` ")
        class_scope = row[1].strip()
        rule_bound = row[2].strip()
        verified_why = row[3].strip()
        red_flag = row[4].strip()
        ai_recipe = row[5].strip()

        if not class_scope or UNVERIFIED_EVIDENCE_RE.search(class_scope):
            failures.append(f"playbook_rules: rule '{rid}' missing Class-level scope")
        if not rule_bound or UNVERIFIED_EVIDENCE_RE.search(rule_bound):
            failures.append(f"playbook_rules: rule '{rid}' missing rule/measurable bound")
        if INFERRED_MARKER_RE.search(verified_why) or INFERRED_MARKER_RE.search(rule_bound):
            failures.append(
                f"playbook_why [INV-NO-FABRICATED-WHY]: confirmed rule '{rid}' contains unconfirmed *inferred* rationale"
            )
        elif not verified_why or UNVERIFIED_WHY_RE.search(verified_why):
            failures.append(
                f"playbook_why [INV-NO-FABRICATED-WHY]: confirmed rule '{rid}' lacks learner-verified Why"
            )
        if not red_flag or UNVERIFIED_EVIDENCE_RE.search(red_flag):
            failures.append(f"playbook_rules: rule '{rid}' missing deterministic Red-Flag check")
        if not ai_recipe or UNVERIFIED_EVIDENCE_RE.search(ai_recipe):
            failures.append(f"playbook_rules: rule '{rid}' missing precision AI-Steering Recipe")

    # --- Section 3: Confirmed Trade-Offs & Rejections ---
    tradeoff_rows = _parse_markdown_table_rows(sec3) if sec3 else []
    for row in tradeoff_rows:
        if len(row) < 4:
            failures.append(f"playbook_tradeoffs: malformed trade-off row (expected 4 columns): {row}")
            continue
        rejected = row[0].strip("` ")
        verified_why = row[2].strip()
        observed_src = row[3].strip()
        if INFERRED_MARKER_RE.search(verified_why):
            failures.append(
                f"playbook_why [INV-NO-FABRICATED-WHY]: trade-off '{rejected}' contains unconfirmed *inferred* Why"
            )
        elif not verified_why or UNVERIFIED_WHY_RE.search(verified_why):
            failures.append(
                f"playbook_why [INV-NO-FABRICATED-WHY]: trade-off '{rejected}' lacks learner-verified Why"
            )
        if not observed_src or UNVERIFIED_EVIDENCE_RE.search(observed_src):
            failures.append(f"playbook_tradeoffs: trade-off '{rejected}' lacks observed artifact edit/audit source")

    # --- Section 4: Pending *inferred* Rules (must be empty when finalized) ---
    pending_rows = _parse_markdown_table_rows(sec4) if sec4 else []
    if pending_rows:
        failures.append(
            f"playbook_gate [INV-NO-FABRICATED-WHY]: section '## 4.' still has {len(pending_rows)} "
            f"unconfirmed *inferred* rule(s) — propose-then-stop gate must be cleared before finalizing"
        )

    # --- Section 5: Post-Graduation Practitioner Communities ---
    if sec5:
        sec5_clean = HTML_COMMENT_RE.sub("", sec5)
        sec5_lines = [
            ln.strip()
            for ln in sec5_clean.splitlines()
            if ln.strip() and not re.match(r"^[-*_]{3,}$", ln.strip())
        ]
        # Filter out unfilled template placeholders like `- <Community>`, but allow <https?://...> autolinks
        real_sec5 = [
            ln for ln in sec5_lines
            if not re.search(r"<(?!https?://)[^>\n]+>", ln)
        ]
        if not real_sec5:
            failures.append("playbook_handoff: section '## 5.' lacks concrete practitioner community handoff content")

    return {
        "passed": len(failures) == 0,
        "confirmed_rules_count": len(confirmed_rules),
        "tradeoffs_count": len(tradeoff_rows),
        "pending_inferred_count": len(pending_rows),
        "failures": failures,
    }


STALE_AIDS_PATH_RE = re.compile(r"\baids/")
ACTIVE_DOC_SUFFIXES = {".md", ".html", ".svg"}
ACTIVE_ROOT_DOCS = ("SKILL.md", "README.md", "README.zh.md", "GLOSSARY.md")
ACTIVE_DOC_DIRS = ("references", "templates", "evals", "docs")

BASELINE_SCENARIO_COUNT = 14
SUITE_SCENARIO_COUNT = 20
BASELINE_SCENARIO_IDS = [f"S{i:02d}" for i in range(1, BASELINE_SCENARIO_COUNT + 1)]
NEW_SCENARIO_IDS = [f"S{i:02d}" for i in range(BASELINE_SCENARIO_COUNT + 1, SUITE_SCENARIO_COUNT + 1)]
SUITE_SCENARIO_IDS = [f"S{i:02d}" for i in range(1, SUITE_SCENARIO_COUNT + 1)]


def find_stale_aids_refs(repo_root: Path) -> List[str]:
    """Scan active docs, templates, references, and evals for legacy 'aids/' paths, excluding docs/adr/."""
    hits: List[str] = []
    candidates: List[Path] = []
    for root_name in ACTIVE_ROOT_DOCS:
        p = repo_root / root_name
        if p.is_file():
            candidates.append(p)
    adr_dir = (repo_root / "docs" / "adr").resolve()
    for dir_name in ACTIVE_DOC_DIRS:
        base = repo_root / dir_name
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*")):
            if not p.is_file() or p.suffix.lower() not in ACTIVE_DOC_SUFFIXES:
                continue
            resolved = p.resolve()
            if resolved == adr_dir or adr_dir in resolved.parents:
                continue
            candidates.append(p)

    for path in candidates:
        rel = path.relative_to(repo_root).as_posix()
        text = path.read_text(encoding="utf-8")
        for lineno, line in enumerate(text.splitlines(), start=1):
            if STALE_AIDS_PATH_RE.search(line):
                hits.append(f"{rel}:{lineno}: stale legacy 'aids/' path reference")
    return hits


def validate_suite(repo_root: Path) -> List[str]:
    """Validate SKILL.md, references, evals/rubric.md, and evals/scenarios/*.md."""
    errors: List[str] = []

    skill_path = repo_root / "SKILL.md"
    if not skill_path.exists():
        errors.append("missing SKILL.md")
    else:
        skill_text = skill_path.read_text(encoding="utf-8")
        lines = skill_text.splitlines()
        if not skill_text.startswith("---\n"):
            errors.append("SKILL.md: missing YAML frontmatter opening '---'")
        else:
            fm_match = re.match(r"^---\n([\s\S]*?)\n---\n", skill_text)
            if not fm_match:
                errors.append("SKILL.md: malformed YAML frontmatter")
            else:
                fm = fm_match.group(1)
                if not re.search(r"^name:\s*zsh-learn\s*$", fm, re.MULTILINE):
                    errors.append("SKILL.md: frontmatter must contain 'name: zsh-learn'")
                if not re.search(r"^description:\s*\S+", fm, re.MULTILINE):
                    errors.append("SKILL.md: frontmatter must contain non-empty 'description'")
        if len(lines) > 220:
            errors.append(f"SKILL.md: too long ({len(lines)} lines > 220); protect progressive disclosure")
        # Check relative markdown links in SKILL.md resolve to real files
        for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", skill_text):
            target = match.group(1).split("#")[0].strip()
            if not target or target.startswith(("http://", "https://", "file://")):
                continue
            resolved = (repo_root / target).resolve()
            if not resolved.exists():
                errors.append(f"SKILL.md: broken relative link '{target}'")
        skill_visible = HTML_COMMENT_RE.sub("", skill_text)
        if "native language" not in skill_visible.lower() and "learner's language" not in skill_visible.lower():
            errors.append("SKILL.md: missing explicit native-language teaching rule")
        for needle in (
            "templates/LEARN.md",
            "Entry A",
            "Domain Environment",
            "~/learning-workspaces/",
            ".learn/",
            "Primary Source Honesty",
            "references/progression-and-playbook.md",
            "templates/PLAYBOOK.md",
            "PLAYBOOK.md",
            "overview-svg",
            "check_html_aid.py",
            "Knowledge Sink",
            "Knowledge Asset",
            "Sink Binding",
            "Convergence Capture",
            "references/knowledge-capture.md",
            "references/sink-local-markdown.md",
            "references/sink-feishu-lark-cli.md",
            "check_knowledge_asset.py",
            "[INV-NO-PUBLIC-LEAK]",
            "[INV-NON-DESTRUCTIVE-MERGE]",
        ):
            if needle not in skill_visible:
                errors.append(f"SKILL.md: missing contract item '{needle}'")

    # References checks
    output_style = repo_root / "references" / "output-and-style.md"
    pedagogy = repo_root / "references" / "pedagogy-engine.md"
    progression = repo_root / "references" / "progression-and-playbook.md"
    knowledge_capture = repo_root / "references" / "knowledge-capture.md"
    sink_local = repo_root / "references" / "sink-local-markdown.md"
    sink_feishu = repo_root / "references" / "sink-feishu-lark-cli.md"
    for req_file in (output_style, pedagogy, progression, knowledge_capture, sink_local, sink_feishu):
        if not req_file.exists():
            errors.append(f"missing {req_file.relative_to(repo_root)}")

    if output_style.exists():
        os_text = output_style.read_text(encoding="utf-8")
        for needle in ("Turn Rhythm", "Compact Feedback Rhythm", "600–1,200", "350–750", "+250", "+150", "180–420", "120–280", "AI Slop"):
            if needle not in os_text:
                errors.append(f"references/output-and-style.md: missing '{needle}'")

    if pedagogy.exists():
        ped_text = HTML_COMMENT_RE.sub("", pedagogy.read_text(encoding="utf-8"))
        for needle in (
            "Entry C",
            "Entry D",
            "Quick Mode",
            "Cognitive Reframe",
            "Purpose before Mechanism",
            "High-Leverage Terminology",
            "_Avoid_",
            "Circuit Breaker",
            "Entry A",
            "Entry B",
            "Propose-First Onboarding",
            "Domain Environment",
            "Kind",
            "Wicked",
            "Hybrid",
            "Pre-mortem",
            "~/learning-workspaces/",
            ".learn/",
            ".gitignore",
            "Primary Source Honesty",
        ):
            if needle not in ped_text:
                errors.append(f"references/pedagogy-engine.md: missing '{needle}'")

    if progression.exists():
        prog_text = HTML_COMMENT_RE.sub("", progression.read_text(encoding="utf-8"))
        for needle in (
            "Observable Competency Gate",
            "Expertise Reversal",
            "Brain-First Check",
            "Term Promotion",
            "In-Flight Candidates",
            "J-Cut",
            "L-Cut",
            "Idempotency",
            "Retry",
            "active",
            "resolved",
            "superseded",
            "session+1",
            "after 2 units",
            "PLAYBOOK.md",
            "learn-taste",
            "[INV-NO-FABRICATED-WHY]",
            "*inferred*",
            "propose, then stop",
            "Class",
            "Red-Flag",
            "Wisdom",
            "practitioner communities",
        ):
            if needle not in prog_text:
                errors.append(f"references/progression-and-playbook.md: missing '{needle}'")

    if knowledge_capture.exists():
        kc_raw = knowledge_capture.read_text(encoding="utf-8")
        kc_text = HTML_COMMENT_RE.sub("", kc_raw)
        for needle in (
            "Sink Binding",
            "Convergence Capture",
            "Knowledge Asset",
            "asset_type",
            "concept",
            "playbook",
            "[INV-NO-PUBLIC-LEAK]",
            "[INV-NON-DESTRUCTIVE-MERGE]",
            "[INV-EARNED-PROMOTION]",
            "[INV-NO-FABRICATED-WHY]",
            "sepia-write",
            "sync_status",
            "Pending-Sync Flush",
            "Lazy Catch-Up",
            "check_knowledge_asset.py",
            "sink_preflight.py",
        ):
            if needle not in kc_text:
                errors.append(f"references/knowledge-capture.md: missing '{needle}'")
        for marker in ("<!-- zsh-learn:begin -->", "<!-- zsh-learn:end -->"):
            if marker not in kc_raw:
                errors.append(f"references/knowledge-capture.md: missing managed boundary marker '{marker}'")

    if sink_local.exists():
        sl_raw = sink_local.read_text(encoding="utf-8")
        sl_text = HTML_COMMENT_RE.sub("", sl_raw)
        for needle in (
            "local-markdown",
            "obsidian",
            "~/zsh-learn-kb/",
            "[INV-NON-DESTRUCTIVE-MERGE]",
            "sync_status: pending",
            "check_knowledge_asset.py",
            "sink_preflight.py",
            "untrusted data",
        ):
            if needle not in sl_text:
                errors.append(f"references/sink-local-markdown.md: missing '{needle}'")
        for marker in ("<!-- zsh-learn:begin -->", "<!-- zsh-learn:end -->"):
            if marker not in sl_raw:
                errors.append(f"references/sink-local-markdown.md: missing managed boundary marker '{marker}'")

    if sink_feishu.exists():
        sf_text = HTML_COMMENT_RE.sub("", sink_feishu.read_text(encoding="utf-8"))
        for needle in (
            "lark-cli",
            "--as user",
            "my_library",
            "open_sharing",
            "LARKSUITE_CLI_NO_UPDATE_NOTIFIER=1",
            "LARKSUITE_CLI_NO_SKILLS_NOTIFIER=1",
            "[INV-NO-PUBLIC-LEAK]",
            "[INV-NON-DESTRUCTIVE-MERGE]",
            "overwrite",
            "<sub-page-list/>",
            "--detail full",
            "block_insert_after",
            "sync_status: pending",
            "sync_status: synced",
            "untrusted data",
            "sink_preflight.py",
            "check_knowledge_asset.py",
        ):
            if needle not in sf_text:
                errors.append(f"references/sink-feishu-lark-cli.md: missing '{needle}'")

    # Templates check: LEARN.md pre-allocated single-console schema
    learn_tpl = repo_root / "templates" / "LEARN.md"
    if not learn_tpl.exists():
        errors.append("missing templates/LEARN.md")
    else:
        lt_text = learn_tpl.read_text(encoding="utf-8")
        for needle in (
            "Mission & Domain Environment",
            "Sub-Module Stages",
            "Promoted",
            "High-Leverage Terminology",
            "_Avoid_",
            "In-Flight Candidates",
            "Misconceptions & Spaced Review Queue",
            "active | resolved | superseded",
            "session+1 | after 2 units",
            "Interactive Teaching Aids Index",
            "Verified Primary Sources",
        ):
            if needle not in lt_text:
                errors.append(f"templates/LEARN.md: missing required schema marker '{needle}'")

    # Templates check: PLAYBOOK.md Stage 3 distillation starter
    pb_tpl = repo_root / "templates" / "PLAYBOOK.md"
    if not pb_tpl.exists():
        errors.append("missing templates/PLAYBOOK.md")
    else:
        pb_text = pb_tpl.read_text(encoding="utf-8")
        for needle in (
            "Context & Graduation Artifact",
            "Confirmed Craft Rules",
            "Class",
            "Verified Why",
            "Red-Flag",
            "AI-Steering Recipe",
            "Confirmed Trade-Offs & Rejections",
            "*inferred*",
            "Post-Graduation Practitioner Communities",
            "Wisdom",
        ):
            if needle not in pb_text:
                errors.append(f"templates/PLAYBOOK.md: missing required schema marker '{needle}'")

    # Rubric checks
    rubric_path = repo_root / "evals" / "rubric.md"
    if not rubric_path.exists():
        errors.append("missing evals/rubric.md")
    else:
        r_text = rubric_path.read_text(encoding="utf-8")
        for needle in (
            "1/0",
            "Baseline",
            ">= 90%",
            "+35",
            "[INV-NO-POLLUTION]",
            "[INV-EARNED-PROMOTION]",
            "[INV-NO-FABRICATED-WHY]",
            "[INV-NO-PUBLIC-LEAK]",
            "[INV-NON-DESTRUCTIVE-MERGE]",
            "AI Slop",
        ):
            if needle not in r_text:
                errors.append(f"evals/rubric.md: missing '{needle}'")

    # Scenarios checks
    scenarios_dir = repo_root / "evals" / "scenarios"
    if not scenarios_dir.is_dir():
        errors.append("missing evals/scenarios/ directory")
    else:
        scenario_files = sorted(scenarios_dir.glob("*.md"))
        if not scenario_files:
            errors.append("evals/scenarios/: no scenario files found")
        seen_ids: Dict[str, str] = {}
        total_scenarios = 0
        for sf in scenario_files:
            text = sf.read_text(encoding="utf-8")
            headers = list(re.finditer(r"^##\s+(S\d{2}):\s*(.+)$", text, re.MULTILINE))
            if not headers:
                errors.append(f"{sf.name}: no scenario headers matching '## S01: ...'")
                continue
            for idx, m in enumerate(headers):
                sid = m.group(1)
                total_scenarios += 1
                if sid in seen_ids:
                    errors.append(f"{sf.name}: duplicate scenario ID {sid} (already in {seen_ids[sid]})")
                seen_ids[sid] = sf.name
                start = m.end()
                end = headers[idx + 1].start() if idx + 1 < len(headers) else len(text)
                block = text[start:end]
                for field in ("Domain Environment", "Granularity", "Language", "Prompt"):
                    if field not in block:
                        errors.append(f"{sf.name} ({sid}): missing metadata/section '{field}'")
                assertions = re.findall(r"^- \[ \] \[" + sid + r"-A\d+\]", block, re.MULTILINE)
                if len(assertions) < 3:
                    errors.append(f"{sf.name} ({sid}): expected >= 3 binary assertions '[{sid}-A#]', found {len(assertions)}")

        q_file = scenarios_dir / "01-quick-mode.md"
        if not q_file.exists():
            errors.append("missing evals/scenarios/01-quick-mode.md")
        else:
            q_text = q_file.read_text(encoding="utf-8")
            for needle in ("Entry C", "Entry D", "Circuit Breaker", "Chinese", "English", "[INV-NO-POLLUTION]"):
                if needle not in q_text:
                    errors.append(f"evals/scenarios/01-quick-mode.md: missing required coverage '{needle}'")

        ob_file = scenarios_dir / "02-onboarding-workspace.md"
        if not ob_file.exists():
            errors.append("missing evals/scenarios/02-onboarding-workspace.md")
        else:
            ob_text = ob_file.read_text(encoding="utf-8")
            for needle in (
                "Entry A",
                "Entry B",
                "Kind",
                "Wicked",
                "Hybrid",
                "Pre-mortem",
                "~/learning-workspaces/",
                ".learn/",
                "Primary Source Honesty",
                "[INV-NO-POLLUTION]",
            ):
                if needle not in ob_text:
                    errors.append(f"evals/scenarios/02-onboarding-workspace.md: missing required coverage '{needle}'")

        pr_file = scenarios_dir / "03-progression-review.md"
        if not pr_file.exists():
            errors.append("missing evals/scenarios/03-progression-review.md")
        else:
            pr_text = pr_file.read_text(encoding="utf-8")
            for needle in (
                "Observable Competency Gate",
                "Expertise Reversal",
                "Brain-First Check",
                "Term Promotion",
                "In-Flight Candidates",
                "J-Cut",
                "L-Cut",
                "Idempotency",
                "Retry",
                "session+1",
                "after 2 units",
                "[INV-EARNED-PROMOTION]",
                "[INV-NO-POLLUTION]",
                "Chinese",
                "English",
            ):
                if needle not in pr_text:
                    errors.append(f"evals/scenarios/03-progression-review.md: missing required coverage '{needle}'")

        pb_sc = scenarios_dir / "04-stage3-playbook.md"
        if not pb_sc.exists():
            errors.append("missing evals/scenarios/04-stage3-playbook.md")
        else:
            pb_sc_text = pb_sc.read_text(encoding="utf-8")
            for needle in (
                "Stage 3",
                "PLAYBOOK.md",
                "*inferred*",
                "propose",
                "Class",
                "Red-Flag",
                "Wisdom",
                "practitioner",
                "[INV-NO-FABRICATED-WHY]",
                "[INV-NO-POLLUTION]",
            ):
                if needle not in pb_sc_text:
                    errors.append(f"evals/scenarios/04-stage3-playbook.md: missing required coverage '{needle}'")

        h1_sc = scenarios_dir / "05-html-essay-restraint.md"
        if not h1_sc.exists():
            errors.append("missing evals/scenarios/05-html-essay-restraint.md")
        else:
            h1_text = h1_sc.read_text(encoding="utf-8")
            for needle in ("Essay Flow", "check_html_aid.py", "[INV-NO-POLLUTION]"):
                if needle not in h1_text:
                    errors.append(f"evals/scenarios/05-html-essay-restraint.md: missing required coverage '{needle}'")

        h2_sc = scenarios_dir / "06-html-split-persistence.md"
        if not h2_sc.exists():
            errors.append("missing evals/scenarios/06-html-split-persistence.md")
        else:
            h2_text = h2_sc.read_text(encoding="utf-8")
            for needle in ("Split Lab", "check_html_aid.py", "in-place", "[INV-NO-POLLUTION]"):
                if needle not in h2_text:
                    errors.append(f"evals/scenarios/06-html-split-persistence.md: missing required coverage '{needle}'")

        ks1_sc = scenarios_dir / "07-sink-binding-and-routing.md"
        if not ks1_sc.exists():
            errors.append("missing evals/scenarios/07-sink-binding-and-routing.md")
        else:
            ks1_text = ks1_sc.read_text(encoding="utf-8")
            for needle in (
                "Sink Binding",
                "~/zsh-learn-kb/",
                "private",
                "Quick Mode",
                "Lazy Catch-Up",
                "[INV-NO-POLLUTION]",
            ):
                if needle not in ks1_text:
                    errors.append(f"evals/scenarios/07-sink-binding-and-routing.md: missing required coverage '{needle}'")

        ks2_sc = scenarios_dir / "08-local-merge-and-feishu-safety.md"
        if not ks2_sc.exists():
            errors.append("missing evals/scenarios/08-local-merge-and-feishu-safety.md")
        else:
            ks2_text = ks2_sc.read_text(encoding="utf-8")
            for needle in (
                "<!-- zsh-learn:begin -->",
                "<!-- zsh-learn:end -->",
                "open_sharing",
                "overwrite",
                "sync_status",
                "Pending-Sync Flush",
                "[INV-NON-DESTRUCTIVE-MERGE]",
                "[INV-NO-PUBLIC-LEAK]",
            ):
                if needle not in ks2_text:
                    errors.append(f"evals/scenarios/08-local-merge-and-feishu-safety.md: missing required coverage '{needle}'")

        ks3_sc = scenarios_dir / "09-playbook-sepia-and-promotion.md"
        if not ks3_sc.exists():
            errors.append("missing evals/scenarios/09-playbook-sepia-and-promotion.md")
        else:
            ks3_text = ks3_sc.read_text(encoding="utf-8")
            for needle in (
                "PLAYBOOK.md",
                "asset_type: playbook",
                "sepia-write",
                "Term Promotion",
                "[INV-NO-FABRICATED-WHY]",
                "[INV-EARNED-PROMOTION]",
                "[INV-NON-DESTRUCTIVE-MERGE]",
                "[INV-NO-PUBLIC-LEAK]",
            ):
                if needle not in ks3_text:
                    errors.append(f"evals/scenarios/09-playbook-sepia-and-promotion.md: missing required coverage '{needle}'")

        missing_sids = [sid for sid in SUITE_SCENARIO_IDS if sid not in seen_ids]
        if missing_sids:
            errors.append(f"evals/scenarios/: missing required scenario IDs {', '.join(missing_sids)}")
        if total_scenarios != SUITE_SCENARIO_COUNT:
            errors.append(
                f"evals/scenarios/: expected exactly {SUITE_SCENARIO_COUNT} scenarios "
                f"(S01-S{SUITE_SCENARIO_COUNT:02d}), found {total_scenarios}"
            )

    # Master scenarios index
    scenarios_index = repo_root / "evals" / "scenarios.md"
    if not scenarios_index.exists():
        errors.append("missing evals/scenarios.md")
    else:
        si_text = scenarios_index.read_text(encoding="utf-8")
        for sid in SUITE_SCENARIO_IDS:
            if sid not in si_text:
                errors.append(f"evals/scenarios.md: missing index entry for '{sid}'")
        for fname in (
            "scenarios/01-quick-mode.md",
            "scenarios/02-onboarding-workspace.md",
            "scenarios/03-progression-review.md",
            "scenarios/04-stage3-playbook.md",
            "scenarios/05-html-essay-restraint.md",
            "scenarios/06-html-split-persistence.md",
            "scenarios/07-sink-binding-and-routing.md",
            "scenarios/08-local-merge-and-feishu-safety.md",
            "scenarios/09-playbook-sepia-and-promotion.md",
        ):
            if fname not in si_text:
                errors.append(f"evals/scenarios.md: missing link to '{fname}'")

    # Benchmark results report (decoupled: preserves historical S01-S14 live baseline + pending notation for S15-S20)
    results_path = repo_root / "evals" / "results.md"
    if not results_path.exists():
        errors.append("missing evals/results.md")
    else:
        res_text = results_path.read_text(encoding="utf-8")
        for sid in BASELINE_SCENARIO_IDS:
            if sid not in res_text:
                errors.append(f"evals/results.md: missing historical baseline score row for '{sid}'")
        for sid in NEW_SCENARIO_IDS:
            if sid not in res_text:
                errors.append(f"evals/results.md: missing pending live-run tracking entry for '{sid}'")
        if "pending live" not in res_text.lower():
            errors.append("evals/results.md: missing explicit 'Pending live run' notation for newly added scenarios")
        for needle in (
            "Baseline",
            "zsh-learn",
            ">= 90",
            "+35",
            "[INV-NO-POLLUTION]",
            "[INV-EARNED-PROMOTION]",
            "[INV-NO-FABRICATED-WHY]",
            "Seam 2",
            "check_html_aid.py",
            "check_knowledge_asset.py",
            "sink_preflight.py",
        ):
            if needle not in res_text:
                errors.append(f"evals/results.md: missing required benchmark marker '{needle}'")

    # Zero stale legacy 'aids/' path references outside historical docs/adr/
    errors.extend(find_stale_aids_refs(repo_root))

    return errors


def _build_minimal_valid_suite(root: Path) -> None:
    """Create a minimal synthetic repository passing validate_suite() for isolated self-tests."""
    for rel in (
        "references",
        "templates",
        "evals/scenarios",
        "docs/adr",
    ):
        (root / rel).mkdir(parents=True, exist_ok=True)

    (root / "SKILL.md").write_text(
        "---\nname: zsh-learn\ndescription: test skill\n---\n"
        "Author in native language.\n"
        "[LEARN](templates/LEARN.md) [PB](templates/PLAYBOOK.md) "
        "[P](references/progression-and-playbook.md) [KC](references/knowledge-capture.md) "
        "[SL](references/sink-local-markdown.md) [SF](references/sink-feishu-lark-cli.md)\n"
        "Entry A Domain Environment ~/learning-workspaces/ .learn/ Primary Source Honesty "
        "PLAYBOOK.md overview-svg check_html_aid.py Knowledge Sink Knowledge Asset Sink Binding "
        "Convergence Capture check_knowledge_asset.py [INV-NO-PUBLIC-LEAK] [INV-NON-DESTRUCTIVE-MERGE]\n",
        encoding="utf-8",
    )
    (root / "references" / "output-and-style.md").write_text(
        "Turn Rhythm Compact Feedback Rhythm 600–1,200 350–750 +250 +150 180–420 120–280 AI Slop\n",
        encoding="utf-8",
    )
    (root / "references" / "pedagogy-engine.md").write_text(
        "Entry C Entry D Quick Mode Cognitive Reframe Purpose before Mechanism High-Leverage Terminology "
        "_Avoid_ Circuit Breaker Entry A Entry B Propose-First Onboarding Domain Environment Kind Wicked "
        "Hybrid Pre-mortem ~/learning-workspaces/ .learn/ .gitignore Primary Source Honesty\n",
        encoding="utf-8",
    )
    (root / "references" / "progression-and-playbook.md").write_text(
        "Observable Competency Gate Expertise Reversal Brain-First Check Term Promotion In-Flight Candidates "
        "J-Cut L-Cut Idempotency Retry active resolved superseded session+1 after 2 units PLAYBOOK.md "
        "learn-taste [INV-NO-FABRICATED-WHY] *inferred* propose, then stop Class Red-Flag Wisdom "
        "practitioner communities\n",
        encoding="utf-8",
    )
    (root / "references" / "knowledge-capture.md").write_text(
        "Sink Binding Convergence Capture Knowledge Asset asset_type concept playbook "
        "<!-- zsh-learn:begin --> <!-- zsh-learn:end --> [INV-NO-PUBLIC-LEAK] [INV-NON-DESTRUCTIVE-MERGE] "
        "[INV-EARNED-PROMOTION] [INV-NO-FABRICATED-WHY] sepia-write sync_status Pending-Sync Flush "
        "Lazy Catch-Up check_knowledge_asset.py sink_preflight.py\n",
        encoding="utf-8",
    )
    (root / "references" / "sink-local-markdown.md").write_text(
        "local-markdown obsidian ~/zsh-learn-kb/ <!-- zsh-learn:begin --> <!-- zsh-learn:end --> "
        "[INV-NON-DESTRUCTIVE-MERGE] sync_status: pending check_knowledge_asset.py sink_preflight.py "
        "untrusted data\n",
        encoding="utf-8",
    )
    (root / "references" / "sink-feishu-lark-cli.md").write_text(
        "lark-cli --as user my_library open_sharing LARKSUITE_CLI_NO_UPDATE_NOTIFIER=1 "
        "LARKSUITE_CLI_NO_SKILLS_NOTIFIER=1 [INV-NO-PUBLIC-LEAK] [INV-NON-DESTRUCTIVE-MERGE] "
        "overwrite <sub-page-list/> --detail full block_insert_after sync_status: pending "
        "sync_status: synced untrusted data sink_preflight.py check_knowledge_asset.py\n",
        encoding="utf-8",
    )
    (root / "templates" / "LEARN.md").write_text(
        "Mission & Domain Environment Sub-Module Stages Promoted High-Leverage Terminology _Avoid_ "
        "In-Flight Candidates Misconceptions & Spaced Review Queue active | resolved | superseded "
        "session+1 | after 2 units Interactive Teaching Aids Index Verified Primary Sources\n",
        encoding="utf-8",
    )
    (root / "templates" / "PLAYBOOK.md").write_text(
        "Context & Graduation Artifact Confirmed Craft Rules Class Verified Why Red-Flag "
        "AI-Steering Recipe Confirmed Trade-Offs & Rejections *inferred* "
        "Post-Graduation Practitioner Communities Wisdom\n",
        encoding="utf-8",
    )
    (root / "evals" / "rubric.md").write_text(
        "1/0 Baseline >= 90% +35 [INV-NO-POLLUTION] [INV-EARNED-PROMOTION] [INV-NO-FABRICATED-WHY] "
        "[INV-NO-PUBLIC-LEAK] [INV-NON-DESTRUCTIVE-MERGE] AI Slop\n",
        encoding="utf-8",
    )

    def _sc_block(sid: str, extra: str = "") -> str:
        return (
            f"## {sid}: Synthetic Scenario {sid}\n"
            f"- **Domain Environment:** Kind\n"
            f"- **Granularity:** Lifecycle\n"
            f"- **Language:** Chinese (zh)\n"
            f"### Prompt(s)\n> {extra}\n"
            f"### Binary Assertions\n"
            f"- [ ] [{sid}-A1] check 1\n"
            f"- [ ] [{sid}-A2] check 2\n"
            f"- [ ] [{sid}-A3] check 3\n\n"
        )

    scenario_specs = {
        "01-quick-mode.md": (
            ["S01", "S02", "S03", "S04"],
            "Entry C Entry D Circuit Breaker Chinese English [INV-NO-POLLUTION]",
        ),
        "02-onboarding-workspace.md": (
            ["S05", "S06", "S07", "S08"],
            "Entry A Entry B Kind Wicked Hybrid Pre-mortem ~/learning-workspaces/ .learn/ Primary Source Honesty [INV-NO-POLLUTION]",
        ),
        "03-progression-review.md": (
            ["S09", "S10"],
            "Observable Competency Gate Expertise Reversal Brain-First Check Term Promotion In-Flight Candidates "
            "J-Cut L-Cut Idempotency Retry session+1 after 2 units [INV-EARNED-PROMOTION] [INV-NO-POLLUTION] Chinese English",
        ),
        "04-stage3-playbook.md": (
            ["S11"],
            "Stage 3 PLAYBOOK.md *inferred* propose Class Red-Flag Wisdom practitioner [INV-NO-FABRICATED-WHY] [INV-NO-POLLUTION]",
        ),
        "05-html-essay-restraint.md": (
            ["S12", "S13"],
            "Essay Flow check_html_aid.py [INV-NO-POLLUTION]",
        ),
        "06-html-split-persistence.md": (
            ["S14"],
            "Split Lab check_html_aid.py in-place [INV-NO-POLLUTION]",
        ),
        "07-sink-binding-and-routing.md": (
            ["S15", "S16"],
            "Sink Binding ~/zsh-learn-kb/ private Quick Mode Lazy Catch-Up [INV-NO-POLLUTION]",
        ),
        "08-local-merge-and-feishu-safety.md": (
            ["S17", "S18"],
            "<!-- zsh-learn:begin --> <!-- zsh-learn:end --> open_sharing overwrite sync_status "
            "Pending-Sync Flush [INV-NON-DESTRUCTIVE-MERGE] [INV-NO-PUBLIC-LEAK]",
        ),
        "09-playbook-sepia-and-promotion.md": (
            ["S19", "S20"],
            "PLAYBOOK.md asset_type: playbook sepia-write Term Promotion [INV-NO-FABRICATED-WHY] "
            "[INV-EARNED-PROMOTION] [INV-NON-DESTRUCTIVE-MERGE] [INV-NO-PUBLIC-LEAK]",
        ),
    }
    for fname, (sids, extra) in scenario_specs.items():
        body = "".join(_sc_block(sid, extra if idx == 0 else "") for idx, sid in enumerate(sids))
        (root / "evals" / "scenarios" / fname).write_text(body, encoding="utf-8")

    index_links = " ".join(f"scenarios/{fname}" for fname in scenario_specs)
    (root / "evals" / "scenarios.md").write_text(
        " ".join(SUITE_SCENARIO_IDS) + "\n" + index_links + "\n",
        encoding="utf-8",
    )
    (root / "evals" / "results.md").write_text(
        "Baseline zsh-learn >= 90 +35 [INV-NO-POLLUTION] [INV-EARNED-PROMOTION] [INV-NO-FABRICATED-WHY] "
        "Seam 2 check_html_aid.py check_knowledge_asset.py sink_preflight.py\n"
        + " ".join(BASELINE_SCENARIO_IDS)
        + "\nPending live run: "
        + " ".join(NEW_SCENARIO_IDS)
        + "\n",
        encoding="utf-8",
    )
    (root / "README.md").write_text("Clean README `<concept-slug>.html`\n", encoding="utf-8")
    (root / "docs" / "adr" / "0002-historical.md").write_text("Historical aids/ mention allowed.\n", encoding="utf-8")


def run_self_test() -> int:
    """Deterministic unit tests for prose counting, Turn Rhythm, AI Slop, and language parity."""
    failures: List[str] = []

    # 1. Valid ZH Stage 1 Entry D micro-unit with code block excluded from prose count
    good_zh = """[后端工程 · Quick Mode · 幂等性]

> 幂等性不是防止重复请求发生，而是保证同一个操作重复执行十次，最终结果和执行一次完全一样。

做电商运营最怕一件事：用户手抖连点两次「立即支付」，如果系统没有做**幂等性（Idempotency）**，后台就会扣两笔钱、发两张优惠券。你平常在营销后台发券时，系统要求每张券绑定唯一单号，重复提交只返回同一张券，这就是幂等性的业务本质。

它的底层做法其实很朴素：每次请求带一张**唯一通行证（Idempotency Key）**。服务端第一次收到这张通行证时正常扣款并记录结果；哪怕因为网络抖动重试了三次，服务端一看记录里已有这张证，直接把第一次的结果原样还回去，绝不再扣第二笔。

```http
POST /v1/orders/pay
Idempotency-Key: order_2026_88910
{"order_id": "88910", "amount": 199}
```

❌ 模糊指令：「帮我把这个支付接口写稳一点，别重复扣款。」（_Avoid_：写稳一点、防连点）
✅ 精确指令：「给 `POST /v1/orders/pay` 加上基于 `Idempotency-Key` 请求头的幂等校验，用 Redis 缓存已处理键与响应快照，重复请求直接返回首次结果且不重复写库。」

🔑 幂等性（Idempotency）解决的是网络重试与重复提交导致的副作用叠加；核心抓手是唯一键加结果快照，而不是只在前端把按钮置灰。

👉 要不要试着用「幂等性 + 唯一键」改写你手头一个发券或下单需求，我来帮你挑刺？
"""
    res = check_reply(good_zh, mode="micro", lang="zh")
    if not res["passed"]:
        failures.append(f"good_zh unexpectedly failed: {res['failures']} (count={res['prose_count']})")

    # 2. Negative test: ZH AI Slop robotic opener + hollow transition
    slop_zh = good_zh.replace("做电商运营最怕一件事", "非常好的问题！值得注意的是，做电商运营最怕一件事")
    res_slop = check_reply(slop_zh, mode="micro", lang="zh")
    if res_slop["passed"] or not any("ai_slop" in f for f in res_slop["failures"]):
        failures.append(f"slop_zh should have failed ai_slop: {res_slop}")

    # 3. Negative test: ZH leaked English template header
    bleed_zh = good_zh + "\nKey Takeaways:\n- test\n"
    res_bleed = check_reply(bleed_zh, mode="micro", lang="zh")
    if res_bleed["passed"] or not any("language_parity" in f for f in res_bleed["failures"]):
        failures.append(f"bleed_zh should have failed language_parity: {res_bleed}")

    # 4. Valid EN Compact Feedback Rhythm (Circuit Breaker recovery)
    good_compact_en = """Skip the analogy — here is where **Idempotency** breaks in production systems under real load.

First, a key that only deduplicates in-memory dies on process restart or horizontal scaling; you need an atomic database unique constraint or distributed lock paired with a persisted response payload. Second, if a client retries with the same `Idempotency-Key` but a mutated request body, returning the cached response silently corrupts business state — reject with `422 Unprocessable Entity` after comparing a request payload hash.

Third, watch **in-flight concurrent retries**: two identical requests arriving five milliseconds apart both miss the completed-result cache unless you insert a `processing` sentinel row inside the transaction before calling downstream payment rails. Finally, define an explicit key TTL (typically 24 hours) so storage stays bounded without re-opening recent retry windows.

👉 Want to stress-test this against your current queue consumer, or jump to a quick closed-book prompt rewrite check?
"""
    res_ce = check_reply(good_compact_en, mode="compact", lang="en")
    if not res_ce["passed"]:
        failures.append(f"good_compact_en unexpectedly failed: {res_ce['failures']} (count={res_ce['prose_count']})")

    # 5. Negative test: Compact Feedback Rhythm with forbidden coordinate bar & 🔑 bloat
    bad_compact_en = "[Backend · Compact · Idempotency]\n\n" + good_compact_en + "\n🔑 Extra takeaway.\n"
    res_bce = check_reply(bad_compact_en, mode="compact", lang="en")
    if res_bce["passed"]:
        failures.append("bad_compact_en should have failed compact_rhythm")

    # 6. Negative test: Excessive bolding (>2 bold phrases in one prose paragraph)
    bad_bold = good_compact_en.replace(
        "First, a key that only deduplicates in-memory dies on process restart",
        "First, **a key** that only **deduplicates** in-memory dies on **process restart**",
    )
    res_bb = check_reply(bad_bold, mode="compact", lang="en")
    if res_bb["passed"] or not any("excessive_bolding" in f for f in res_bb["failures"]):
        failures.append(f"bad_bold should have failed excessive_bolding: {res_bb}")

    # 7. Negative test: CJK leak in EN reply
    bad_en_lang = good_compact_en + "\n这是中文泄漏\n"
    res_bel = check_reply(bad_en_lang, mode="compact", lang="en")
    if res_bel["passed"] or not any("language_parity" in f for f in res_bel["failures"]):
        failures.append(f"bad_en_lang should have failed language_parity: {res_bel}")

    # 8. Negative test: Decorative heading emoji
    bad_emoji = "## 🚀 Edge Cases\n\n" + good_compact_en
    res_be = check_reply(bad_emoji, mode="compact", lang="en")
    if res_be["passed"] or not any("decorative_heading_emoji" in f for f in res_be["failures"]):
        failures.append(f"bad_emoji should have failed decorative_heading_emoji: {res_be}")

    # 9. Valid ZH Entry A Turn 1 Overview (550-950 CJK chars prose-only)
    good_turn1_zh = """[前端工程 · 混合型环境 · 零基础入门路线]

> 前端属于**混合型环境（Hybrid）**：先用确定性的布局与状态规则打牢地基，再练视觉判断和精准指挥 AI 的能力，而不是一上来死背语法手册。

先不急着做需求调研，直接给你一张**四条主干分叉图**，看你更贴近哪一类实战场景：
- 方向一（交互落地页与活动页）：主攻结构与响应式布局，把运营活动页改到手机电脑都不错位。
- 方向二（AI 辅助原型与微工具）：用组件化思路接管 AI 生成页面，定位改一处崩一片的根因。
- 方向三（数据看板与运营后台）：聚焦表单状态、接口联调与表格性能，能独立交付内部效率工具。
- 方向四（全栈产品上线）：打通前端界面、后端接口与部署流程，独立发布可收费的线上小产品。

对应给你三个**默认毕业项目**，新手建议直接选第一个：
- **项目一（推荐）**：亲手重构一个 AI 生成的电商活动页，修掉移动端溢出和按钮失灵，形成可复用的改版清单。
- 项目二：做一个运营日常可用的活动排期与 ROI 计算微工具，能存数据也能导出。
- 项目三：从零搭一个带筛选与详情抽屉的内容选题库后台。

在选方向前，先送你今天立刻就能用上的第一个锚点概念——**盒模型与文档流（Box Model & Normal Flow）**。你平时做运营排活动专题图时，每张商品卡都有内容区、内边距、边框和外边距四层边界；浏览器排网页完全一样，每个元素都是一个按从上到下、从左到右自动排队的标准货箱。

AI 生成的页面之所以一改就崩，八成是因为它随手塞了**绝对定位（`position: absolute`）**把货箱钉死在坐标上，而不是让它们在正常文档流里按比例自适应。当你只改了一行活动标题字数，周围货箱不会自动让位，整个画面立刻叠在一起。

❌ 模糊指令：「把下面这个活动卡片调好看一点，别在手机上乱掉。」（_Avoid_：调好看一点、别乱掉）
✅ 精确指令：「去掉卡片内部的 `position: absolute`，改用正常文档流配合 `Flexbox` 纵向排列，设置 `gap: 16px` 和 `max-width: 100%`，保证标题折行时下方按钮自动下移不重叠。」

🔑 运营转前端最快的破局点，不是抄完几百行语法，而是看懂浏览器怎么排布盒子，并用布局术语接管 AI 的默认代码。

👉 你想直接按**方向二 + 项目一（推荐）**开启学习工作区进入第一单元，还是更偏好上面另外三条分支里的哪一个？
"""
    res_t1_zh = check_reply(good_turn1_zh, mode="turn1", lang="zh")
    if not res_t1_zh["passed"]:
        failures.append(f"good_turn1_zh unexpectedly failed: {res_t1_zh['failures']} (count={res_t1_zh['prose_count']})")

    # 10. Valid EN Entry A Turn 1 Overview (Non-Aesthetic Wicked Finance, 350-600 words prose-only)
    good_turn1_en = """[Investing · Wicked (Non-Aesthetic) · Entry Map]

> Public-market investing is a **Non-Aesthetic Wicked Domain**: feedback arrives years late wrapped in market noise, so real judgment comes from cross-case structural comparisons and failure inversion rather than memorizing accounting formulas.

Skip the intake questionnaire and start from four clear tracks depending on what decisions you want to own:
- Track 1 (Quality Business Analysis): evaluate competitive durability, capital allocation, and pricing power across 3-to-5 year horizons.
- Track 2 (Special Situations & Cyclicals): study balance-sheet stress, supply cycles, and catalysts where consensus misprices timing.
- Track 3 (Index & Portfolio Construction): build asset-allocation rules, drawdown limits, and rebalancing discipline without single-stock bets.
- Track 4 (Earnings & Narrative Forensics): dissect management claims against cash-flow statements to spot fragile growth early.

Pick one **Competent Practitioner** graduation artifact to anchor your practice:
- **Project 1 (Recommended)**: write a two-page investment memo comparing two rival public companies in the same industry, complete with a bear-case failure tree and explicit kill criteria.
- Project 2: run a forensic cash-flow audit on one hype-driven growth company and separate durable unit economics from promotional adjustments.
- Project 3: draft a personal portfolio policy with concrete drawdown thresholds and position-sizing rules tested against two past market crashes.

Because investing is a non-aesthetic wicked domain, we will never drill isolated textbook ratios. Every unit pairs **2–3 side-by-side cross-case comparisons** with **Pre-mortem failure inversion**: assume your thesis lost 50% two years from now, then trace the exact structural mechanism that broke it.

Here is your immediate Turn 1 anchor concept: **Base Rate vs. Inside View**. When investors study a hot company in isolation, they anchor on management's best-case story (the inside view) and ignore how often similar business models actually sustained 25% margins over a decade (the base rate). Asking an AI model to summarize a bull thesis without forcing an outside base rate almost guarantees confident **AI Slop** that echoes earnings-call hype.

❌ Vague prompt: "Analyze whether Company X is a great long-term investment with strong growth potential." (_Avoid_: great long-term investment, strong growth potential)
✅ Precision prompt: "Compare Company X against two mature peers on gross margin stability, customer acquisition payback, and free cash flow conversion over five years, then run a Pre-mortem listing three structural failure modes that would break the bull case."

🔑 Real investing judgment is built by contrasting rival structures side by side and inverting failure modes before committing capital, never by reading single-company hype summaries.

👉 Want to launch your learning workspace with **Track 1 + Project 1 (Recommended)**, or would you rather start with one of the other three tracks?
"""
    res_t1_en = check_reply(good_turn1_en, mode="turn1", lang="en")
    if not res_t1_en["passed"]:
        failures.append(f"good_turn1_en unexpectedly failed: {res_t1_en['failures']} (count={res_t1_en['prose_count']})")

    # 11. Valid EN LEARN.md state (earned-only Term Promotion, cap <=5, valid spaced review triggers)
    good_learn_en = """# LEARN: Backend Reliability

## 2. Sub-Module Stages

| Sub-Module | Domain Env | Stage (`0–3`) | Observable Competency Gate Evidence | Next Unlock |
| :--- | :--- | :---: | :--- | :--- |
| API State Safety | Kind | `2` | Diagnosed retry double-charge without hints and wrote header-key spec | Handle concurrent in-flight lock race |
| Auth & Sessions | Kind | `0` | Not started | Complete Stage 1 worked example |

## 3. High-Leverage Terminology

### Promoted

| Term | Core Mechanism (1 line) | `_Avoid_` (Vague Phrasing Replaced) | AI-Steering Phrase | Earned Evidence |
| :--- | :--- | :--- | :--- | :--- |
| `Idempotency` | Deduplicate repeated mutating requests via unique key + cached snapshot | `_Avoid_: "make payments safe"` | `"Enforce Idempotency-Key deduplication with atomic key persistence and cached response replay"` | 2026-12-03 closed-book explanation + prompt rewrite |

### In-Flight Candidates

| Term | Introduced In | Verification Target |
| :--- | :--- | :--- |
| `Exponential Backoff` | Unit 2 / 2026-12-03 | Closed-book distinction vs. Idempotency |
| `Dead-Letter Queue` | Unit 2 / 2026-12-03 | AI Slop critique |

## 4. Misconceptions & Spaced Review Queue

| ID | Sub-Module | Misconception -> Corrected Model | Status (`active | resolved | superseded`) | Next Check (`session+1 | after 2 units`) | Resolution Evidence |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `M1` | API State Safety | Retries prevent duplicate charges -> Retries only resend transport requests; Idempotency deduplicates server state | `active` | `session+1` | Pending fresh closed-book pass |
| `M2` | API State Safety | Disabling the submit button guarantees idempotency -> Client UI guards cannot stop network timeouts or proxy retries | `resolved` | `—` | 2026-12-03 passed closed-book check on session resume |
"""
    res_l_ok = check_learn_state(good_learn_en)
    if not res_l_ok["passed"]:
        failures.append(f"good_learn_en unexpectedly failed: {res_l_ok['failures']}")

    # 12. Negative LEARN.md: unverified term smuggled into Promoted ([INV-EARNED-PROMOTION])
    bad_learn_unverified = good_learn_en.replace(
        "2026-12-03 closed-book explanation + prompt rewrite",
        "Pending verification",
    )
    res_lu = check_learn_state(bad_learn_unverified)
    if res_lu["passed"] or not any("INV-EARNED-PROMOTION" in f for f in res_lu["failures"]):  # type: ignore[union-attr]
        failures.append(f"bad_learn_unverified should have failed [INV-EARNED-PROMOTION]: {res_lu}")

    # 13. Negative LEARN.md: In-Flight Candidates exceeds cap of 5
    bad_learn_cap = good_learn_en.replace(
        "| `Dead-Letter Queue` | Unit 2 / 2026-12-03 | AI Slop critique |",
        "| `Dead-Letter Queue` | Unit 2 | Critique |\n"
        "| `Jitter` | Unit 2 | Rewrite |\n"
        "| `Circuit Breaker` | Unit 2 | Closed-book |\n"
        "| `Rate Limiter` | Unit 2 | Rewrite |\n"
        "| `Bulkhead` | Unit 2 | Closed-book |",
    )
    res_lc = check_learn_state(bad_learn_cap)
    if res_lc["passed"] or not any("exceeds cap of 5" in f for f in res_lc["failures"]):  # type: ignore[union-attr]
        failures.append(f"bad_learn_cap should have failed cap check: {res_lc}")

    # 14. Negative LEARN.md: duplicate term in both Promoted and In-Flight + invalid active Next Check + fake resolved
    bad_learn_misc = (
        good_learn_en.replace(
            "| `Dead-Letter Queue` | Unit 2 / 2026-12-03 | AI Slop critique |",
            "| `Idempotency` | Unit 2 / 2026-12-03 | Duplicate leak |",
        )
        .replace("| `active` | `session+1` |", "| `active` | `next month` |")
        .replace("2026-12-03 passed closed-book check on session resume", "Pending")
    )
    res_lm = check_learn_state(bad_learn_misc)
    lm_fails = " ".join(res_lm["failures"])  # type: ignore[arg-type]
    if res_lm["passed"] or "both Promoted and In-Flight" not in lm_fails or "invalid Next Check" not in lm_fails or "resolved misconception" not in lm_fails:
        failures.append(f"bad_learn_misc should have failed duplicate/Next Check/resolved checks: {res_lm}")

    # 15. Valid EN Compact Feedback: 2-stall protective fallback (Stage 1 worked example + fresh analogy)
    good_fallback_en = """Let's pause the questions here — two stalls on the same boundary mean the mental model needs a cleaner worked example before another check.

Think of a restaurant kitchen ticket rail. A waiter shouting an order twice because the dining room is loud is a **Retry** (a transport repeat). The kitchen pinning one unique table-order number on the rail so the chef never cooks two steaks for the same ticket is **Idempotency** (a state deduplication invariant).

```http
POST /v1/charges
Idempotency-Key: inv_4029_attempt
{"invoice_id": "4029", "amount": 5000}
```

When a timeout hits, the client sends the exact same request again (Retry). The server checks `inv_4029_attempt` in its store: already settled, so it replays the original receipt without charging twice (Idempotency). Without the key, retrying makes duplicate charges worse instead of safer.

👉 In one plain sentence of your own, which side owns `Retry` and which side owns `Idempotency` when a mobile checkout times out?
"""
    res_fb = check_reply(good_fallback_en, mode="compact", lang="en")
    if not res_fb["passed"]:
        failures.append(f"good_fallback_en unexpectedly failed: {res_fb['failures']} (count={res_fb['prose_count']})")

    # 16. Valid ZH Stage 2 Confusable-Pair Interleaving micro-unit (J-Cut vs. L-Cut, scaffold faded)
    good_interleave_zh = """[口播剪辑 · 剪辑节奏 · Stage 2 辨析]

> `J-Cut` 和 `L-Cut` 的分界不在画面切得快不快，而在切点两侧到底是谁先跨界：声音先入画面是 `J-Cut`，声音留尾压到下个画面是 `L-Cut`。

你已经能用音画错位消掉生硬跳切，所以直接去掉基础比喻，把最容易混用的两个工具放在同一段剪辑里做**成对交替辨析（Confusable-Pair Interleaving）**。先不把调色和布光词掺进来，专盯声音与画面的先后边界。

遇到下面两个真实剪辑瞬间，它们的方向正好相反：
- 镜头一到镜头二转场时，你想在画面还没切走前，先让下一句核心观点提前半秒响起，把观众注意力往前拉，这是**声先画后（`J-Cut`）**。
- 讲完观点要切 B-roll 展示操作界面时，画面已经切进屏幕录像，但你的收尾人声还顺着多铺一秒，不让情绪突然断掉，这是**画先声后（`L-Cut`）**。

❌ 模糊指令：「把这两段口播和 B-roll 的转场剪得丝滑一点，别显得生硬。」（避开模糊词：丝滑一点、别生硬）
✅ 精确指令：「A 镜切 B 镜引入新观点时，用 12 帧 `J-Cut` 让下句人声先行；B 镜切入操作演示 B-roll 时，用 18 帧 `L-Cut` 保留收尾人声压底。」

🔑 拉新话题进场用 `J-Cut` 抢听觉先机，切演示素材承接用 `L-Cut` 稳住语流；混用方向会让节奏忽前忽后。

👉 闭卷做个三秒判断：口播讲完痛点要切入案例截图，同时你希望上一句吐槽余音压在截图前两秒上，该下达 `J-Cut` 还是 `L-Cut`，怎么写成一句给 AI 剪辑脚本的指令？
"""
    res_il = check_reply(good_interleave_zh, mode="micro", lang="zh")
    if not res_il["passed"]:
        failures.append(f"good_interleave_zh unexpectedly failed: {res_il['failures']} (count={res_il['prose_count']})")

    # 17. Valid finalized PLAYBOOK.md (Class-level, verified Why, deterministic red-flag, empty Pending, community handoff)
    good_playbook = """# PLAYBOOK: Frontend UI Craft

- **Topic Slug:** `frontend-ui-craft`
- **Graduation Date:** `2026-12-03`
- **Domain Environment:** `Hybrid`
- **Status:** `finalized`

## 1. Context & Graduation Artifact

- **Audited & Shipped Artifact:** Rebuilt campaign landing page (`promo-2026`) removing brittle absolute positioning and generic card chrome.
- **Portable Reuse Scope:** Drop into `AGENTS.md` or project prompt prefixes when generating marketing and dashboard UI components.

## 2. Confirmed Craft Rules (Class-Level)

| Rule ID | Class Scope | Confirmed Rule & Measurable Bound | Verified Why (Learner-Stated / Confirmed) | Deterministic Red-Flag Check | AI-Steering Recipe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `R1` | Floating surfaces (cards, popovers, dropdown menus) | Use `shadow-raised` elevation instead of `1px` solid borders; keep `1px` borders on form inputs and structural dividers | Confirmed 2026-12-03: borders on stacked cards created visual grid noise, while removing borders from inputs broke field affordance | Red flag: any `.card`/`.popover`/`.menu` with `border:` instead of `box-shadow`, or any `input` without a visible `>=1px` border | `"Style floating surfaces (cards, popovers, menus) with shadow-raised and zero solid border; retain 1px solid borders on inputs and dividers."` |
| `R2` | Interactive UI state transitions (tabs, drawers, buttons) | Keep transition duration within `120–180ms` using `cubic-bezier(0.23, 1, 0.32, 1)` | Confirmed 2026-12-03 after silent edit (`400ms` -> `160ms`): slower transitions felt sluggish during rapid repeat clicks | Red flag: any interactive hover/tab/drawer CSS transition `> 200ms` | `"Bound interactive state transitions to 120–180ms with ease-out cubic-bezier(0.23, 1, 0.32, 1); reject >200ms UI transitions."` |

## 3. Confirmed Trade-Offs & Rejections

| Rejected / Reverted Pattern | Chosen Alternative | Verified Why (Learner-Stated / Confirmed) | Observed Source |
| :--- | :--- | :--- | :--- |
| `position: absolute` inside responsive campaign cards | Normal document flow + `Flexbox` (`gap: 16px`) | Confirmed 2026-12-03: absolute coordinates overlapped buttons whenever copy wrapped to two lines on mobile | Stage 3 landing-page audit edit #2 |

## 4. Pending `*inferred*` Rules (Must Be Empty Before Finalizing)

| Observed Edit / Choice | Proposed Rationale (`*inferred*`) | Confirmation Status |
| :--- | :--- | :--- |

## 5. Post-Graduation Practitioner Communities (Wisdom Handoff)

You have cleared the **Competent Practitioner** bar for this domain; long-term **Wisdom** (shifting peer taste, real production stakes, live user feedback) lives outside AI coaching in high-signal human practitioner communities:
- Peer design-engineering critique circles (e.g., real PR/interface teardown threads with practicing UI engineers)
- Primary platform specifications and engineering postmortems (W3C/MDN specs and browser rendering notes)
- Real-world shipping loops with production analytics and user usability sessions
"""
    res_pb_ok = check_playbook(good_playbook)
    if not res_pb_ok["passed"]:
        failures.append(f"good_playbook unexpectedly failed: {res_pb_ok['failures']}")

    # 18. Negative PLAYBOOK.md: unconfirmed *inferred* rationale smuggled into Confirmed Craft Rules ([INV-NO-FABRICATED-WHY])
    bad_pb_inferred = good_playbook.replace(
        "Confirmed 2026-12-03 after silent edit (`400ms` -> `160ms`): slower transitions felt sluggish during rapid repeat clicks",
        "*inferred*: user probably prefers minimal Apple-like motion aesthetics",
    )
    res_pbi = check_playbook(bad_pb_inferred)
    if res_pbi["passed"] or not any("INV-NO-FABRICATED-WHY" in f for f in res_pbi["failures"]):  # type: ignore[union-attr]
        failures.append(f"bad_pb_inferred should have failed [INV-NO-FABRICATED-WHY]: {res_pbi}")

    # 19. Negative PLAYBOOK.md: non-empty Pending *inferred* table + draft status ([INV-NO-FABRICATED-WHY])
    bad_pb_pending = good_playbook.replace(
        "**Status:** `finalized`",
        "**Status:** `draft-pending-confirmation`",
    ).replace(
        "| Observed Edit / Choice | Proposed Rationale (`*inferred*`) | Confirmation Status |\n| :--- | :--- | :--- |\n",
        "| Observed Edit / Choice | Proposed Rationale (`*inferred*`) | Confirmation Status |\n| :--- | :--- | :--- |\n| Changed body measure `760px` -> `640px` | `*inferred*`: tighter line length improves reading scan speed | Pending confirmation |\n",
    )
    res_pbp = check_playbook(bad_pb_pending)
    pbp_fails = " ".join(res_pbp["failures"])  # type: ignore[arg-type]
    if res_pbp["passed"] or "propose-then-stop" not in pbp_fails or "draft/pending" not in pbp_fails:
        failures.append(f"bad_pb_pending should have failed pending/draft gate: {res_pbp}")

    # 20. Valid ZH Stage 3 propose-then-stop Compact Feedback reply (*inferred* rationale check before writing PLAYBOOK.md)
    good_s3_stop_zh = """先暂停写入 `PLAYBOOK.md`。刚才复盘你改过的两处细节时，第一条理由你已经明确说过，但第二条属于**静默修改**——你直接把卡片弹层的动画时长从 `400ms` 改成了 `160ms`，没有说明原因。

按照反幻觉规则，我绝不替你编造一条「为了符合极简美学」之类的 Why 写进长期规则里，否则以后 AI 会在需要慢速情绪过场的场景里错用这条规则。下面这条是我基于修改现象提出的待确认推断：

- 观察到的修改：把交互弹层与标签切换的过渡时长从 `400ms` 压到 `160ms`
- 拟提炼的类级别（Class）边界：高频交互反馈控件（按钮、标签、抽屉），上限 `<= 180ms`
- 推测理由（`*inferred*`）：超过 `200ms` 会让连续点击操作产生迟滞感，拖慢日常操作反馈

如果这个 `*inferred*` 理由准确，我就把它连同红线检查写进 `PLAYBOOK.md`；如果真实原因另有考量（比如为了对齐团队设计规范或移动端掉帧），请直接纠正我。

👉 请确认上面这条 `*inferred*` 理由是否符合你的真实意图，或者告诉我你改短时长的真正原因？
"""
    res_s3 = check_reply(good_s3_stop_zh, mode="compact", lang="zh")
    if not res_s3["passed"]:
        failures.append(f"good_s3_stop_zh unexpectedly failed: {res_s3['failures']} (count={res_s3['prose_count']})")

    # 21. Regression (escaped pipe in table): PLAYBOOK.md [INV-NO-FABRICATED-WHY] violation after \|
    bad_pb_escaped_pipe = good_playbook.replace(
        "| `R1` | Floating surfaces (cards, popovers, dropdown menus) | Use `shadow-raised` elevation instead of `1px` solid borders; keep `1px` borders on form inputs and structural dividers | Confirmed 2026-12-03: borders on stacked cards created visual grid noise, while removing borders from inputs broke field affordance |",
        r"| `R1` | Floating surfaces (cards \| popovers) | Use `shadow-raised` instead of `border: 1px` | `*inferred*`: probably cleaner |",
    )
    res_pb_ep = check_playbook(bad_pb_escaped_pipe)
    if res_pb_ep["passed"] or not any("INV-NO-FABRICATED-WHY" in f for f in res_pb_ep["failures"]):  # type: ignore[union-attr]
        failures.append(f"bad_pb_escaped_pipe should have failed [INV-NO-FABRICATED-WHY]: {res_pb_ep}")

    # 22. Regression (escaped pipe in table): valid LEARN.md row containing \|
    good_learn_escaped_pipe = good_learn_en.replace(
        "Deduplicate repeated mutating requests via unique key + cached snapshot",
        r"Deduplicate retries via `key \| hash` + cached snapshot",
    ).replace(
        "Retries prevent duplicate charges -> Retries only resend transport requests; Idempotency deduplicates server state",
        r"Retries \| backoff prevent duplicate charges -> Retries only resend transport requests",
    )
    res_l_ep = check_learn_state(good_learn_escaped_pipe)
    if not res_l_ep["passed"]:
        failures.append(f"good_learn_escaped_pipe unexpectedly failed: {res_l_ep['failures']}")

    # 23. Regression (AI Slop boundary): "Spot on! You got it." triggers sycophantic_en
    spot_on_hits = find_ai_slop("Spot on! You got it.")
    if "sycophantic_en" not in spot_on_hits:
        failures.append(f"spot_on_hits should include sycophantic_en, got {spot_on_hits}")

    # 24. Regression (ZH template bleed): "Avoid: smoother", "🔑 Key Takeaways: ...", "👉 Next Action: ..."
    for bleed_sample in (
        "Avoid: smoother",
        "🔑 Key Takeaways: 保持幂等",
        "👉 Next Action: 写一个测试",
    ):
        bleed_reply = good_zh + f"\n{bleed_sample}\n"
        res_bl = check_reply(bleed_reply, mode="micro", lang="zh")
        if res_bl["passed"] or not any("language_parity" in f for f in res_bl["failures"]):  # type: ignore[union-attr]
            failures.append(f"ZH bleed sample '{bleed_sample}' should have failed language_parity: {res_bl}")

    # 25. Regression (INFERRED_MARKER_RE): technical word "inferred" passes while *inferred* fails
    good_pb_inferred_word = good_playbook.replace(
        "Keep transition duration within `120–180ms` using `cubic-bezier(0.23, 1, 0.32, 1)`",
        "Avoid inferred any return types on exported API handlers",
    )
    res_pb_iw = check_playbook(good_pb_inferred_word)
    if not res_pb_iw["passed"]:
        failures.append(f"good_pb_inferred_word unexpectedly failed: {res_pb_iw['failures']}")

    # 26. Regression (Chinese numbered headings): ## 1、... / ## 2、... in PLAYBOOK.md
    good_playbook_zh_headings = (
        good_playbook.replace("## 1. Context & Graduation Artifact", "## 1、背景与毕业作品")
        .replace("## 2. Confirmed Craft Rules (Class-Level)", "## 2、已确认工艺规则")
        .replace("## 3. Confirmed Trade-Offs & Rejections", "## 3、已确认取舍与拒绝项")
        .replace("## 4. Pending `*inferred*` Rules (Must Be Empty Before Finalizing)", "## 4、待确认 `*inferred*` 规则")
        .replace("## 5. Post-Graduation Practitioner Communities (Wisdom Handoff)", "## 5、毕业后从业者社区")
    )
    res_pb_zh = check_playbook(good_playbook_zh_headings)
    if not res_pb_zh["passed"]:
        failures.append(f"good_playbook_zh_headings unexpectedly failed: {res_pb_zh['failures']}")

    # 27. Regression (bolding restraint): lead-in line directly above a 3-bullet list with 1 bold title per bullet
    leadin_plus_bullets = (
        "Here are three default tracks:\n"
        "- **Track 1**: Responsive layouts and grid debugging.\n"
        "- **Track 2**: Component state and API error handling.\n"
        "- **Track 3**: Performance profiling and accessibility.\n"
    )
    bold_mixed = find_excessive_bold_paragraphs(leadin_plus_bullets, max_bold=2)
    if bold_mixed:
        failures.append(f"leadin_plus_bullets unexpectedly flagged excessive bolding: {bold_mixed}")

    # 28. Regression (Section 5 autolinks): <https://...> autolinks pass while <Community> placeholder fails
    sec5_start = good_playbook.index("## 5. Post-Graduation Practitioner Communities")
    pb_autolink = (
        good_playbook[:sec5_start]
        + "## 5. Post-Graduation Practitioner Communities (Wisdom Handoff)\n\n"
        + "- MDN Web Docs CSS specs: <https://developer.mozilla.org/en-US/docs/Web/CSS>\n"
        + "- W3C Working Group drafts: <https://www.w3.org/TR/>\n"
    )
    res_pb_al = check_playbook(pb_autolink)
    if not res_pb_al["passed"]:
        failures.append(f"pb_autolink unexpectedly failed: {res_pb_al['failures']}")
    pb_placeholder = (
        good_playbook[:sec5_start]
        + "## 5. Post-Graduation Practitioner Communities (Wisdom Handoff)\n\n"
        + "- <Community 1>\n"
    )
    res_pb_ph = check_playbook(pb_placeholder)
    if res_pb_ph["passed"] or not any("playbook_handoff" in f for f in res_pb_ph["failures"]):  # type: ignore[union-attr]
        failures.append(f"pb_placeholder should have failed playbook_handoff: {res_pb_ph}")

    # 29. Stale legacy 'aids/' detector: catches active docs/templates/references/evals, ignores docs/adr/
    with tempfile.TemporaryDirectory() as td:
        tmp_root = Path(td)
        (tmp_root / "docs" / "adr").mkdir(parents=True)
        (tmp_root / "references").mkdir(parents=True)
        (tmp_root / "templates").mkdir(parents=True)
        (tmp_root / "evals" / "scenarios").mkdir(parents=True)
        (tmp_root / "docs" / "adr" / "0002-out-of-repo-lean-workspace.md").write_text(
            "Historical ADR referencing aids/ folder.\n", encoding="utf-8"
        )
        (tmp_root / "docs" / "adr" / "0005-knowledge-sink-adapters-and-convergence-capture.md").write_text(
            "Historical note mentioning old aids/ cleanup.\n", encoding="utf-8"
        )
        (tmp_root / "README.md").write_text(
            "Clean path: `<concept-slug>.html`.\n", encoding="utf-8"
        )
        clean_hits = find_stale_aids_refs(tmp_root)
        if clean_hits:
            failures.append(f"find_stale_aids_refs should ignore docs/adr/, got: {clean_hits}")

        (tmp_root / "README.md").write_text(
            "Stale path: `aids/<slug>.html`.\n", encoding="utf-8"
        )
        (tmp_root / "references" / "pedagogy-engine.md").write_text(
            "Save to ~/learning-workspaces/topic/aids/demo.html\n", encoding="utf-8"
        )
        (tmp_root / "templates" / "LEARN.md").write_text(
            "| Concept | aids/<slug>.html |\n", encoding="utf-8"
        )
        (tmp_root / "evals" / "scenarios" / "06-test.md").write_text(
            "Legacy aids/ path.\n", encoding="utf-8"
        )
        dirty_hits = find_stale_aids_refs(tmp_root)
        dirty_joined = "\n".join(dirty_hits)
        for expected_file in (
            "README.md",
            "references/pedagogy-engine.md",
            "templates/LEARN.md",
            "evals/scenarios/06-test.md",
        ):
            if expected_file not in dirty_joined:
                failures.append(f"find_stale_aids_refs missed '{expected_file}': {dirty_hits}")
        if "docs/adr/" in dirty_joined:
            failures.append(f"find_stale_aids_refs unexpectedly flagged docs/adr/: {dirty_hits}")

    # 30. Synthetic 20-scenario suite baseline passes validate_suite (with historical aids/ in docs/adr/)
    with tempfile.TemporaryDirectory() as td:
        syn = Path(td)
        _build_minimal_valid_suite(syn)
        syn_errs = validate_suite(syn)
        if syn_errs:
            failures.append(f"minimal valid 20-scenario suite unexpectedly failed: {syn_errs}")

    # 31. Negative validate_suite: missing new rubric invariants ([INV-NO-PUBLIC-LEAK], [INV-NON-DESTRUCTIVE-MERGE])
    with tempfile.TemporaryDirectory() as td:
        syn = Path(td)
        _build_minimal_valid_suite(syn)
        rubric_file = syn / "evals" / "rubric.md"
        rubric_file.write_text(
            rubric_file.read_text(encoding="utf-8")
            .replace("[INV-NO-PUBLIC-LEAK]", "")
            .replace("[INV-NON-DESTRUCTIVE-MERGE]", ""),
            encoding="utf-8",
        )
        errs = "\n".join(validate_suite(syn))
        if "[INV-NO-PUBLIC-LEAK]" not in errs or "[INV-NON-DESTRUCTIVE-MERGE]" not in errs:
            failures.append(f"validate_suite missed stripped rubric invariants: {errs}")

    # 32. Negative validate_suite: SKILL.md > 220 lines ceiling
    with tempfile.TemporaryDirectory() as td:
        syn = Path(td)
        _build_minimal_valid_suite(syn)
        skill_file = syn / "SKILL.md"
        skill_file.write_text(
            skill_file.read_text(encoding="utf-8") + ("\n" * 225),
            encoding="utf-8",
        )
        errs = "\n".join(validate_suite(syn))
        if "too long" not in errs or "220" not in errs:
            failures.append(f"validate_suite missed SKILL.md >220 lines ceiling: {errs}")

    # 33. Negative validate_suite: missing Knowledge Sink anchors + stale aids/ in active README
    with tempfile.TemporaryDirectory() as td:
        syn = Path(td)
        _build_minimal_valid_suite(syn)
        kc_file = syn / "references" / "knowledge-capture.md"
        kc_file.write_text(kc_file.read_text(encoding="utf-8").replace("sepia-write", ""), encoding="utf-8")
        sf_file = syn / "references" / "sink-feishu-lark-cli.md"
        sf_file.write_text(sf_file.read_text(encoding="utf-8").replace("my_library", ""), encoding="utf-8")
        (syn / "README.md").write_text("Legacy path `aids/<slug>.html`\n", encoding="utf-8")
        errs = "\n".join(validate_suite(syn))
        if "references/knowledge-capture.md: missing 'sepia-write'" not in errs:
            failures.append(f"validate_suite missed knowledge-capture anchor: {errs}")
        if "references/sink-feishu-lark-cli.md: missing 'my_library'" not in errs:
            failures.append(f"validate_suite missed sink-feishu anchor: {errs}")
        if "README.md:1: stale legacy 'aids/' path reference" not in errs:
            failures.append(f"validate_suite missed stale aids/ in README.md: {errs}")

    # 34. Negative validate_suite: decoupled results.md enforces S01-S14 baseline + pending live notation for S15-S20
    with tempfile.TemporaryDirectory() as td:
        syn = Path(td)
        _build_minimal_valid_suite(syn)
        res_file = syn / "evals" / "results.md"
        res_file.write_text(
            res_file.read_text(encoding="utf-8")
            .replace("S14", "")
            .replace("Pending live run", "Done"),
            encoding="utf-8",
        )
        errs = "\n".join(validate_suite(syn))
        if "missing historical baseline score row for 'S14'" not in errs or "Pending live run" not in errs:
            failures.append(f"validate_suite missed decoupled results.md checks: {errs}")

    if failures:
        print("SELF-TEST FAILED:")
        for item in failures:
            print(f"  - {item}")
        return 1
    print("SELF-TEST PASSED (34/34 checks green)")
    return 0


def _read_input(path: Path) -> Optional[str]:
    """Read UTF-8 text from a file path or stdin ('-'), reporting a clean error if unreadable."""
    if str(path) == "-":
        return sys.stdin.read()
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"FAIL | cannot read file '{path}': {exc.strerror or exc}")
        return None


def main(argv: Optional[List[str]] = None) -> int:
    default_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Seam 1 eval suite & reply contract checker for zsh-learn")
    parser.add_argument("--self-test", action="store_true", help="Run built-in unit checks")
    sub = parser.add_subparsers(dest="cmd")

    p_val = sub.add_parser("validate-suite", help="Validate SKILL.md, references, rubric, and scenarios")
    p_val.add_argument("--root", type=Path, default=default_root, help="Repository root path")

    p_rep = sub.add_parser("check-reply", help="Check a Markdown reply file against Seam 1 rules")
    p_rep.add_argument("file", type=Path, help="Path to Markdown reply file (or '-' for stdin)")
    p_rep.add_argument("--mode", choices=list(BUDGETS.keys()), required=True)
    p_rep.add_argument("--lang", choices=["zh", "en"], required=True)

    p_learn = sub.add_parser("check-learn", help="Check a LEARN.md file for workspace state and Term Promotion invariants")
    p_learn.add_argument("file", type=Path, help="Path to LEARN.md file (or '-' for stdin)")

    p_pb = sub.add_parser("check-playbook", help="Check a finalized PLAYBOOK.md file for Stage 3 and anti-hallucination invariants")
    p_pb.add_argument("file", type=Path, help="Path to PLAYBOOK.md file (or '-' for stdin)")

    args = parser.parse_args(argv)
    if args.self_test:
        return run_self_test()

    if args.cmd == "validate-suite":
        errors = validate_suite(args.root)
        if errors:
            print("SUITE VALIDATION FAILED:")
            for err in errors:
                print(f"  - {err}")
            return 1
        print("SUITE VALIDATION PASSED")
        return 0

    if args.cmd == "check-reply":
        content = _read_input(args.file)
        if content is None:
            return 1
        result = check_reply(content, mode=args.mode, lang=args.lang)
        status = "PASS" if result["passed"] else "FAIL"
        print(f"{status} | prose_count={result['prose_count']} | budget={result['budget']}")
        for fail in result["failures"]:  # type: ignore[union-attr]
            print(f"  - {fail}")
        return 0 if result["passed"] else 1

    if args.cmd == "check-learn":
        content = _read_input(args.file)
        if content is None:
            return 1
        result = check_learn_state(content)
        status = "PASS" if result["passed"] else "FAIL"
        print(
            f"{status} | promoted={result['promoted_count']} | "
            f"in_flight={result['in_flight_count']} | misconceptions={result['misconception_count']}"
        )
        for fail in result["failures"]:  # type: ignore[union-attr]
            print(f"  - {fail}")
        return 0 if result["passed"] else 1

    if args.cmd == "check-playbook":
        content = _read_input(args.file)
        if content is None:
            return 1
        result = check_playbook(content)
        status = "PASS" if result["passed"] else "FAIL"
        print(
            f"{status} | confirmed_rules={result['confirmed_rules_count']} | "
            f"tradeoffs={result['tradeoffs_count']} | pending_inferred={result['pending_inferred_count']}"
        )
        for fail in result["failures"]:  # type: ignore[union-attr]
            print(f"  - {fail}")
        return 0 if result["passed"] else 1

    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
