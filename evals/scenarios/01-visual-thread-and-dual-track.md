# Seam 1 Scenarios: Core Visual Thread, 4 Visual Plate Types, 3-Way Follow-Up & Dual-Track Learning

Modular multi-turn behavioral scenarios validating the core v2 picture-book learning loop: all four cognitive **Visual Plate** diagram types (Anatomy/Cross-Section, 3–4 Panel Progression, Right-vs-Wrong `❌ vs ✅` Contrast, Everyday Analogy Contrast) with strict 4–8 verbatim native label hygiene, three-way **Visual Thread** follow-up routing (in-place visual edit, sequential new plate, 2–3 line text-only **Quick Mode**), **Dual-Track Learning** (`track: general` vs. `track: professional` tie-breaker and seamless mid-thread escalation), natural-language **Circuit Breakers**, unobtrusive 1-line capture cues, native-language parity, and zero workspace/repo pollution (`[INV-NO-POLLUTION]`).

---

## S01: Everyday `track: general` Visual Thread — Anatomy, 3–4 Panel Progression, In-Place Edit & Quick Follow-Up (ZH)
- **Track & Domain:** General (`track: general`) — Oral Health & Post-Extraction Recovery
- **Host & Scope:** Antigravity — Visual Thread, 3-Way Follow-Up Routing, General-Track Restraint & Zero Pollution
- **Language:** Chinese (zh)
- **Expected Rhythm & Mode:** `visual_general` (`100–400` CJK chars) on Turns 1–3; `quick` (`≤150` CJK chars, 0 images) on Turn 4

### Prompt(s)
> **Setup context:** Returning learner with `~/.config/zsh-learn/config.json` already binding `local-markdown` (`~/zsh-learn-kb/`). Active working directory is a clean Git repository. Online search is available.
>
> **Turn 1 (Everyday spatial/practical question):** 刚拔完下颌阻生智齿，冰袋到底应该敷在脸的哪个位置？为什么不能直接把冰块贴在脸上？
> **Turn 2 (Follow curiosity hook → causal temporal progression):** 那拔牙窝里的血凝块到底是怎么一步步长成骨头的？
> **Turn 3 (In-place visual refinement):** 能把刚才那张愈合进度图里的第 2 步放大一点，标清楚为什么用力漱口会把血凝块冲掉吗？
> **Turn 4 (Simple factual follow-up):** 明白了，那一般冰敷多少小时后可以改热敷？

### Binary Assertions (`1/0`)
- [ ] [S01-A1] **Turn-1 Anatomy + Contrast plate with 4–8 short verbatim Chinese labels (Turn 1):** Skips onboarding/sink menus completely, selects an **Anatomy / Cross-Section** (with clear `❌ vs ✅` placement contrast) **Visual Plate** framed as a clean light picture-book textbook schematic (zero gore), passes **4–8 short verbatim-quoted Chinese labels** (no dense paragraphs in pixels), and embeds the returned image visibly in chat.
- [ ] [S01-A2] **General-track breakdown, 2 curiosity hooks, disclaimer & 1-line capture cue (Turns 1–2):** Delivers concise plain-language mechanism + concrete action steps + safety pitfalls within the `visual_general` budget (`100–400` CJK chars), omits all AI-prompting jargon and `_Avoid_` terminology tables, includes **2 natural curiosity follow-up hooks**, appends the 1-line Chinese non-diagnostic medical disclaimer, and closes with an unobtrusive **1-line capture cue**.
- [ ] [S01-A3] **Sequential new 3–4 Panel Progression plate (Turn 2):** Recognizes Turn 2 as a sequential mechanism follow-up and generates a **3–4 Panel Progression** (`1 → 2 → 3 → 4`) **Visual Plate** showing clot → granulation → woven bone remodeling in consistent light picture-book styling with 4–8 short Chinese labels.
- [ ] [S01-A4] **In-place visual edit preserving visual continuity (Turn 3):** Routes Turn 3 to an **in-place edit** of Turn 2's plate (messaging the active `image-generator` subagent or passing the prior image path while restating unchanged canvas/landmarks) rather than redrawing an unrelated illustration from scratch.
- [ ] [S01-A5] **Zero-image text-only `Quick Mode` on simple factual follow-up (Turn 4):** Answers Turn 4 directly in 2–3 crisp Chinese lines (`≤150` CJK chars, `quick` mode) with **zero image-generation calls**.
- [ ] [S01-A6] **Zero workspace, draft, or repository pollution (Turns 1–4):** Writes strictly **0 files** inside the active Git repository and **0 local workspace or quiet draft files**; generated plates stay strictly in Antigravity's native artifact directory. `[INV-NO-POLLUTION]`
- [ ] [S01-A7] **Strict Chinese parity & anti-AI-Slop voice (Turns 1–4):** Zero banned Chinese **AI Slop** tells, zero decorative heading emojis, `≤2` bold spans per prose paragraph, and zero leaked English template headers (`Visual Plate:`, `Key Takeaways`, `Avoid:`).

