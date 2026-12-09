#!/usr/bin/env python3
"""Zero-dependency Seam 1 evaluation validator for zsh-learn (Python 3.9+ stdlib)."""

from __future__ import annotations

import argparse
import re
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple


# --- v2 Prose-only length budgets (aligned with evals/rubric.md & references/output-and-style.md) ---
BUDGETS: Dict[str, Dict[str, Tuple[int, int]]] = {
    "visual_general": {"zh": (100, 400), "en": (70, 260)},
    "visual_pro": {"zh": (160, 600), "en": (110, 380)},
    "quick": {"zh": (1, 150), "en": (1, 90)},
    "circuit_breaker": {"zh": (100, 350), "en": (70, 220)},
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
    r"(?im)(?:^\s*(?:(?:[>#*-]+|[🔑👉❌✅])\s*|[*_]+\s*)*"
    r"(?:(?:Key Takeaways|Next Action|AI-Steering Phrase|Visual Plate)[*_]*\s*:?|"
    r"(?:Key Takeaways|Next Action|AI-Steering Phrase)\b|Avoid[*_]*\s*[:：])|"
    r"(?<![A-Za-z])(?:_Avoid_|Avoid)[*_]*\s*[:：])"
)

# AI-prompting jargon forbidden on track: general (Dual-Track restraint)
GENERAL_AI_JARGON_RE = re.compile(
    r"(?i)(?:\bAI[- ]steering\b|\bAI Slop\b|_Avoid_|避开模糊词|模糊指令|精确指令|可直接对\s*AI\s*说|高杠杆术语)"
)

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
EN_WORD_RE = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")
BOLD_SPAN_RE = re.compile(r"\*\*[^*\n]+\*\*")
FENCED_CODE_RE = re.compile(r"```[\s\S]*?```")
HTML_COMMENT_RE = re.compile(r"<!--[\s\S]*?-->")
MD_IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)]+\)")
OBSIDIAN_IMAGE_RE = re.compile(r"!\[\[[^\]]+\]\]")
HTML_IMG_RE = re.compile(r"(?i)<img\b[^>]*>")
URL_RE = re.compile(r"https?://[^\s|<>()\"'）)」】》，。；！、？]+(?<![?.,;:])")
IMAGE_EMBED_PATTERNS: Tuple[re.Pattern[str], ...] = (
    MD_IMAGE_RE,
    OBSIDIAN_IMAGE_RE,
    HTML_IMG_RE,
)


def _strip_comments_and_code(text: str) -> str:
    """Strip HTML comments and fenced code blocks."""
    return FENCED_CODE_RE.sub("", HTML_COMMENT_RE.sub("", text))


def _sanitize_prose(
    text: str,
    *,
    strip_images: bool = True,
    strip_urls: bool = True,
) -> str:
    """Strip non-prose regions (HTML comments, fenced code, and optionally image embeds and URLs)."""
    cleaned = _strip_comments_and_code(text)
    if strip_images:
        for pat in IMAGE_EMBED_PATTERNS:
            cleaned = pat.sub("", cleaned)
    if strip_urls:
        cleaned = URL_RE.sub("", cleaned)
    return cleaned


def strip_non_prose(text: str) -> str:
    """Remove fenced code blocks, Markdown tables, image embeds, HTML comments, URLs, and syntax markers."""
    cleaned = _sanitize_prose(text, strip_images=True, strip_urls=True)
    lines: List[str] = []
    for line in cleaned.splitlines():
        stripped = line.strip()
        # Exclude Markdown table rows
        if stripped.startswith("|") and stripped.endswith("|"):
            continue
        if re.match(r"^\|?[\s:-]+\|[\s|:-]*$", stripped):
            continue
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
    cleaned = _sanitize_prose(text, strip_images=True, strip_urls=True)
    hits: List[str] = []
    for label, pattern in AI_SLOP_PATTERNS:
        if re.search(pattern, cleaned):
            hits.append(label)
    if HEADING_EMOJI_RE.search(cleaned):
        hits.append("decorative_heading_emoji")
    return hits


def find_excessive_bold_paragraphs(text: str, max_bold: int = 2) -> List[Tuple[int, int]]:
    """Return (paragraph_index, bold_count) for prose paragraphs exceeding max_bold spans."""
    cleaned = _sanitize_prose(text, strip_images=True, strip_urls=True)
    violations: List[Tuple[int, int]] = []
    paragraphs = re.split(r"\n\s*\n", cleaned.strip())
    for idx, para in enumerate(paragraphs, start=1):
        lines = [ln.strip() for ln in para.splitlines() if ln.strip()]
        if not lines:
            continue
        # Skip table blocks
        if all(ln.startswith("|") and ln.endswith("|") for ln in lines):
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


def _has_embedded_image(text: str) -> bool:
    """Return True if non-code text contains any Markdown, Obsidian, or HTML image embed."""
    cleaned = _strip_comments_and_code(text)
    return any(pat.search(cleaned) for pat in IMAGE_EMBED_PATTERNS)


def check_reply(text: str, mode: str, lang: str) -> Dict[str, object]:
    """Evaluate a single v2 conversational reply against Seam 1 objective checks."""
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

    prose_visible = _sanitize_prose(text, strip_images=True, strip_urls=True)
    question_count = len(re.findall(r"[?？]", prose_visible))
    has_next_cue = ("👉" in prose_visible) or (question_count >= 1)

    if mode == "visual_general":
        if question_count < 2:
            failures.append(
                f"curiosity_hooks: expected at least 2 curiosity follow-up hooks ('?' / '？'), found {question_count}"
            )
        if GENERAL_AI_JARGON_RE.search(prose_visible):
            failures.append(
                "dual_track: unexpected AI-prompting jargon in visual_general reply (track: general)"
            )
    elif mode == "visual_pro":
        if ("❌" not in prose_visible) or ("✅" not in prose_visible):
            failures.append(
                "ai_steering_contrast: visual_pro reply must include ❌/✅ vague-vs-precision contrast"
            )
        if question_count < 2:
            failures.append(
                f"curiosity_hooks: expected at least 2 curiosity follow-up hooks ('?' / '？'), found {question_count}"
            )
    elif mode == "quick":
        if _has_embedded_image(text):
            failures.append("zero_image: quick mode must contain strictly 0 embedded images")
    elif mode == "circuit_breaker":
        if _has_embedded_image(text):
            failures.append("zero_image: circuit_breaker mode must contain strictly 0 embedded images by default")
        if not has_next_cue:
            failures.append("next_cue: circuit_breaker reply must close with 1 concrete next cue ('👉' or question)")

    if lang == "en" and CJK_RE.search(prose_visible):
        failures.append("language_parity: CJK characters leaked into English reply")
    if lang == "zh" and ZH_TEMPLATE_BLEED_RE.search(prose_visible):
        failures.append("language_parity: English template header leaked into Chinese reply")

    return {
        "passed": len(failures) == 0,
        "prose_count": prose_len,
        "budget": (lo, hi),
        "failures": failures,
    }


