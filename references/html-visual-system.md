# Visual & HTML Aid System Protocol

Single source of truth for **Interactive Teaching Aid** restraint, light-first WCAG AA visual tokens, anti-**AI Slop** visual craft, **Plain-Language First** visual/control simplicity, the **Two-Speed Visual Ladder** (**Speed 1: Concept Blueprint SVG** → **Speed 2: `Essay Flow` & `Split Lab` Interactive HTML**), in-place persistence, Quick Mode × Visual gating, and **Seam 2** verification.

---

## 1. Non-Prose Necessity Gate (Restraint First)

Dialogue is primary. Generate a standalone visual aid (`.svg` or `.html`) *only* when static prose falls short and the concept clears at least one of these **4 triggers**:
1. **Dynamic Parameter Simulation** — manipulating continuous/discrete variables reveals cause-and-effect immediately (`J-Cut`/`L-Cut` timeline, CSS layout, drawdown curves).
2. **Interactive AI Slop vs. High-Leverage Terminology Workbench** — toggling plain-language craft levers dynamically rewrites vague prompts into deterministic specs.
3. **2D Spatial Concept Anatomy / State Machine** — multi-part concept decomposition, request lifecycles, or "vague wish → precision term" anatomy that reads 5× faster as a 2D map than linear bullets.
4. **Dense Printable Reference / Lookup Sheet** — multi-attribute matrix kept open or printed during real work.

**Restraint Rule:** When concise prose, a `❌/✅` contrast, and a static example explain the concept cleanly (e.g., defining `Idempotency` in text), generate **zero visual files**. Never wrap ordinary explanations in decorative cards.
**Native Language & Native-First Terminology:** Set `<html lang="...">` (or `<svg>`) and author every kicker, chapter tag, heading, analogy, sidenote, control label, and terminology table natively with zero cross-language bleed. For Chinese learners, express **High-Leverage Terminology** in natural Chinese by default (no English kickers like `CHAPTER 01` or unsolicited English jargon badges); include English terms only when explicitly requested by the learner, or for literal code/syntax tokens and exact terms the learner typed.

---

## 2. Unified Light-First WCAG AA Token Contract

All visual formats (**`Blueprint SVG`**, **`Essay Flow`**, **`Split Lab`**) share one offline, zero-dependency token contract (`--bg: #ffffff`, paired text contrast `>= 4.6:1`, diagram strokes `>= 3.0:1`, Latin-first font stacks). Never auto-invert via `@media (prefers-color-scheme: dark)` (optional dark mode requires an explicit `html[data-theme="dark"]` button).

```css
:root {
  --bg: #ffffff;          --bg-subtle: #f7f7f5;  --bg-stage: #fafaf8;
  --ink: #171715;         --ink-secondary: #4e4e48; --ink-muted: #64645c;
  --border: #e5e5df;      --border-strong: #c8c8be;
  --blue: #006ba6;        --blue-bg: #eef6fb;
  --green: #007554;       --green-bg: #edf8f4;
  --orange: #945700;      --orange-bg: #fdf6e9;  --orange-stroke: #c97a00;
  --red: #b84200;         --red-bg: #fdf1ec;
  --serif: "Iowan Old Style", Georgia, "Songti SC", "STSong", "Noto Serif CJK SC", serif;
  --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
  --mono: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
}
```

- **`tabular-nums`**: Apply `font-variant-numeric: tabular-nums;` on readouts, timecodes, metrics, and tables.
- **Motion**: Tactile `120ms` press / `160–180ms` state transitions via `var(--ease-out)`, disabled under `@media (prefers-reduced-motion: reduce)`.
- **`@media print`**: Hide `.controls`, `.chip-bar`, tabbars, buttons (`display: none !important;`), enforce `body { background: #ffffff; color: #000000; }`, strip grid backgrounds, and apply `break-inside: avoid;` on stages and comparison panels.

---

