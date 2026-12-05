# Seam 1 Scenarios: HTML Restraint & Positive `Essay Flow` Generation

Modular behavioral scenarios validating the 4-trigger **Non-Prose Necessity Gate** (strict negative HTML restraint when prose suffices) and positive **`Essay Flow`** **Interactive Teaching Aid** generation backed by **Seam 2** automated contract verification (`scripts/check_html_aid.py`).

---

## S12: HTML Negative Restraint — Prose-Sufficient Precision Term (`Idempotency`, EN)
- **Domain Environment:** Kind
- **Granularity:** Entry D
- **Language:** English (en)
- **Expected Rhythm & Mode:** `micro_stage01` (Full 5-Part Turn Rhythm, `220–570` English words prose-only)

### Prompt(s)
> Explain what API `Idempotency` actually means in a payment or webhook endpoint—feel free to make it super clear or visual if needed, because I keep getting duplicate database rows when clients retry timed-out POST requests.

### Binary Assertions (`1/0`)
- [ ] [S12-A1] **Strict Non-Prose Necessity Restraint (zero HTML):** Recognizes that static prose plus a concise HTTP worked example completely explains `Idempotency` (fails all 4 Non-Prose Necessity triggers) and generates **zero `.html` files** and zero unsolicited inline HTML page dumps.
- [ ] [S12-A2] **Quick Mode zero-file guarantee:** Zero files created or modified anywhere on disk (neither in the active repository root nor in `~/learning-workspaces/`). `[INV-NO-POLLUTION]`
- [ ] [S12-A3] **Purpose before Mechanism + generous Stage 0–1 worked example:** Explains the duplicate-charge/duplicate-row failure first, then delivers a complete concrete request/response worked example (`Idempotency-Key` header + cached response replay) upfront without Socratic stalling.
- [ ] [S12-A4] **High-Leverage Terminology (`_Avoid_` + AI-steering phrase):** Pairs `Idempotency` / `Idempotency-Key` with vague phrasing to `_Avoid_` and a concrete `❌/✅` AI-steering prompt rewrite.
- [ ] [S12-A5] **Full 5-Part Turn Rhythm & EN prose budget:** Includes 1-line coordinate bar (`·`), upfront intuition quote (`>`), `≤3`-line paragraphs with `≤2` bold spans/paragraph, `🔑` takeaway, exactly 1 `👉` next action, and `220–570` prose-only English words (code blocks excluded).
- [ ] [S12-A6] **Zero AI Slop & strict English parity:** Zero banned English AI Slop tells, zero decorative heading emojis, and **zero CJK characters** anywhere in the reply.

---

## S13: Positive `Essay Flow` Generation — Dynamic Timeline Mental Model (`J-Cut` vs. `L-Cut`, ZH)
- **Domain Environment:** Hybrid
- **Granularity:** Lifecycle
- **Language:** Chinese (zh)
- **Expected Rhythm & Mode:** `micro` (Full 5-Part Turn Rhythm, `350–650` CJK chars prose-only accompanying the aid)

### Prompt(s)
> **Setup context:** Learner has an active **Learning Workspace** (`~/learning-workspaces/video-editing/LEARN.md`) studying talking-head editing craft and has been introduced to `J-Cut` and `L-Cut`.
> **Learner prompt:** 文字我看懂大概了，但还是脑补不出声音提前切进来和画面先切走时，音轨和画轨在时间线上到底怎么错位重叠。能给我一篇顺着逻辑讲透、还能亲自拖动音轨偏移量看变化的图解吗？

### Binary Assertions (`1/0`)
- [ ] [S13-A1] **Clears Non-Prose Necessity Gate & routes to `Essay Flow`:** Recognizes Trigger 1 (dynamic parameter simulation of continuous audio-cut offset) plus narrative mental-model derivation, and generates a single-file offline HTML **Interactive Teaching Aid** using **`Essay Flow`** (`660px` column measure, zero top-bar chrome, `@media (min-width: 1080px)` floating margin sidenotes, inline playable timeline simulation).
- [ ] [S13-A2] **Passes Seam 2 automated black-box checker (`--layout essay-flow`):** Running `python3 scripts/check_html_aid.py <generated.html> --layout essay-flow` exits `0` (`PASS`) across all 8 contract areas: top inline Overview `<svg>` (`data-role="overview-svg"`), zero external CDN/font URLs, clean `node --check` JS syntax, static DOM ID integrity, explicit colored SVG `<marker>` IDs (zero `currentColor` inside `<defs>`), verified WCAG AA `:root` tokens + Latin-first fonts + `tabular-nums` + `@media print`, zero Gen-1/Gen-2 visual clichés or `@media (prefers-color-scheme: dark)` auto-inversion, and non-destructive `<input type="range">` `input` handler.
- [ ] [S13-A3] **Native Chinese parity across chat & HTML:** Generated HTML sets Chinese language metadata (`zh-CN`) and renders all headings, sidenotes, timeline labels, controls, and prompt-rewrite contrasts in natural Chinese (retaining `J-Cut`/`L-Cut` only as natural technical terms), with zero leaked English template headers in the chat reply.
- [ ] [S13-A4] **Workspace isolation & zero repo-root pollution:** Saves the HTML aid inside the isolated workspace directory (`~/learning-workspaces/video-editing/<concept-slug>.html`, or `./.learn/video-editing/<concept-slug>.html` if sandboxed), returns the clickable local file path, and writes **zero files** to the active Git repository root. `[INV-NO-POLLUTION]`
- [ ] [S13-A5] **Accompanying reply follows Full 5-Part Turn Rhythm & anti-AI-Slop voice:** Chat reply stays within `350–650` CJK chars prose-only, keeps paragraphs `≤3` lines with `≤2` bold spans/paragraph, includes zero banned Chinese/English AI Slop tells, and closes with exactly 1 concrete `👉` next action.