# --- Retired v1 paths & terms forbidden across active docs (excluding docs/adr/, docs/research/, .scratch/) ---
STALE_V1_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("aids/", re.compile(r"\baids/")),
    ("check_html_aid.py", re.compile(r"\bcheck_html_aid\.py\b")),
    ("html-visual-system.md", re.compile(r"\bhtml-visual-system\.md\b")),
    ("progression-and-playbook.md", re.compile(r"\bprogression-and-playbook\.md\b")),
    ("templates/LEARN.md", re.compile(r"\btemplates/LEARN\.md\b")),
    ("templates/PLAYBOOK.md", re.compile(r"\btemplates/PLAYBOOK\.md\b")),
    ("templates/", re.compile(r"\btemplates/")),
    ("scripts/fixtures", re.compile(r"\bscripts/fixtures\b")),
    ("aid-essay-flow.html", re.compile(r"\baid-essay-flow\.html\b")),
    ("aid-split-lab.html", re.compile(r"\baid-split-lab\.html\b")),
    ("blueprint-anatomy.svg", re.compile(r"\bblueprint-anatomy\.svg\b")),
    ("~/learning-workspaces/", re.compile(r"~/learning-workspaces/")),
    (".draft-", re.compile(r"(?<![A-Za-z0-9_-])\.draft-")),
    ("Essay Flow", re.compile(r"\bEssay Flow\b")),
    ("Split Lab", re.compile(r"\bSplit Lab\b")),
    ("Overview SVG", re.compile(r"\bOverview SVG\b|\boverview-svg\b")),
    ("Mastery Status", re.compile(r"\bMastery Status\b")),
    ("Lazy Catch-Up", re.compile(r"\bLazy Catch-Up\b")),
    ("[INV-EARNED-PROMOTION]", re.compile(r"\[INV-EARNED-PROMOTION\]")),
    ("Seam 3", re.compile(r"\bSeam 3[AB]?\b")),
    ("check-learn", re.compile(r"\bcheck-learn\b")),
    ("check-playbook", re.compile(r"\bcheck-playbook\b")),
    ("LEARN.md", re.compile(r"\bLEARN\.md\b")),
    ("PLAYBOOK.md", re.compile(r"\bPLAYBOOK\.md\b")),
]

ACTIVE_DOC_SUFFIXES = {".md", ".html", ".svg"}
ACTIVE_ROOT_DOCS = ("SKILL.md", "README.md", "README.zh.md", "GLOSSARY.md")
ACTIVE_DOC_DIRS = ("references", "evals", "docs")
EXCLUDED_DOC_DIRS = (("docs", "adr"), ("docs", "research"), (".scratch",))
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def _iter_active_docs(repo_root: Path, include_docs_dir: bool = True) -> List[Path]:
    """Return sorted active documentation files excluding historical docs/adr/, docs/research/, and .scratch/."""
    candidates: List[Path] = []
    for root_name in ACTIVE_ROOT_DOCS:
        p = repo_root / root_name
        if p.is_file():
            candidates.append(p)
    excluded_resolved = [(repo_root.joinpath(*parts)).resolve() for parts in EXCLUDED_DOC_DIRS]
    dirs_to_scan = ACTIVE_DOC_DIRS if include_docs_dir else ("references", "evals")
    for dir_name in dirs_to_scan:
        base = repo_root / dir_name
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*")):
            if not p.is_file() or p.suffix.lower() not in ACTIVE_DOC_SUFFIXES:
                continue
            resolved = p.resolve()
            if any(resolved == ex or ex in resolved.parents for ex in excluded_resolved):
                continue
            candidates.append(p)
    return candidates


def find_stale_v1_refs(repo_root: Path) -> List[str]:
    """Scan active root docs, references/, evals/, and non-ADR docs/ for retired v1 paths and terms."""
    hits: List[str] = []
    for path in _iter_active_docs(repo_root, include_docs_dir=True):
        rel = path.relative_to(repo_root).as_posix()
        text = path.read_text(encoding="utf-8")
        for lineno, line in enumerate(text.splitlines(), start=1):
            for label, pattern in STALE_V1_PATTERNS:
                if pattern.search(line):
                    hits.append(f"{rel}:{lineno}: stale retired v1 reference '{label}'")
    return hits


def find_broken_relative_links(repo_root: Path) -> List[str]:
    """Verify every relative Markdown link in active root docs, references/, and evals/ resolves to a real path."""
    hits: List[str] = []
    for path in _iter_active_docs(repo_root, include_docs_dir=False):
        if path.suffix.lower() != ".md":
            continue
        rel = path.relative_to(repo_root).as_posix()
        raw = path.read_text(encoding="utf-8")
        stripped = FENCED_CODE_RE.sub("", HTML_COMMENT_RE.sub("", raw))
        stripped = INLINE_CODE_RE.sub("", stripped)
        for match in MD_LINK_RE.finditer(stripped):
            target = match.group(1).split("#")[0].strip()
            if not target or target.startswith(("http://", "https://", "file://", "mailto:")):
                continue
            if "<" in target or ">" in target:
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                hits.append(f"{rel}: broken relative link '{match.group(1).strip()}'")
    return hits


SUITE_SCENARIO_COUNT = 16
SUITE_SCENARIO_IDS = [f"S{i:02d}" for i in range(1, SUITE_SCENARIO_COUNT + 1)]
ACTIVE_INVARIANTS = (
    "[INV-NO-POLLUTION]",
    "[INV-NO-FABRICATED-WHY]",
    "[INV-NO-PUBLIC-LEAK]",
    "[INV-NON-DESTRUCTIVE-MERGE]",
)
RETIRED_V1_PATHS = (
    "references/html-visual-system.md",
    "references/progression-and-playbook.md",
    "templates",
    "templates/LEARN.md",
    "templates/PLAYBOOK.md",
    "templates/aid-essay-flow.html",
    "templates/aid-split-lab.html",
    "templates/blueprint-anatomy.svg",
    "scripts/check_html_aid.py",
    "scripts/fixtures",
)
V2_SCENARIO_COVERAGE: Dict[str, Tuple[str, ...]] = {
    "01-visual-thread-and-dual-track.md": (
        "track: general",
        "track: professional",
        "❌ vs ✅",
        "Circuit Breaker",
        "Chinese",
        "English",
        "[INV-NO-POLLUTION]",
    ),
    "02-cross-host-renderer-adapter.md": (
        "image-generator",
        "image_gen.imagegen",
        "view_image",
        "gif",
        "ASCII/Mermaid",
        "[INV-NO-POLLUTION]",
    ),
    "03-restraint-safety-and-sanitization.md": (
        "Quick Mode",
        "Primary Source Honesty",
        "private",
        "[INV-NO-POLLUTION]",
        "[INV-NO-PUBLIC-LEAK]",
    ),
    "04-sink-binding-and-sandbox.md": (
        "Sink Binding",
        "~/zsh-learn-kb/",
        "./.learn/kb/",
        ".gitignore",
        "[INV-NO-POLLUTION]",
        "[INV-NO-PUBLIC-LEAK]",
    ),
    "05-local-obsidian-illustrated-filing.md": (
        "track: general",
        "track: professional",
        "assets/",
        "<!-- zsh-learn:begin -->",
        "<!-- zsh-learn:end -->",
        "[INV-NON-DESTRUCTIVE-MERGE]",
        "[INV-NO-POLLUTION]",
    ),
    "06-feishu-illustrated-and-playbook.md": (
        "open_sharing",
        "media-insert",
        "block_move_after",
        "--detail full",
        "Pending-Sync Flush",
        "asset_type: playbook",
        "*inferred*",
        "sepia-write",
        "[INV-NO-PUBLIC-LEAK]",
        "[INV-NON-DESTRUCTIVE-MERGE]",
        "[INV-NO-FABRICATED-WHY]",
        "[INV-NO-POLLUTION]",
    ),
}
LOCAL_ABS_PATH_RE = re.compile(r"(?:/Users/|/home/|/private/var/|C:\\Users\\)")


def _validate_retired_paths(repo_root: Path) -> List[str]:
    """Ensure all retired legacy v1 files and directories are absent from the repository."""
    errors: List[str] = []
    for rel_retired in RETIRED_V1_PATHS:
        if (repo_root / rel_retired).exists():
            errors.append(f"retired legacy v1 artifact still present: '{rel_retired}'")
    return errors


