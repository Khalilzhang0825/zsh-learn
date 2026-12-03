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
        skill_visible = HTML_COMMENT_RE.sub("", skill_text)
        if "native language" not in skill_visible.lower() and "learner's language" not in skill_visible.lower():
            errors.append("SKILL.md: missing explicit native-language teaching rule")
        for needle in (
            "templates/LEARN.md",
            "Entry A",
            "Entry B",
            "Domain Environment",
            "~/learning-workspaces/",
            ".learn/",
            "Primary Source Honesty",
        ):
            if needle not in skill_visible:
                errors.append(f"SKILL.md: missing Ticket 02 contract item '{needle}'")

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
        ped_text = HTML_COMMENT_RE.sub("", pedagogy.read_text(encoding="utf-8"))
        for needle in (
            "Entry C",
            "Entry D",
            "Quick Mode",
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

    # Templates check: LEARN.md pre-allocated single-console schema (Ticket 02)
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

    if failures:
        print("SELF-TEST FAILED:")
        for item in failures:
            print(f"  - {item}")
        return 1
    print("SELF-TEST PASSED (10/10 checks green)")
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