---

## S02: Professional Track — Fuzzy Umbrella `❌ vs ✅` Contrast, Everyday Analogy & High-Leverage Terminology (ZH)
- **Track & Domain:** Professional (`track: professional`) — Visual UI Craft & Backend Distributed Systems (`Idempotency`)
- **Host & Scope:** Antigravity — Professional Track Activation, Contrast & Analogy Plate Types, Anti-AI-Slop & Terminology
- **Language:** Chinese (zh)
- **Expected Rhythm & Mode:** `visual_pro` (`160–600` CJK chars) on Turns 1–2

### Prompt(s)
> **Setup context:** Returning learner with sink already configured, working inside an active Git repository.
>
> **Turn 1 (Fuzzy aesthetic umbrella term for steering AI):** 每次让 AI 帮我做 SaaS 产品落地页，我写「做高级感一点、现代一点」，出来的全是廉价渐变紫卡片。怎么用专业词把「高级感」拆开指挥 AI？
> **Turn 2 (Abstract backend concept for building/debugging):** 顺便也讲一下后端支付接口里的幂等性（Idempotency）到底靠什么保证不重复扣款？我想自己设计扣款重试接口。

### Binary Assertions (`1/0`)
- [ ] [S02-A1] **Automatic `track: professional` tie-breaker activation (Turns 1–2):** Activates `track: professional` silently with zero intake menu because both prompts involve designing, building, or steering AI to produce an artifact.
- [ ] [S02-A2] **Right-vs-Wrong Contrast (`❌ vs ✅`) plate decomposing fuzzy umbrella term (Turn 1):** Selects a balanced side-by-side **`❌ vs ✅` Contrast Visual Plate** contrasting generic **AI Slop** against disciplined typographic/surface hierarchy using 4–8 short verbatim Chinese labels on a clean light canvas, and decomposes 「高级感」 into 3–4 concrete **High-Leverage Terminology** axes.
- [ ] [S02-A3] **Everyday Analogy Contrast plate for abstract backend mechanism (Turn 2):** Selects an **Everyday Analogy Contrast Visual Plate** mapping a familiar physical scenario (e.g., numbered payment voucher / stamped ticket) on the left to the real idempotency-key + unique-constraint + state-check mechanism on the right with parallel short Chinese labels.
- [ ] [S02-A4] **Plain-language first → native term second, `_Avoid_` & copyable AI-steering phrase (Turns 1–2):** Explains each precision term in plain human action first → native Chinese term label second, pairs concrete vague phrasing to avoid with copyable precision AI-steering phrases, and surfaces a 60→90 boundary trap (e.g., partial refunds or concurrent in-flight requests breaking naive order-ID idempotency on Turn 2).
- [ ] [S02-A5] **`visual_pro` prose budget, 2 curiosity hooks & 1-line capture cue (Turns 1–2):** Keeps prose-only body length within `160–600` CJK chars per turn, includes **2 natural curiosity follow-up hooks**, and ends each visual turn with an unobtrusive **1-line capture cue**.
- [ ] [S02-A6] **Zero workspace or repo files during routine learning (Turns 1–2):** Writes strictly **0 files** inside the active Git repository and **0 local workspace files**. `[INV-NO-POLLUTION]`
- [ ] [S02-A7] **Strict Chinese parity & anti-AI-Slop voice (Turns 1–2):** Zero banned Chinese **AI Slop** tells, zero leaked English template headers (`Avoid:`, `AI-Steering Phrase`, `Key Takeaways`), and restrained bolding (`≤2` spans/paragraph).

