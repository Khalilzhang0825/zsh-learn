#!/usr/bin/env python3
"""Zero-dependency Seam 1 evaluation validator for zsh-learn (Python 3.9+ stdlib)."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple


# --- Prose-only length budgets (spec.md §4) ---
BUDGETS: Dict[str, Dict[str, Tuple[int, int]]] = {
    "turn1": {"zh": (550, 950), "en": (350, 600)},
    "micro": {"zh": (350, 650), "en": (220, 420)},
    "micro_stage01": {"zh": (350, 900), "en": (220, 570)},
    "compact": {"zh": (180, 380), "en": (120, 240)},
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
        r"(?i)\b(?:spot on!|absolutely brilliant|you['’]re a natural|couldn['’]t have said it better)\b",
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
    r"(?im)^\s*(?:[>#*-]+\s*|\*\*)?(?:Key Takeaways|Next Action|Purpose before Mechanism|"
    r"Core Breakdown|AI-Steering Phrase|Avoid\s*:|Coordinate Bar)\b"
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
        # Check each bullet line individually if it's a list block, else check paragraph as a whole
        if all(re.match(r"^(?:[-*+]\s+|\d+\.\s+|❌|✅|🔑|👉)", ln) for ln in lines):
            for ln in lines:
                count = len(BOLD_SPAN_RE.findall(ln))
                if count > max_bold:
                    violations.append((idx, count))
        else:
            count = len(BOLD_SPAN_RE.findall(para))
            if count > max_bold:
                violations.append((idx, count))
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
        if "native language" not in skill_text.lower() and "learner's language" not in skill_text.lower():
            errors.append("SKILL.md: missing explicit native-language teaching rule")

    # References checks
    output_style = repo_root / "references" / "output-and-style.md"
    pedagogy = repo_root / "references" / "pedagogy-engine.md"
    for req_file in (output_style, pedagogy):
        if not req_file.exists():
            errors.append(f"missing {req_file.relative_to(repo_root)}")

    if output_style.exists():
        os_text = output_style.read_text(encoding="utf-8")
        for needle in ("Turn Rhythm", "Compact Feedback Rhythm", "350–650", "220–420", "+250", "+150", "180–380", "120–240", "AI Slop"):
            if needle not in os_text:
                errors.append(f"references/output-and-style.md: missing '{needle}'")

    if pedagogy.exists():
        ped_text = pedagogy.read_text(encoding="utf-8")
        for needle in ("Entry C", "Entry D", "Quick Mode", "Purpose before Mechanism", "High-Leverage Terminology", "_Avoid_", "Circuit Breaker"):
            if needle not in ped_text:
                errors.append(f"references/pedagogy-engine.md: missing '{needle}'")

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

    return errors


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

    if failures:
        print("SELF-TEST FAILED:")
        for item in failures:
            print(f"  - {item}")
        return 1
    print("SELF-TEST PASSED (8/8 checks green)")
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Seam 1 eval suite & reply contract checker for zsh-learn")
    parser.add_argument("--self-test", action="store_true", help="Run built-in unit checks")
    sub = parser.add_subparsers(dest="cmd")

    p_val = sub.add_parser("validate-suite", help="Validate SKILL.md, references, rubric, and scenarios")
    p_val.add_argument("--root", type=Path, default=Path.cwd(), help="Repository root path")

    p_rep = sub.add_parser("check-reply", help="Check a Markdown reply file against Seam 1 rules")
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
        if str(args.file) == "-":
            content = sys.stdin.read()
        else:
            content = args.file.read_text(encoding="utf-8")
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