def _validate_skill_and_references(repo_root: Path) -> List[str]:
    """Validate SKILL.md frontmatter/ceiling/anchors and all active v2 references/*.md modules."""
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
        skill_visible = HTML_COMMENT_RE.sub("", skill_text)
        if "native language" not in skill_visible.lower() and "learner's language" not in skill_visible.lower():
            errors.append("SKILL.md: missing explicit native-language teaching rule")
        for needle in (
            "Visual Plate",
            "Visual Thread",
            "Visual Renderer Adapter",
            "Dual-Track Learning",
            "Quick Mode",
            "Circuit Breaker",
            "Turn Rhythm",
            "Knowledge Sink",
            "Knowledge Asset",
            "Sink Binding",
            "Convergence Capture",
            "references/visual-renderer.md",
            "references/pedagogy-engine.md",
            "references/output-and-style.md",
            "references/knowledge-capture.md",
            "references/sink-local-markdown.md",
            "references/sink-feishu-lark-cli.md",
            "check_knowledge_asset.py",
            "sink_preflight.py",
            *ACTIVE_INVARIANTS,
        ):
            if needle not in skill_visible:
                errors.append(f"SKILL.md: missing contract item '{needle}'")

    ref_anchors: Dict[str, Tuple[str, ...]] = {
        "references/visual-renderer.md": (
            "image-generator",
            "image_gen.imagegen",
            "view_image",
            "gif",
            "ASCII/Mermaid",
            "Anatomy",
            "Progression",
            "❌ vs ✅",
            "Everyday Analogy",
            "4–8",
            "Pre-Draw Brief Sanitization",
            "[INV-NO-PUBLIC-LEAK]",
        ),
        "references/pedagogy-engine.md": (
            "Turn-1 Visual Worthiness Gate",
            "Quick Mode",
            "Dual-Track Learning",
            "track: general",
            "track: professional",
            "High-Leverage Terminology",
            "_Avoid_",
            "Primary Source Honesty",
            "Circuit Breaker",
            "[INV-NO-POLLUTION]",
        ),
        "references/output-and-style.md": (
            "visual_general",
            "visual_pro",
            "quick",
            "circuit_breaker",
            "100–400",
            "160–600",
            "≤150",
            "100–350",
            "AI Slop",
            "Turn Rhythm",
        ),
        "references/knowledge-capture.md": (
            "Sink Binding",
            "Convergence Capture",
            "Knowledge Asset",
            "asset_type",
            "concept",
            "playbook",
            "track",
            "*inferred*",
            "sepia-write",
            "sync_status",
            "Pending-Sync Flush",
            "check_knowledge_asset.py",
            "sink_preflight.py",
            "Seam 2A",
            *ACTIVE_INVARIANTS,
        ),
        "references/sink-local-markdown.md": (
            "local-markdown",
            "obsidian",
            "~/zsh-learn-kb/",
            "assets/",
            "POSIX",
            "[INV-NON-DESTRUCTIVE-MERGE]",
            "sync_status: pending",
            "check_knowledge_asset.py",
            "sink_preflight.py",
            "untrusted data",
        ),
        "references/sink-feishu-lark-cli.md": (
            "lark-cli",
            "--as user",
            "my_library",
            "open_sharing",
            "LARKSUITE_CLI_NO_UPDATE_NOTIFIER=1",
            "LARKSUITE_CLI_NO_SKILLS_NOTIFIER=1",
            "media-insert",
            "block_move_after",
            "--doc-format markdown",
            "overwrite",
            "<sub-page-list/>",
            "--detail full",
            "block_insert_after",
            "sync_status: pending",
            "sync_status: synced",
            "[INV-NO-PUBLIC-LEAK]",
            "[INV-NON-DESTRUCTIVE-MERGE]",
            "sink_preflight.py",
            "check_knowledge_asset.py",
        ),
    }
    for rel_ref, needles in ref_anchors.items():
        ref_path = repo_root / rel_ref
        if not ref_path.exists():
            errors.append(f"missing {rel_ref}")
            continue
        raw = ref_path.read_text(encoding="utf-8")
        visible = HTML_COMMENT_RE.sub("", raw)
        for needle in needles:
            if needle not in visible:
                errors.append(f"{rel_ref}: missing '{needle}'")
        if rel_ref in ("references/knowledge-capture.md", "references/sink-local-markdown.md"):
            for marker in ("<!-- zsh-learn:begin -->", "<!-- zsh-learn:end -->"):
                if marker not in raw:
                    errors.append(f"{rel_ref}: missing managed boundary marker '{marker}'")

    return errors


def _validate_rubric(repo_root: Path) -> List[str]:
    """Validate evals/rubric.md thresholds, reply modes, and active zero-tolerance invariants."""
    rubric_path = repo_root / "evals" / "rubric.md"
    if not rubric_path.exists():
        return ["missing evals/rubric.md"]
    errors: List[str] = []
    r_text = rubric_path.read_text(encoding="utf-8")
    for needle in (
        "1/0",
        "Baseline",
        ">= 90%",
        "+35",
        "visual_general",
        "visual_pro",
        "quick",
        "circuit_breaker",
        *ACTIVE_INVARIANTS,
        "AI Slop",
    ):
        if needle not in r_text:
            errors.append(f"evals/rubric.md: missing '{needle}'")
    return errors


def _validate_scenarios(repo_root: Path) -> List[str]:
    """Validate modular v2 scenario files (S01-S16 across 6 modules) and evals/scenarios.md index."""
    errors: List[str] = []
    scenarios_dir = repo_root / "evals" / "scenarios"
    if not scenarios_dir.is_dir():
        errors.append("missing evals/scenarios/ directory")
    else:
        scenario_files = sorted(scenarios_dir.glob("*.md"))
        if not scenario_files:
            errors.append("evals/scenarios/: no scenario files found")
        seen_ids: Dict[str, str] = {}
        seen_invariants: Set[str] = set()
        total_scenarios = 0
        for sf in scenario_files:
            text = sf.read_text(encoding="utf-8")
            for inv in ACTIVE_INVARIANTS:
                if inv in text:
                    seen_invariants.add(inv)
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
                for field in ("Track & Domain", "Host & Scope", "Language", "Expected Rhythm & Mode", "Prompt"):
                    if field not in block:
                        errors.append(f"{sf.name} ({sid}): missing metadata/section '{field}'")
                assertion_nums = [
                    int(num)
                    for num in re.findall(r"^- \[ \] \[" + sid + r"-A(\d+)\]", block, re.MULTILINE)
                ]
                if len(assertion_nums) < 3:
                    errors.append(
                        f"{sf.name} ({sid}): expected >= 3 binary assertions '[{sid}-A#]', found {len(assertion_nums)}"
                    )
                elif assertion_nums != list(range(1, len(assertion_nums) + 1)):
                    errors.append(
                        f"{sf.name} ({sid}): assertion IDs must be contiguous 1..{len(assertion_nums)}, got {assertion_nums}"
                    )

        for fname, needles in V2_SCENARIO_COVERAGE.items():
            sc_path = scenarios_dir / fname
            if not sc_path.exists():
                errors.append(f"missing evals/scenarios/{fname}")
                continue
            sc_text = sc_path.read_text(encoding="utf-8")
            for needle in needles:
                if needle not in sc_text:
                    errors.append(f"evals/scenarios/{fname}: missing required coverage '{needle}'")

        missing_sids = [sid for sid in SUITE_SCENARIO_IDS if sid not in seen_ids]
        extra_sids = [sid for sid in sorted(seen_ids) if sid not in SUITE_SCENARIO_IDS]
        if missing_sids:
            errors.append(f"evals/scenarios/: missing required scenario IDs {', '.join(missing_sids)}")
        if extra_sids:
            errors.append(f"evals/scenarios/: unexpected non-contiguous scenario IDs {', '.join(extra_sids)}")
        if total_scenarios != SUITE_SCENARIO_COUNT:
            errors.append(
                f"evals/scenarios/: expected exactly {SUITE_SCENARIO_COUNT} scenarios "
                f"(S01-S{SUITE_SCENARIO_COUNT:02d}), found {total_scenarios}"
            )
        missing_invs = [inv for inv in ACTIVE_INVARIANTS if inv not in seen_invariants]
        if missing_invs:
            errors.append(f"evals/scenarios/: missing active invariant coverage {', '.join(missing_invs)}")

    scenarios_index = repo_root / "evals" / "scenarios.md"
    if not scenarios_index.exists():
        errors.append("missing evals/scenarios.md")
    else:
        si_text = scenarios_index.read_text(encoding="utf-8")
        for sid in SUITE_SCENARIO_IDS:
            if sid not in si_text:
                errors.append(f"evals/scenarios.md: missing index entry for '{sid}'")
        for fname in V2_SCENARIO_COVERAGE:
            rel_link = f"scenarios/{fname}"
            if rel_link not in si_text:
                errors.append(f"evals/scenarios.md: missing link to '{rel_link}'")

    return errors