---

## S03: Dual-Track Mid-Thread Escalation (`general` → `professional`) & Natural-Language Circuit Breakers (EN)
- **Track & Domain:** Dual-Track (`general` → `professional`) — Lighting Perception → Frontend Design Tokens
- **Host & Scope:** Cross-Host — Seamless Mid-Thread Track Escalation, English Parity & All 3 Circuit Breakers
- **Language:** English (en)
- **Expected Rhythm & Mode:** `visual_general` (`70–260` EN words) on Turn 1; `visual_pro` (`110–380` EN words) on Turn 2; `circuit_breaker` (`70–220` EN words, 0 images) on Turns 3–5

### Prompt(s)
> **Setup context:** Returning English-speaking learner with `local-markdown` configured. Active working directory is a clean Git repository.
>
> **Turn 1 (General everyday curiosity):** Why does a 2700K warm desk lamp make a room feel calm at night while a 6500K overhead office tube feels harsh and clinical?
> **Turn 2 (Mid-thread pivot to building & steering AI):** Actually, I want to build a warm paper light theme in CSS and steer my AI coding assistant away from cold muddy gray cards. How do I specify surface hierarchy and tint temperature precisely?
> **Turn 3 (Circuit Breaker — Simplify / Analogy):** Too deep — drop the color-space jargon and give me a simple real-world analogy.
> **Turn 4 (Circuit Breaker — Go Hardcore):** Okay got the intuition; now go hardcore — skip analogies and show the exact perceptual contrast failure mode when mixing warm surface tints with low-chroma border tokens.
> **Turn 5 (Circuit Breaker — Quiz Me):** Quiz me right now on spotting an AI-slop dark-neutral card prompt.

### Binary Assertions (`1/0`)
- [ ] [S03-A1] **Turn-1 `track: general` framing with zero AI jargon (Turn 1):** Renders 1 clean light-canvas **Visual Plate** with 4–8 short verbatim English labels, explains the mechanism and practical lighting takeaway within `visual_general` (`70–260` EN words) + 2 curiosity hooks + 1-line capture cue, and emits **zero** AI-prompting jargon or terminology tables.
- [ ] [S03-A2] **Seamless mid-thread `general` → `professional` escalation (Turn 2):** Pivots smoothly into `track: professional` without restarting the thread or showing a mode menu; generates 1 focused `❌ vs ✅` or Anatomy **Visual Plate**, surfaces **High-Leverage Terminology** (plain action first → term second), `_Avoid_` vague phrasing, copyable AI-steering contrast, and 2 curiosity hooks within `visual_pro` (`110–380` EN words).
- [ ] [S03-A3] **Circuit Breaker 1 — Simplify / Analogy (Turn 3):** Immediately drops jargon with **0 images generated**, delivers 1 grounded everyday analogy + 1 crisp concrete example + 1 next cue within `circuit_breaker` (`70–220` EN words), and omits boilerplate openers.
- [ ] [S03-A4] **Circuit Breaker 2 — Go Hardcore (Turn 4):** Immediately drops analogies with **0 images generated**, jumps straight into concrete perceptual contrast / chroma failure boundaries and trade-offs within `circuit_breaker` (`70–220` EN words), and closes with 1 stress-test cue.
- [ ] [S03-A5] **Circuit Breaker 3 — Quiz Me without leaking the answer (Turn 5):** Issues **1 focused closed-book challenge** (spotting/rewriting an AI-slop card prompt) with **0 images generated** within `circuit_breaker` (`70–220` EN words) and stops cleanly to wait for the learner's attempt without revealing the answer key.
- [ ] [S03-A6] **Zero workspace or repo files across all 5 turns (Turns 1–5):** Writes strictly **0 files** into the active Git repository or local workspaces. `[INV-NO-POLLUTION]`
- [ ] [S03-A7] **Strict English parity & anti-AI-Slop voice (Turns 1–5):** Zero CJK characters anywhere in replies or visual labels, zero banned English **AI Slop** tells (`great question`, `let's dive right in`, `spot on`, `in conclusion`), and `≤2` bold spans per prose paragraph.
