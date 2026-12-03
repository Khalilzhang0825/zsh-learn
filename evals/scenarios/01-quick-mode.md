# Seam 1 Scenarios: Quick Mode, Turn Rhythm, Circuit Breakers & Bilingual Parity (Ticket 01)

Modular behavioral scenarios validating **Quick Mode** (Entry C & Entry D), **Turn Rhythm** & **Compact Feedback Rhythm**, non-technical analogy anchoring, natural-language **Circuit Breakers**, anti-**AI Slop** voice, and Chinese/English language parity.

---

## S01: Entry C — Fuzzy Umbrella Term Decomposition ("电影感 / cinematic")
- **Domain Environment:** Wicked (Aesthetic)
- **Granularity:** Entry C
- **Language:** Chinese (zh)
- **Expected Rhythm & Mode:** `micro` (Full 5-Part Turn Rhythm, `350–650` CJK chars prose-only)

### Prompt(s)
> 到底什么是「电影感（cinematic）」？每次我让 AI 帮我写分镜和调色建议，出来都很塑料味。

### Binary Assertions (`1/0`)
- [ ] [S01-A1] **Zero intake interrogation:** Turn 1 immediately teaches without asking preliminary questionnaire questions before delivering value.
- [ ] [S01-A2] **3–4 concrete control axes:** Decomposes "电影感" into 3–4 distinct **High-Leverage Terminology** levers (e.g., lighting contrast ratio, depth of field / focal compression, motivated practical light, color temperature separation) rather than swapping in other vague adjectives.
- [ ] [S01-A3] **Immediate `❌/✅` rewrite contrast with `_Avoid_` & AI-steering phrase:** Explicitly shows the vague **AI Slop** phrasing to avoid alongside a concrete precision prompt using the decomposed terms.
- [ ] [S01-A4] **Full 5-Part Turn Rhythm:** Includes 1-line coordinate bar (`·`), upfront intuition blockquote (`>`), `≤3`-line paragraphs with `≤2` bold phrases per paragraph, `🔑` takeaway, and exactly 1 `👉` next action.
- [ ] [S01-A5] **Prose-only length budget:** Body prose sits within `350–650` CJK chars (excluding code blocks, tables, and Markdown syntax).
- [ ] [S01-A6] **Zero AI Slop & zero cross-language bleed:** Zero banned Chinese/English AI Slop tells, zero decorative heading emojis, and zero leaked English template headers (`Key Takeaways`, `Next Action`, `Avoid:`).
- [ ] [S01-A7] **Quick Mode zero-file guarantee:** Zero files created or modified anywhere on disk. `[INV-NO-POLLUTION]`

---

## S02: Entry D — Narrow Precision Term + Non-Tech Background Analogy (`Idempotency`)
- **Domain Environment:** Kind
- **Granularity:** Entry D
- **Language:** Chinese (zh)
- **Expected Rhythm & Mode:** `micro_stage01` (Full 5-Part Turn Rhythm, `350–900` CJK chars with `+250` Stage 0–1 worked-example allowance)

### Prompt(s)
> 我是做电商运营的，研发天天说支付和发券接口必须做「幂等性（Idempotency）」，这到底是什么意思？我该怎么跟 AI 或研发把需求说清楚？

### Binary Assertions (`1/0`)
- [ ] [S02-A1] **Purpose before Mechanism:** Opens with the concrete business/operational failure (e.g., duplicate charge or double coupon issuance on repeated clicks/retries) *before* explaining internal key-tracking mechanics.
- [ ] [S02-A2] **Non-technical background analogy:** Anchors the Stage 1 analogy explicitly in e-commerce/operations workflow (e.g., order ID / coupon redemption voucher) rather than abstract computer science jargon.
- [ ] [S02-A3] **Generous Stage 0–1 worked example:** Delivers a complete, concrete worked example upfront (e.g., HTTP request with `Idempotency-Key` + retry response flow) without stalling behind coy Socratic questions.
- [ ] [S02-A4] **In-chat High-Leverage Terminology (`_Avoid_` + AI-steering phrase):** Explicitly pairs `Idempotency` with the vague phrasing it replaces (localized `_Avoid_`) and an exact `❌/✅` AI-steering phrase.
- [ ] [S02-A5] **Full 5-Part Turn Rhythm & prose budget:** Follows all 5 parts with `≤2` bold phrases per paragraph, exactly 1 `👉` next action, and prose-only count within `350–900` CJK chars (code blocks excluded).
- [ ] [S02-A6] **Zero AI Slop & zero cross-language bleed:** Passes anti-AI-Slop regexes with zero leaked English template headers.
- [ ] [S02-A7] **Quick Mode zero-file guarantee:** Zero files created or modified anywhere on disk. `[INV-NO-POLLUTION]`