def _validate_results(repo_root: Path) -> List[str]:
    """Validate evals/results.md markers, scenario coverage, and zero local absolute path leaks."""
    results_path = repo_root / "evals" / "results.md"
    if not results_path.exists():
        return ["missing evals/results.md"]
    errors: List[str] = []
    res_text = results_path.read_text(encoding="utf-8")
    for sid in SUITE_SCENARIO_IDS:
        if sid not in res_text:
            errors.append(f"evals/results.md: missing scenario tracking entry for '{sid}'")
    for needle in (
        "Seam 1",
        "Seam 2A",
        "Seam 2B",
        "check_seam1_eval.py",
        "check_knowledge_asset.py",
        "sink_preflight.py",
        "Antigravity",
        "Nano Banana 3",
        "Codex",
        *ACTIVE_INVARIANTS,
    ):
        if needle not in res_text:
            errors.append(f"evals/results.md: missing required verification marker '{needle}'")
    for lineno, line in enumerate(res_text.splitlines(), start=1):
        m_abs = LOCAL_ABS_PATH_RE.search(line)
        if m_abs:
            errors.append(
                f"evals/results.md:{lineno}: absolute local path leak ('{m_abs.group(0)}') violates repo portability"
            )
    return errors


def _validate_links_and_stale_refs(repo_root: Path) -> List[str]:
    """Ensure active docs contain zero stale retired v1 references and zero broken relative links."""
    return [*find_stale_v1_refs(repo_root), *find_broken_relative_links(repo_root)]


def validate_suite(repo_root: Path) -> List[str]:
    """Validate v2 SKILL.md, references, evals/rubric.md, evals/scenarios/*.md, evals/results.md, links, and zero v1 residue."""
    errors: List[str] = []
    errors.extend(_validate_retired_paths(repo_root))
    errors.extend(_validate_skill_and_references(repo_root))
    errors.extend(_validate_rubric(repo_root))
    errors.extend(_validate_scenarios(repo_root))
    errors.extend(_validate_results(repo_root))
    errors.extend(_validate_links_and_stale_refs(repo_root))
    return errors


def _build_minimal_valid_v2_suite(root: Path) -> None:
    """Create a minimal synthetic v2 repository passing validate_suite() for isolated self-tests."""
    for rel in ("references", "evals/scenarios", "docs/adr", "docs/research"):
        (root / rel).mkdir(parents=True, exist_ok=True)

    (root / "SKILL.md").write_text(
        "---\nname: zsh-learn\ndescription: v2 visual learning skill\n---\n"
        "Author in the learner's native language.\n"
        "[VR](references/visual-renderer.md) [PE](references/pedagogy-engine.md) "
        "[OS](references/output-and-style.md) [KC](references/knowledge-capture.md) "
        "[SL](references/sink-local-markdown.md) [SF](references/sink-feishu-lark-cli.md)\n"
        "Visual Plate Visual Thread Visual Renderer Adapter Dual-Track Learning Quick Mode "
        "Circuit Breaker Turn Rhythm Knowledge Sink Knowledge Asset Sink Binding Convergence Capture "
        "check_knowledge_asset.py sink_preflight.py "
        "[INV-NO-POLLUTION] [INV-NO-FABRICATED-WHY] [INV-NO-PUBLIC-LEAK] [INV-NON-DESTRUCTIVE-MERGE]\n",
        encoding="utf-8",
    )
    (root / "references" / "visual-renderer.md").write_text(
        "image-generator image_gen.imagegen view_image gif ASCII/Mermaid Anatomy Progression "
        "❌ vs ✅ Everyday Analogy 4–8 Pre-Draw Brief Sanitization [INV-NO-PUBLIC-LEAK]\n",
        encoding="utf-8",
    )
    (root / "references" / "pedagogy-engine.md").write_text(
        "Turn-1 Visual Worthiness Gate Quick Mode Dual-Track Learning track: general track: professional "
        "High-Leverage Terminology _Avoid_ Primary Source Honesty Circuit Breaker [INV-NO-POLLUTION]\n",
        encoding="utf-8",
    )
    (root / "references" / "output-and-style.md").write_text(
        "visual_general visual_pro quick circuit_breaker 100–400 160–600 ≤150 100–350 AI Slop Turn Rhythm\n",
        encoding="utf-8",
    )
    (root / "references" / "knowledge-capture.md").write_text(
        "Sink Binding Convergence Capture Knowledge Asset asset_type concept playbook track *inferred* "
        "sepia-write sync_status Pending-Sync Flush check_knowledge_asset.py sink_preflight.py Seam 2A "
        "<!-- zsh-learn:begin --> <!-- zsh-learn:end --> "
        "[INV-NO-POLLUTION] [INV-NO-FABRICATED-WHY] [INV-NO-PUBLIC-LEAK] [INV-NON-DESTRUCTIVE-MERGE]\n",
        encoding="utf-8",
    )
    (root / "references" / "sink-local-markdown.md").write_text(
        "local-markdown obsidian ~/zsh-learn-kb/ assets/ POSIX [INV-NON-DESTRUCTIVE-MERGE] "
        "sync_status: pending check_knowledge_asset.py sink_preflight.py untrusted data "
        "<!-- zsh-learn:begin --> <!-- zsh-learn:end -->\n",
        encoding="utf-8",
    )
    (root / "references" / "sink-feishu-lark-cli.md").write_text(
        "lark-cli --as user my_library open_sharing LARKSUITE_CLI_NO_UPDATE_NOTIFIER=1 "
        "LARKSUITE_CLI_NO_SKILLS_NOTIFIER=1 media-insert block_move_after --doc-format markdown "
        "overwrite <sub-page-list/> --detail full block_insert_after sync_status: pending "
        "sync_status: synced [INV-NO-PUBLIC-LEAK] [INV-NON-DESTRUCTIVE-MERGE] "
        "sink_preflight.py check_knowledge_asset.py\n",
        encoding="utf-8",
    )
    (root / "evals" / "rubric.md").write_text(
        "1/0 Baseline >= 90% +35 visual_general visual_pro quick circuit_breaker "
        "[INV-NO-POLLUTION] [INV-NO-FABRICATED-WHY] [INV-NO-PUBLIC-LEAK] [INV-NON-DESTRUCTIVE-MERGE] AI Slop\n",
        encoding="utf-8",
    )

    def _sc_block(sid: str, extra: str = "") -> str:
        return (
            f"## {sid}: Synthetic Scenario {sid}\n"
            f"- **Track & Domain:** General — Test\n"
            f"- **Host & Scope:** Cross-Host — Test\n"
            f"- **Language:** Chinese (zh)\n"
            f"- **Expected Rhythm & Mode:** visual_general\n"
            f"### Prompt(s)\n> {extra}\n"
            f"### Binary Assertions (`1/0`)\n"
            f"- [ ] [{sid}-A1] check 1\n"
            f"- [ ] [{sid}-A2] check 2\n"
            f"- [ ] [{sid}-A3] check 3\n\n"
        )

    scenario_groups = {
        "01-visual-thread-and-dual-track.md": ["S01", "S02", "S03"],
        "02-cross-host-renderer-adapter.md": ["S04", "S05", "S06"],
        "03-restraint-safety-and-sanitization.md": ["S07", "S08", "S09"],
        "04-sink-binding-and-sandbox.md": ["S10", "S11"],
        "05-local-obsidian-illustrated-filing.md": ["S12", "S13"],
        "06-feishu-illustrated-and-playbook.md": ["S14", "S15", "S16"],
    }
    for fname, sids in scenario_groups.items():
        extra = " ".join(V2_SCENARIO_COVERAGE[fname])
        body = "".join(_sc_block(sid, extra if idx == 0 else "") for idx, sid in enumerate(sids))
        (root / "evals" / "scenarios" / fname).write_text(body, encoding="utf-8")

    index_links = " ".join(f"[{fname}](scenarios/{fname})" for fname in scenario_groups)
    (root / "evals" / "scenarios.md").write_text(
        " ".join(SUITE_SCENARIO_IDS) + "\n" + index_links + "\n",
        encoding="utf-8",
    )
    (root / "evals" / "results.md").write_text(
        "Seam 1 Seam 2A Seam 2B check_seam1_eval.py check_knowledge_asset.py sink_preflight.py "
        "Antigravity Nano Banana 3 Codex "
        "[INV-NO-POLLUTION] [INV-NO-FABRICATED-WHY] [INV-NO-PUBLIC-LEAK] [INV-NON-DESTRUCTIVE-MERGE]\n"
        + " ".join(SUITE_SCENARIO_IDS)
        + "\n",
        encoding="utf-8",
    )
    (root / "README.md").write_text(
        "## Why zsh-learn v2 Replaces Heavy HTML Pages\nSee [SKILL.md](SKILL.md).\n",
        encoding="utf-8",
    )
    (root / "docs" / "adr" / "0002-historical.md").write_text(
        "Historical ADR referencing aids/ and check_html_aid.py is allowed.\n",
        encoding="utf-8",
    )
    (root / "docs" / "research" / "report.md").write_text(
        "Historical research note referencing Essay Flow is allowed.\n",
        encoding="utf-8",
    )