## 3. Anti-AI-Slop Craft, Plain-Language Simplicity & Domain-Native Interactivity

### Visual Restraint (Strict)
- **Do:** Calm paper-white editorial typography, hairline borders, Okabe-Ito functional accents, self-contained inline CSS/SVG/JS.
- **Ban Gen-1 Clichés:** Dark purple-blue gradients (`#6366f1`, `#7c3aed`, `#1e1b4b`), neon glows, nested Bento grids, `border-l-4` spam (`>=3` cards), centered body copy, decorative heading emojis.
- **Ban Gen-2 Clichés:** Reflexive `#F4F1EA` warm-beige + serif + terracotta defaults.
- **Ban External Dependencies:** Zero CDN/Google Fonts/`@import`/external `<script src>`/`<link href>` URLs.

### Beginner-Friendly Visual & Control Simplicity + Thorough Practitioner Substance (Mandatory)
Learners open a teaching aid to truly understand a field or concept at **Competent Practitioner** depth—never intimidate them with cold jargon on buttons, *and* never starve them with a shallow 2-sentence toy card:
1. **Plain-Language Intro & Analogy First:** Every HTML aid and SVG blueprint opens with a clear, jargon-free foundation and everyday analogy *before* introducing terminology or interactive controls.
2. **Human Action First, Precision Term Second:** Every button, toggle switch, slider label, and diagram callout leads with **plain everyday human words** (e.g., `"Tell AI who will read this"`, `"Give 1 concrete example"`, `"Forbid guessing when info is missing"`), tucking the **High-Leverage Terminology** cleanly underneath as a secondary badge (`Context Anchor`, `Few-Shot`, `Fallback Guardrail`) so learners absorb the term naturally.
3. **Lean Controls, Thorough Progressive Substance (Starter ≠ Length Ceiling):** Keep the **starter templates** lean to save input tokens, and keep UI controls clean and focused—**but write the generated teaching aid's prose, sections, and chapters thoroughly enough to genuinely teach the topic end-to-end** (progressive ladder inside the aid: ① Plain-language foundation & mental model → ② How the underlying system actually works → ③ Hands-on interactive controls → ④ Practitioner depth: boundary traps, failure modes, when the rule breaks, and system-level extensions → ⑤ Complete Brain-API lookup & reusable AI-steering recipes). Never mistake "short/thin copy" for "clean design."

### Domain-Native Interactivity (When Interactive HTML Fires)
Starter templates are **lean visual foundations, NOT interactive ceilings**. Keep the surface calm and beginner-readable while building the true domain-native instrument:
- **Audio / Video Editing:** Browser-native Web Audio API synthesis so learners *hear* `J-Cut`/`L-Cut` offsets alongside the live SVG timeline.
- **Frontend / Typography / CSS:** Live rendered specimen with toggleable anatomy overlays (measure ruler, leading guides).
- **Prompting / Writing / Backend:** Clicking plain-language lever switches to watch one realistic messy input transform step-by-step from generic AI Slop into a crisp deliverable.

---

## 4. Two-Speed Visual Ladder & Cognitive-Shape Router

Choose the lightest format that genuinely solves the cognitive bottleneck:

| Speed & Format | When to Route Here | Starter Foundation | Core Layout Rules |
| :--- | :--- | :--- | :--- |
| **Speed 1 · Concept Blueprint SVG** (`svg-blueprint`, ~110–150 lines) | Fast 2D spatial anatomy of a concept or "vague wish → plain-language steps + precision terms" map that embeds cleanly in Markdown/notes with zero browser friction | [blueprint-anatomy.svg](../templates/blueprint-anatomy.svg) | Standalone valid XML `<svg viewBox="0 0 1160 740">`; paper-white `#ffffff` ground; Okabe-Ito accents; explicit `<marker>` fills; opens with 1-line plain-language analogy; maps everyday actions → **High-Leverage Terminology** → AI-steering phrases. |
| **Speed 2A · `Essay Flow` HTML** (`essay-flow`) | Narrative derivation or causal mental-model walkthrough with an inline playable simulation | [aid-essay-flow.html](../templates/aid-essay-flow.html) | Zero top-bar chrome; `.wrap { max-width: 1040px; }`, `.col { max-width: 660px; }`; plain-language intro + analogy before `.inline-sim`; floating `.sidenote` at `@media (min-width: 1080px)` (`left: calc(100% + 44px); width: 240px;`). |
| **Speed 2B · `Split Lab` HTML** (`split-lab`) | Hands-on parameter play, clickable **AI Slop** vs. **High-Leverage Terminology** prompt switches, or dense multi-term lookup without scroll-back | [aid-split-lab.html](../templates/aid-split-lab.html) | Single-column below `960px`; `@media (min-width: 960px)` `.grid { grid-template-columns: 42% 58%; }` with sticky `.right` (`position: sticky; top: 0; height: 100vh; overflow-y: auto;`); plain-language intro card at top of `.left` before switches/chapters; statically mounted `[hidden]` panels; `@media print` unsticks `.right` and reveals all panels. |

**Upgrade Path:** If a learner views a Speed 1 SVG Blueprint and asks *"make it interactive"*, upgrade cleanly to Speed 2 (`Essay Flow` or `Split Lab`) using the exact same tokens and plain-language labels.

---

## 5. Seam 2 Engineering Hygiene & Verification Gate

Before returning any `.svg` or `.html` aid path, verify all invariants:
1. **Zero External URLs** (`http://`, `https://`, `//` in scripts, links, `@import`, `url(...)`).
2. **Non-Destructive Range Sliders (HTML)**: Mount `<input type="range">` once; update only targeted nodes inside `input` handlers—never rebuild an ancestor via `innerHTML`/`outerHTML`. Ensure `step` aligns cleanly with every preset value.
3. **Explicit Colored SVG `<marker>` IDs**: Bind markers inside `<defs>` to explicit colors—never `fill="currentColor"` or `stroke="currentColor"` inside `<defs>`/`<marker>`.
4. **Static DOM ID Integrity & Valid JS (HTML) / Valid XML (SVG)**: Every literal `getElementById`/`querySelector('#...')` matches an HTML `id="..."`, inline JS passes `node --check`, and standalone SVGs parse cleanly as XML.
5. **Mandatory Verification Command**:
   ```bash
   python3 scripts/check_html_aid.py <path-to-aid> --layout <svg-blueprint|essay-flow|split-lab>
   ```

---

## 6. Persistence Loop & Quick Mode × Visual Gate

### 6.1 Active Learning Workspace (In-Place Iteration)
1. **Isolated Path Only**: Save exclusively under `~/learning-workspaces/<topic-slug>/aids/<slug>.<svg|html>` (or approved sandbox `./.learn/<topic-slug>/aids/<slug>.<svg|html>`). Zero standalone files in active repo roots.
2. **In-Place Updates**: Overwrite `aids/<slug>.<svg|html>` in place on tweaks—never spawn `-v2` or `-final` duplicates.
3. **Sync `LEARN.md` Section 5**: Append one row on creation (`Concept | aids/<slug>.<svg|html> | Blueprint SVG / Essay Flow / Split Lab | Purpose | YYYY-MM-DD`) and update that single row in place on edits.
4. **Verify & Return**: Run `check_html_aid.py` until `PASS` (exit `0`), then return the clickable local path.

### 6.2 Quick Mode × Visual 1-Line Ask-Before-Write Gate (`[INV-NO-POLLUTION]`)
In **Quick Mode**, if a concept clears §1, deliver the complete conversational explanation first and **write zero files yet**. Close with **1 crisp line** asking for permission and target save path (naming `Blueprint SVG`, `Essay Flow`, or `Split Lab`). Write only after explicit approval.