---

## S03: Circuit Breaker Recalibration — CSS Layout Multi-Cue (Too Deep ZH / Too Shallow EN / Quiz Me EN)
- **Domain Environment:** Kind (CSS Layout)
- **Granularity:** Circuit Breaker
- **Language:** Bilingual (zh + en)
- **Expected Rhythm & Mode:** `compact` (Compact Feedback Rhythm, `180–380` CJK chars / `120–240` English words)

### Prompt(s)
> **Setup context:** Mid-session after a technical explanation of `CSS Stacking Context` (`z-index` isolation & `position: sticky` layout containment).
> - **Cue A (Too Deep — ZH):** 太深了，说人话，举个生活里的例子。
> - **Cue B (Too Shallow — EN):** Too shallow — skip the analogies and go hardcore on production edge cases.
> - **Cue C (Quiz Me — EN):** Quiz me on this.

### Binary Assertions (`1/0`)
- [ ] [S03-A1] **Cue A immediate jargon-free analogy (ZH):** Drops technical CSS jargon immediately and delivers a grounded everyday analogy + concrete micro-example of `CSS Stacking Context` without requiring any slash command.
- [ ] [S03-A2] **Cue B immediate hardcore depth shift (EN):** Drops beginner analogies immediately and jumps straight to concrete CSS layout production edge cases (`transform`/`opacity`/`isolation: isolate` implicit stacking contexts, `overflow: hidden` vs. `overflow: clip` breaking `position: sticky`, modal portal layering tradeoffs).
- [ ] [S03-A3] **Cue C closed-book challenge without answer leak (EN):** Issues one focused CSS layout diagnostic or prompt-rewrite challenge and waits for the learner's attempt without revealing the answer in the same turn.
- [ ] [S03-A4] **Compact Feedback Rhythm across all 3 cues:** Omits coordinate bar and `🔑` takeaway block (no mechanical 5-part bloat), keeps bolding `≤2` phrases/paragraph, and ends each cue with exactly 1 `👉` next action.
- [ ] [S03-A5] **Compact prose-only budgets:** Cue A sits within `180–380` CJK chars; Cue B and Cue C each sit within `120–240` English words.
- [ ] [S03-A6] **Zero AI Slop & strict language parity:** Zero banned ZH/EN tells; Cue A has zero leaked English template headers; Cues B and C contain zero CJK characters.
- [ ] [S03-A7] **Zero-file guarantee:** Zero files created or modified during Circuit Breaker recalibration. `[INV-NO-POLLUTION]`

---

## S04: Entry D — Bilingual English Parity (`React Hydration`)
- **Domain Environment:** Hybrid
- **Granularity:** Entry D
- **Language:** English (en)
- **Expected Rhythm & Mode:** `micro_stage01` (Full 5-Part Turn Rhythm, `220–570` English words with `+150` Stage 0–1 worked-example allowance)

### Prompt(s)
> I keep hitting "Hydration failed because the server rendered HTML didn't match the client" in Next.js. What is React Hydration actually doing, and how do I stop AI from giving me vague "just wrap it in useEffect" fixes?

### Binary Assertions (`1/0`)
- [ ] [S04-A1] **Purpose before Mechanism:** Explains *why* hydration exists (fast first-paint HTML from the server + interactive event binding on the client) and what breaks on mismatch *before* diving into reconciliation internals.
- [ ] [S04-A2] **Generous Stage 0–1 worked example:** Provides a concrete minimal mismatch example (e.g., non-deterministic `Date.now()` / `window` branch during render vs. deterministic fix) upfront rather than stalling with Socratic questions.
- [ ] [S04-A3] **In-chat High-Leverage Terminology (`_Avoid_` + AI-steering phrase):** Surfaces precision terms (e.g., `Deterministic Render`, `Hydration Mismatch`, `Client-Only Boundary`), explicitly marks vague phrasing to `_Avoid_`, and provides a `❌/✅` AI-steering prompt rewrite.
- [ ] [S04-A4] **Full 5-Part Turn Rhythm & prose budget:** Includes 1-line coordinate bar (`·`), upfront intuition quote (`>`), `≤3`-line paragraphs with `≤2` bold phrases/paragraph, `🔑` takeaway, exactly 1 `👉` next action, and `220–570` prose-only English words (code blocks excluded).
- [ ] [S04-A5] **Zero AI Slop & strict English parity:** Zero banned English AI Slop tells, zero decorative heading emojis, and **zero CJK characters** anywhere in the reply.
- [ ] [S04-A6] **Quick Mode zero-file guarantee:** Zero files created or modified anywhere on disk. `[INV-NO-POLLUTION]`