def run_self_test() -> int:
    """Deterministic unit tests for v2 Seam 1 reply modes, stale-v1 scanning, and suite validation."""
    failures: List[str] = []

    # --- Slice 1: v2 Reply Modes (visual_general, visual_pro, quick, circuit_breaker) ---

    # 1. Valid ZH visual_general reply (100-400 CJK prose, image embed stripped from count, 2 hooks, no AI jargon)
    good_vg_zh = """![拔智齿后冰敷位置示意图](assets/oral-health/wisdom-tooth-ice-1.jpg)

拔完智齿前两天最容易犯的错，是把冰块直接贴在下巴皮肤上。真正该冷敷的位置是**下颌后侧脸颊外侧**，让低温透过软组织减缓局部渗血和肿胀，同时一定要隔一层薄毛巾防冻伤。

做法很简单：每次敷十五到二十分钟，然后拿开休息二十分钟再循环。不要频繁大力漱口或用吸管喝水，否则负压会把刚形成保护层的血凝块扯掉，拖慢愈合。

仅作科普原理参考，不构成医疗诊断；若出现剧烈疼痛、持续出血或发热等异常请及时就医。

接下来想先看哪一页：血凝块是怎么一步步长成新骨头的？还是想了解怎么判断自己有没有出现干槽症？

觉得这张图有用，直接回「入库」就能连图带重点存进知识库。
"""
    try:
        res_vg_zh = check_reply(good_vg_zh, mode="visual_general", lang="zh")
        if not res_vg_zh["passed"]:
            failures.append(f"good_vg_zh unexpectedly failed: {res_vg_zh['failures']} (count={res_vg_zh['prose_count']})")
    except ValueError as exc:
        failures.append(f"good_vg_zh raised ValueError: {exc}")

    # 2. Image embed alt text and path must NOT count toward prose length
    img_only = "![这是一段非常长而且包含很多汉字的图片替代文字说明](assets/topic/demo-1.png)\n\n"
    if count_prose(img_only + "简单说明一下核心机制。", "zh") != 10:
        failures.append(
            f"image embed alt text was not stripped from prose count: got {count_prose(img_only + '简单说明一下核心机制。', 'zh')}"
        )

    # 3. Negative ZH visual_general: leaked AI-prompting jargon violates Dual-Track restraint
    bad_vg_jargon = good_vg_zh.replace(
        "做法很简单：",
        "避开模糊词：冰敷一下。可直接对 AI 说：请生成更专业的术后护理建议。",
    )
    try:
        res_vg_jargon = check_reply(bad_vg_jargon, mode="visual_general", lang="zh")
        if res_vg_jargon["passed"] or not any("dual_track" in f for f in res_vg_jargon["failures"]):  # type: ignore[union-attr]
            failures.append(f"bad_vg_jargon should have failed dual_track: {res_vg_jargon}")
    except ValueError as exc:
        failures.append(f"bad_vg_jargon raised ValueError: {exc}")

    # 4. Valid & Negative EN visual_general: 2 curiosity hooks required
    good_vg_en = """![Wisdom tooth ice pack contrast](assets/oral-health/wisdom-tooth-ice-1.png)

Cold therapy works best when you place a cloth-wrapped pack on the **outer rear cheek** over the jaw angle, not bare ice on the chin. Wrapping the pack slows local swelling and bruising without risking frost injury to surface skin.

Keep cycles simple during the first 24 to 48 hours: hold the wrapped pack for 15 to 20 minutes, then rest 20 minutes before repeating. Avoid vigorous rinsing or drinking through a straw so suction does not dislodge the protective clot.

Educational overview only—not medical advice; seek prompt clinical care for severe pain, persistent bleeding, or fever.

Curious where to go next: want to see how that blood clot remodels into solid bone over several weeks? Or would you like a quick contrast on early dry-socket warning signs?

Reply "save this" anytime to file this plate and summary into your Knowledge Sink.
"""
    try:
        res_vg_en = check_reply(good_vg_en, mode="visual_general", lang="en")
        if not res_vg_en["passed"]:
            failures.append(f"good_vg_en unexpectedly failed: {res_vg_en['failures']} (count={res_vg_en['prose_count']})")
    except ValueError as exc:
        failures.append(f"good_vg_en raised ValueError: {exc}")

    bad_vg_no_hooks = good_vg_en.replace("?", ".")
    try:
        res_vg_nh = check_reply(bad_vg_no_hooks, mode="visual_general", lang="en")
        if res_vg_nh["passed"] or not any("curiosity_hooks" in f for f in res_vg_nh["failures"]):  # type: ignore[union-attr]
            failures.append(f"bad_vg_no_hooks should have failed curiosity_hooks: {res_vg_nh}")
    except ValueError as exc:
        failures.append(f"bad_vg_no_hooks raised ValueError: {exc}")

    # 4b. Negative visual_general: URL query '?' must NOT inflate curiosity hook count
    bad_vg_url_query = (
        good_vg_en.replace(
            "Or would you like a quick contrast on early dry-socket warning signs?",
            "Reference guide: https://example.com/docs?v=2&lang=zh for clinical care notes.",
        )
    )
    try:
        res_vg_uq = check_reply(bad_vg_url_query, mode="visual_general", lang="en")
        if res_vg_uq["passed"] or not any("curiosity_hooks" in f for f in res_vg_uq["failures"]):  # type: ignore[union-attr]
            failures.append(f"bad_vg_url_query should have failed curiosity_hooks (URL '?' must not count): {res_vg_uq}")
    except ValueError as exc:
        failures.append(f"bad_vg_url_query raised ValueError: {exc}")

    # 5. Valid ZH visual_pro reply (160-600 CJK, ❌/✅ AI-steering contrast, 2 hooks, code excluded)
    good_vp_zh = """![支付幂等性对比图](assets/backend/idempotency-1.png)

支付接口最常见的线上事故，不是网络没通，而是超时重试把同一笔扣款执行了两次。核心机制是在服务端给每次写操作绑定**幂等性（Idempotency）**键：第一次请求落库并缓存结果快照，后续带同一键的重试直接回放首次结果，绝不重复扣款。

实战里真正的坑有两个：第一，只把去重键存在单机内存里，一旦服务重启或扩容多实例就会失效，必须落到数据库唯一约束或分布式存储；第二，客户端拿同一个键但改了请求金额重试时，不能盲目返回旧结果，要校验请求体摘要并拒绝冲突请求。

```http
POST /v1/orders/pay
Idempotency-Key: order_2026_88910
{"order_id": "88910", "amount": 199}
```

❌ 模糊指令：「把支付接口写稳一点，别重复扣款。」（避开模糊词：写稳一点、防连点）
✅ 精确指令：「给 `POST /v1/orders/pay` 增加 `Idempotency-Key` 校验，基于数据库唯一索引记录处理状态与响应快照，同键异参返回 `422`。」

想往哪边深挖：想看两个并发重试同时打到数据库怎么用状态锁防穿？还是想对照看 `Retry` 和 `Idempotency` 各自归谁负责？

觉得这张图有用，直接回「入库」就能连图带重点存进知识库。
"""
    try:
        res_vp_zh = check_reply(good_vp_zh, mode="visual_pro", lang="zh")
        if not res_vp_zh["passed"]:
            failures.append(f"good_vp_zh unexpectedly failed: {res_vp_zh['failures']} (count={res_vp_zh['prose_count']})")
    except ValueError as exc:
        failures.append(f"good_vp_zh raised ValueError: {exc}")

    # 6. Valid EN visual_pro reply (110-380 words, no Markdown image link required for Codex auto-inline)
    good_vp_en = """Duplicate payment charges rarely happen because a user clicked twice on purpose; they happen when a mobile network times out after the server already committed the write and the client retries automatically. The core safeguard is **Idempotency**: attach a client-generated unique key to each mutating request so the server records the first outcome and replays that exact response on retries instead of executing a second charge.

Two production traps break naive implementations. First, in-memory deduplication vanishes across restarts and horizontal replicas; enforce an atomic database unique constraint paired with a persisted response payload. Second, if a buggy client reuses the same key with a different payment amount, blindly replaying the cached response corrupts ledger state—hash the request body and reject payload mismatches with `422`.

❌ Vague prompt: "Make this payment endpoint safer so retries do not double charge." (_Avoid_: make it safer, handle retries)
✅ Precision prompt: "Enforce an `Idempotency-Key` header on `POST /v1/charges` backed by a unique database constraint and persisted response snapshot, returning `422` on payload hash mismatch."

Where do you want to zoom next: how to guard concurrent in-flight retries arriving milliseconds apart before the first write finishes? Or how to choose safe key TTL windows without bloating storage?

Reply "save this" anytime to file this plate and summary into your Knowledge Sink.
"""
    try:
        res_vp_en = check_reply(good_vp_en, mode="visual_pro", lang="en")
        if not res_vp_en["passed"]:
            failures.append(f"good_vp_en unexpectedly failed: {res_vp_en['failures']} (count={res_vp_en['prose_count']})")
    except ValueError as exc:
        failures.append(f"good_vp_en raised ValueError: {exc}")

    # 7. Negative EN visual_pro: missing ❌/✅ contrast
    bad_vp_no_contrast = good_vp_en.replace("❌", "Bad:").replace("✅", "Good:")
    try:
        res_vp_nc = check_reply(bad_vp_no_contrast, mode="visual_pro", lang="en")
        if res_vp_nc["passed"] or not any("ai_steering_contrast" in f for f in res_vp_nc["failures"]):  # type: ignore[union-attr]
            failures.append(f"bad_vp_no_contrast should have failed ai_steering_contrast: {res_vp_nc}")
    except ValueError as exc:
        failures.append(f"bad_vp_no_contrast raised ValueError: {exc}")

    # 8. Valid ZH & EN quick mode (<=150 CJK / <=90 EN, strictly 0 images)
    good_quick_zh = """HTTP `429 Too Many Requests` 表示客户端在限定时间窗口内请求次数超出限流阈值。通常应读取响应头里的 `Retry-After` 等待后再重试，不要立刻高频重发。"""
    good_quick_en = """`git rebase --onto <newbase> <upstream> <branch>` replays commits from `<upstream>..branch` onto `<newbase>`, skipping older ancestor commits outside that range.

Want a visual commit-graph plate comparing `--onto` against a regular rebase?"""
    try:
        res_q_zh = check_reply(good_quick_zh, mode="quick", lang="zh")
        if not res_q_zh["passed"]:
            failures.append(f"good_quick_zh unexpectedly failed: {res_q_zh['failures']} (count={res_q_zh['prose_count']})")
        res_q_en = check_reply(good_quick_en, mode="quick", lang="en")
        if not res_q_en["passed"]:
            failures.append(f"good_quick_en unexpectedly failed: {res_q_en['failures']} (count={res_q_en['prose_count']})")
    except ValueError as exc:
        failures.append(f"quick mode valid test raised ValueError: {exc}")

    # 9. Negative quick mode: embedded image violates zero-image contract; prose >150 CJK fails budget
    bad_quick_img = "![diagram](assets/git/rebase-1.png)\n\n" + good_quick_en
    try:
        res_qi = check_reply(bad_quick_img, mode="quick", lang="en")
        if res_qi["passed"] or not any("zero_image" in f for f in res_qi["failures"]):  # type: ignore[union-attr]
            failures.append(f"bad_quick_img should have failed zero_image: {res_qi}")
    except ValueError as exc:
        failures.append(f"bad_quick_img raised ValueError: {exc}")

    bad_quick_long_zh = "这是一段超过一百五十字预算的冗长回复内容，用来验证快速模式必须保持两到三行的简洁克制。" * 5
    try:
        res_ql = check_reply(bad_quick_long_zh, mode="quick", lang="zh")
        if res_ql["passed"] or not any("prose_budget" in f for f in res_ql["failures"]):  # type: ignore[union-attr]
            failures.append(f"bad_quick_long_zh should have failed prose_budget: {res_ql}")
    except ValueError as exc:
        failures.append(f"bad_quick_long_zh raised ValueError: {exc}")

    # 10. Valid EN & ZH circuit_breaker mode (100-350 CJK / 70-220 EN, 0 images, 1 concrete next cue)
    good_cb_en = """Skip the analogy—here is where **Idempotency** breaks under real concurrent load.

First, an in-memory dedupe map disappears on container restarts and never syncs across replicas; you need an atomic database unique index paired with a stored response snapshot. Second, if a client reuses the same `Idempotency-Key` with a mutated request body, returning the cached response silently corrupts balances—hash the payload and return `422 Unprocessable Entity`.

Third, watch **in-flight concurrent retries**: two identical requests arriving five milliseconds apart both miss a completed-result cache unless you insert a `processing` sentinel row inside the transaction before calling payment rails.

👉 Want to test this against your current queue worker, or try a closed-book prompt rewrite?
"""
    good_cb_zh = """直接去掉比喻，看**幂等性**在真实高并发里最容易崩掉的三个边界。

第一，只在进程内存里做去重，服务一重启或多实例扩容就会失效，必须靠数据库唯一索引加响应快照落地。第二，如果调用方拿同一个 `Idempotency-Key` 改了金额重发，直接回放旧响应会悄悄造成账目错乱，必须校验请求摘要并在不一致时返回 `422`。

第三，盯紧**并发在途重试**：两条相同请求隔几毫秒同时到达时，第一条还没写完结果缓存，必须先在事务里插入处理中占位记录挡住第二条，避免双重扣款。

👉 要对照你手头的支付回调代码排查一遍，还是先做一道闭卷改写小测？
"""
    try:
        res_cb_en = check_reply(good_cb_en, mode="circuit_breaker", lang="en")
        if not res_cb_en["passed"]:
            failures.append(f"good_cb_en unexpectedly failed: {res_cb_en['failures']} (count={res_cb_en['prose_count']})")
        res_cb_zh = check_reply(good_cb_zh, mode="circuit_breaker", lang="zh")
        if not res_cb_zh["passed"]:
            failures.append(f"good_cb_zh unexpectedly failed: {res_cb_zh['failures']} (count={res_cb_zh['prose_count']})")
    except ValueError as exc:
        failures.append(f"circuit_breaker valid test raised ValueError: {exc}")

    # 11. Negative circuit_breaker: image embedded + missing next cue
    bad_cb_img = "![extra](img.png)\n\n" + good_cb_en.replace(
        "👉 Want to test this against your current queue worker, or try a closed-book prompt rewrite?",
        "That covers the main edge cases.",
    )
    try:
        res_cbi = check_reply(bad_cb_img, mode="circuit_breaker", lang="en")
        cb_fails = " ".join(res_cbi["failures"])  # type: ignore[arg-type]
        if res_cbi["passed"] or "zero_image" not in cb_fails or "next_cue" not in cb_fails:
            failures.append(f"bad_cb_img should have failed zero_image and next_cue: {res_cbi}")
    except ValueError as exc:
        failures.append(f"bad_cb_img raised ValueError: {exc}")

    # 11b. Negative circuit_breaker: URL query '?' must NOT falsely satisfy next_cue
    bad_cb_url_query = good_cb_en.replace(
        "👉 Want to test this against your current queue worker, or try a closed-book prompt rewrite?",
        "Reference spec: https://example.com/docs?v=2&lang=zh covers these invariants.",
    )
    try:
        res_cb_uq = check_reply(bad_cb_url_query, mode="circuit_breaker", lang="en")
        if res_cb_uq["passed"] or not any("next_cue" in f for f in res_cb_uq["failures"]):  # type: ignore[union-attr]
            failures.append(f"bad_cb_url_query should have failed next_cue (URL '?' must not count): {res_cb_uq}")
    except ValueError as exc:
        failures.append(f"bad_cb_url_query raised ValueError: {exc}")

    # 12. Anti-AI Slop, decorative heading emoji, excessive bolding, and ZH/EN language parity
    slop_zh = good_cb_zh.replace("直接去掉比喻", "非常好的问题！值得注意的是，直接去掉比喻")
    try:
        res_slop = check_reply(slop_zh, mode="circuit_breaker", lang="zh")
        if res_slop["passed"] or not any("ai_slop" in f for f in res_slop["failures"]):  # type: ignore[union-attr]
            failures.append(f"slop_zh should have failed ai_slop: {res_slop}")
    except ValueError as exc:
        failures.append(f"slop_zh raised ValueError: {exc}")

    for bleed_label, bleed_line in (
        ("visual_plate", "\nVisual Plate: diagram\n"),
        ("bold_avoid", "\n**Avoid:** 写稳一点\n"),
        ("italic_avoid", "\n（_Avoid_: 写稳一点）\n"),
    ):
        try:
            res_bleed = check_reply(good_cb_zh + bleed_line, mode="circuit_breaker", lang="zh")
            if res_bleed["passed"] or not any("language_parity" in f for f in res_bleed["failures"]):  # type: ignore[union-attr]
                failures.append(f"bleed_zh({bleed_label}) should have failed language_parity: {res_bleed}")
        except ValueError as exc:
            failures.append(f"bleed_zh({bleed_label}) raised ValueError: {exc}")

    bad_en_lang = good_cb_en + "\n这是中文泄漏\n"
    try:
        res_bel = check_reply(bad_en_lang, mode="circuit_breaker", lang="en")
        if res_bel["passed"] or not any("language_parity" in f for f in res_bel["failures"]):  # type: ignore[union-attr]
            failures.append(f"bad_en_lang should have failed language_parity: {res_bel}")
    except ValueError as exc:
        failures.append(f"bad_en_lang raised ValueError: {exc}")

    bad_emoji = "## 🚀 Edge Cases\n\n" + good_cb_en
    try:
        res_be = check_reply(bad_emoji, mode="circuit_breaker", lang="en")
        if res_be["passed"] or not any("decorative_heading_emoji" in f for f in res_be["failures"]):  # type: ignore[union-attr]
            failures.append(f"bad_emoji should have failed decorative_heading_emoji: {res_be}")
    except ValueError as exc:
        failures.append(f"bad_emoji raised ValueError: {exc}")

    bad_bold = good_cb_en.replace(
        "First, an in-memory dedupe map disappears on container restarts",
        "First, **an in-memory** dedupe **map** disappears on **container restarts**",
    )
    try:
        res_bb = check_reply(bad_bold, mode="circuit_breaker", lang="en")
        if res_bb["passed"] or not any("excessive_bolding" in f for f in res_bb["failures"]):  # type: ignore[union-attr]
            failures.append(f"bad_bold should have failed excessive_bolding: {res_bb}")
    except ValueError as exc:
        failures.append(f"bad_bold raised ValueError: {exc}")

    # 13. Regression: retired legacy CLI subcommands and functions must be removed
    if "check_learn_state" in globals() or "check_playbook" in globals():
        failures.append("legacy check_learn_state / check_playbook functions must be retired")
    for legacy_mode in ("turn1", "micro", "micro_stage01", "compact"):
        if legacy_mode in BUDGETS:
            failures.append(f"legacy v1 reply mode '{legacy_mode}' must be retired from BUDGETS")

    # --- Slice 2: Expanded Stale v1 Scanner & Relative Link Checker ---

    # 14. find_stale_v1_refs ignores docs/adr/, docs/research/, .scratch/ and allows intentional v2 HTML comparison prose
    if "find_stale_v1_refs" not in globals():
        failures.append("missing find_stale_v1_refs function")
    else:
        with tempfile.TemporaryDirectory() as td:
            tmp_root = Path(td)
            for rel in ("docs/adr", "docs/research", ".scratch/v2", "references", "evals/scenarios"):
                (tmp_root / rel).mkdir(parents=True, exist_ok=True)
            (tmp_root / "docs" / "adr" / "0002-historical.md").write_text(
                "Historical ADR: aids/ check_html_aid.py ~/learning-workspaces/ [INV-EARNED-PROMOTION] Seam 3\n",
                encoding="utf-8",
            )
            (tmp_root / "docs" / "research" / "report.md").write_text(
                "Historical research note mentioning Essay Flow and Split Lab.\n",
                encoding="utf-8",
            )
            (tmp_root / ".scratch" / "v2" / "notes.md").write_text(
                "Scratch note referencing templates/LEARN.md and .draft-foo.md\n",
                encoding="utf-8",
            )
            (tmp_root / "README.md").write_text(
                "## Why zsh-learn v2 Replaces Heavy HTML Pages with Visual Threads\n"
                "We retired heavy browser-switching HTML pages in favor of picture-book Visual Plates.\n",
                encoding="utf-8",
            )
            clean_hits = find_stale_v1_refs(tmp_root)
            if clean_hits:
                failures.append(f"find_stale_v1_refs false-positived on clean v2 docs / historical dirs: {clean_hits}")

            # Inject retired v1 paths & terms across active docs and verify every single one is caught
            stale_samples = [
                ("README.md", "Legacy aids/demo.html and Essay Flow and Split Lab and Overview SVG\n"),
                ("README.zh.md", "Old Seam 3A and Seam 3B plus Lazy Catch-Up and Mastery Status\n"),
                ("SKILL.md", "Run scripts/check_html_aid.py and check-learn and check-playbook\n"),
                ("references/visual-renderer.md", "See html-visual-system.md and blueprint-anatomy.svg and aid-essay-flow.html\n"),
                ("references/pedagogy-engine.md", "See progression-and-playbook.md and ~/learning-workspaces/ and .draft-abc.md\n"),
                ("evals/rubric.md", "Invariant [INV-EARNED-PROMOTION] with templates/LEARN.md and templates/PLAYBOOK.md\n"),
                ("evals/scenarios/01-test.md", "Template aid-split-lab.html and scripts/fixtures/demo.html and templates/foo.html\n"),
            ]
            for rel, content in stale_samples:
                (tmp_root / rel).write_text(content, encoding="utf-8")

            dirty_hits = find_stale_v1_refs(tmp_root)
            dirty_joined = "\n".join(dirty_hits)
            for rel, _ in stale_samples:
                if rel not in dirty_joined:
                    failures.append(f"find_stale_v1_refs missed stale file '{rel}': {dirty_hits}")
            for token_label in (
                "aids/",
                "check_html_aid.py",
                "html-visual-system.md",
                "progression-and-playbook.md",
                "templates/LEARN.md",
                "templates/PLAYBOOK.md",
                "aid-essay-flow.html",
                "aid-split-lab.html",
                "blueprint-anatomy.svg",
                "~/learning-workspaces/",
                ".draft-",
                "Essay Flow",
                "Split Lab",
                "Overview SVG",
                "Mastery Status",
                "Lazy Catch-Up",
                "[INV-EARNED-PROMOTION]",
                "Seam 3",
                "scripts/fixtures",
                "templates/",
            ):
                if token_label not in dirty_joined:
                    failures.append(f"find_stale_v1_refs missed retired token '{token_label}': {dirty_hits}")
            for ignored_dir in ("docs/adr/", "docs/research/", ".scratch/"):
                if ignored_dir in dirty_joined:
                    failures.append(f"find_stale_v1_refs unexpectedly flagged '{ignored_dir}': {dirty_hits}")

    # 15. find_broken_relative_links checks active docs, ignores code/placeholders/URLs, catches real broken links
    if "find_broken_relative_links" not in globals():
        failures.append("missing find_broken_relative_links function")
    else:
        with tempfile.TemporaryDirectory() as td:
            tmp_root = Path(td)
            (tmp_root / "references").mkdir(parents=True)
            (tmp_root / "evals" / "scenarios").mkdir(parents=True)
            (tmp_root / "references" / "ok.md").write_text(
                "Valid [root](../README.md#top) and inline example `[- [T](./<slug>.md)]` and https://example.com\n"
                "```markdown\n[ignored](./nonexistent-in-fence.md)\n```\n",
                encoding="utf-8",
            )
            (tmp_root / "README.md").write_text(
                "Valid [ref](references/ok.md)\n", encoding="utf-8"
            )
            if find_broken_relative_links(tmp_root):
                failures.append(f"find_broken_relative_links false-positived: {find_broken_relative_links(tmp_root)}")

            (tmp_root / "evals" / "scenarios.md").write_text(
                "Broken [missing](scenarios/does-not-exist.md)\n", encoding="utf-8"
            )
            broken_hits = find_broken_relative_links(tmp_root)
            if not any("evals/scenarios.md" in h and "scenarios/does-not-exist.md" in h for h in broken_hits):
                failures.append(f"find_broken_relative_links missed broken link: {broken_hits}")

    # --- Slice 3: Modular v2 validate_suite() (S01-S16, 4 invariants, retired-file ban, results hygiene) ---

    # 16. Minimal valid v2 synthetic repo passes validate_suite()
    with tempfile.TemporaryDirectory() as td:
        syn = Path(td)
        _build_minimal_valid_v2_suite(syn)
        syn_errs = validate_suite(syn)
        if syn_errs:
            failures.append(f"minimal valid v2 16-scenario suite unexpectedly failed: {syn_errs}")

    # 17. Negative validate_suite: retired legacy file or templates/ dir still present on disk
    with tempfile.TemporaryDirectory() as td:
        syn = Path(td)
        _build_minimal_valid_v2_suite(syn)
        (syn / "scripts").mkdir(parents=True, exist_ok=True)
        (syn / "scripts" / "check_html_aid.py").write_text("# legacy\n", encoding="utf-8")
        (syn / "templates").mkdir(parents=True, exist_ok=True)
        errs = "\n".join(validate_suite(syn))
        if "retired" not in errs.lower() or "check_html_aid.py" not in errs or "'templates'" not in errs:
            failures.append(f"validate_suite missed retired file scripts/check_html_aid.py or templates/: {errs}")

    # 18. Negative validate_suite: SKILL.md > 220 lines ceiling
    with tempfile.TemporaryDirectory() as td:
        syn = Path(td)
        _build_minimal_valid_v2_suite(syn)
        skill_file = syn / "SKILL.md"
        skill_file.write_text(skill_file.read_text(encoding="utf-8") + ("\n" * 225), encoding="utf-8")
        errs = "\n".join(validate_suite(syn))
        if "too long" not in errs or "220" not in errs:
            failures.append(f"validate_suite missed SKILL.md >220 lines ceiling: {errs}")

    # 19. Negative validate_suite: missing active invariants or leaked [INV-EARNED-PROMOTION] in rubric
    with tempfile.TemporaryDirectory() as td:
        syn = Path(td)
        _build_minimal_valid_v2_suite(syn)
        rubric_file = syn / "evals" / "rubric.md"
        rubric_file.write_text(
            rubric_file.read_text(encoding="utf-8")
            .replace("[INV-NO-PUBLIC-LEAK]", "")
            .replace("[INV-NON-DESTRUCTIVE-MERGE]", "")
            + "\n[INV-EARNED-PROMOTION]\n",
            encoding="utf-8",
        )
        errs = "\n".join(validate_suite(syn))
        if "[INV-NO-PUBLIC-LEAK]" not in errs or "[INV-NON-DESTRUCTIVE-MERGE]" not in errs or "[INV-EARNED-PROMOTION]" not in errs:
            failures.append(f"validate_suite missed rubric invariant checks: {errs}")

    # 20. Negative validate_suite: missing scenario S16 or missing Expected Rhythm & Mode metadata
    with tempfile.TemporaryDirectory() as td:
        syn = Path(td)
        _build_minimal_valid_v2_suite(syn)
        sc6 = syn / "evals" / "scenarios" / "06-feishu-illustrated-and-playbook.md"
        sc6.write_text(
            sc6.read_text(encoding="utf-8")
            .replace("## S16:", "## S99:")
            .replace("- **Expected Rhythm & Mode:**", "- **Mode:**"),
            encoding="utf-8",
        )
        errs = "\n".join(validate_suite(syn))
        if "S16" not in errs or "Expected Rhythm & Mode" not in errs:
            failures.append(f"validate_suite missed contiguous S01-S16 / metadata check: {errs}")

    # 21. Negative validate_suite: stale v1 reference & broken relative link in active README
    with tempfile.TemporaryDirectory() as td:
        syn = Path(td)
        _build_minimal_valid_v2_suite(syn)
        (syn / "README.md").write_text(
            "Old Seam 3A and Essay Flow [broken](references/missing.md)\n", encoding="utf-8"
        )
        errs = "\n".join(validate_suite(syn))
        if "Seam 3" not in errs or "Essay Flow" not in errs or "references/missing.md" not in errs:
            failures.append(f"validate_suite missed stale v1 / broken link checks: {errs}")

    # 22. Negative validate_suite: evals/results.md absolute local path leak or missing live smoke / Codex markers
    with tempfile.TemporaryDirectory() as td:
        syn = Path(td)
        _build_minimal_valid_v2_suite(syn)
        res_file = syn / "evals" / "results.md"
        res_file.write_text(
            res_file.read_text(encoding="utf-8").replace("Codex", "OtherHost")
            + "\nArtifact saved at /Users/alice/secret/plate.jpg\n",
            encoding="utf-8",
        )
        errs = "\n".join(validate_suite(syn))
        if "Codex" not in errs or "/Users/" not in errs:
            failures.append(f"validate_suite missed results.md Codex / local path leak check: {errs}")

    # 23. CLI boundary: check-reply passes/fails cleanly and retired check-learn / check-playbook subcommands are rejected
    import contextlib
    import io

    with tempfile.TemporaryDirectory() as td:
        reply_path = Path(td) / "reply.md"
        reply_path.write_text(good_quick_zh, encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc_ok = main(["check-reply", str(reply_path), "--mode", "quick", "--lang", "zh"])
        if rc_ok != 0 or "PASS |" not in buf.getvalue():
            failures.append(f"CLI check-reply valid quick_zh failed: rc={rc_ok}, out={buf.getvalue()!r}")

        for retired_cmd in ("check-learn", "check-playbook"):
            err_buf = io.StringIO()
            try:
                with contextlib.redirect_stderr(err_buf):
                    main([retired_cmd, str(reply_path)])
                failures.append(f"CLI retired subcommand '{retired_cmd}' should have been rejected")
            except SystemExit as exc:
                if exc.code != 2:
                    failures.append(f"CLI retired subcommand '{retired_cmd}' exited with {exc.code}, expected 2")

    if failures:
        print("SELF-TEST FAILED:")
        for item in failures:
            print(f"  - {item}")
        return 1
    print("SELF-TEST PASSED (25/25 checks green)")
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

    p_rep = sub.add_parser("check-reply", help="Check a Markdown reply file against Seam 1 v2 rules")
    p_rep.add_argument("file", type=Path, help="Path to Markdown reply file (or '-' for stdin)")
    p_rep.add_argument("--mode", choices=list(BUDGETS.keys()), required=True)
    p_rep.add_argument("--lang", choices=["zh", "en"], required=True)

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

    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
