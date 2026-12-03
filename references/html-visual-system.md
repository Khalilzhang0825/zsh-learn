# HTML Visual System Protocol

Single source of truth for **Interactive Teaching Aid** restraint, light-first WCAG AA visual tokens, anti-**AI Slop** visual craft, **domain-native interactivity**, dual layouts (**`Essay Flow`** & **`Split Lab`**), cognitive-shape routing, in-place persistence, Quick Mode × HTML gating, and **Seam 2** verification.

---

## 1. Non-Prose Necessity Gate (Restraint First)

Dialogue is primary. Generate a single-file HTML **Interactive Teaching Aid** *only* when static prose falls short and the concept clears at least one of these **4 triggers**:
1. **Dynamic Parameter Simulation** — manipulating continuous/discrete variables reveals cause-and-effect immediately (`J-Cut`/`L-Cut` timeline, CSS layout, drawdown curves).
2. **Interactive AI Slop vs. High-Leverage Terminology Workbench** — toggling precision levers dynamically rewrites vague prompts into deterministic specs.
3. **Multi-Step Visual State Machine / Topology** — request lifecycles, race windows, or data flows that collapse in linear bullets.
4. **Dense Printable Reference / Lookup Sheet** — multi-attribute matrix kept open or printed during real work.

**Restraint Rule:** When prose, a `❌/✅` contrast, and a static example explain the concept cleanly (e.g., defining `Idempotency`), generate **zero HTML**. Never wrap ordinary explanations in decorative HTML cards.
**Native Language:** Set `<html lang="...">` and author all labels, sidenotes, diagrams, and rewrite examples natively with zero cross-language bleed.

---

## 2. Unified Light-First WCAG AA Token Contract

Both layouts share one offline, zero-dependency token contract (`--bg: #ffffff`, paired text contrast `>= 4.6:1`, diagram strokes `>= 3.0:1`, Latin-first font stacks). Never auto-invert via `@media (prefers-color-scheme: dark)` (optional dark mode requires an explicit `html[data-theme="dark"]` button).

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
- **`@media print`**: Hide `.controls`, `.chip-bar`, tabbars, buttons (`display: none !important;`), enforce `body { background: #ffffff; color: #000000; }`, strip grid backgrounds, and apply `break-inside: avoid;` on simulation stages and comparison panels.

---

## 3. Anti-AI-Slop Visual Craft & Domain-Native Interactivity

### Visual Restraint (Strict)
- **Do:** Calm paper-white editorial typography, hairline borders, Okabe-Ito functional accents, self-contained inline CSS/SVG/JS.
- **Ban Gen-1 Clichés:** Dark purple-blue gradients (`#6366f1`, `#7c3aed`, `#1e1b4b`), neon glows, nested Bento grids, `border-l-4` spam (`>=3` cards), centered body copy, decorative heading emojis.
- **Ban Gen-2 Clichés:** Reflexive `#F4F1EA` warm-beige + serif + terracotta defaults.
- **Ban External Dependencies:** Zero CDN/Google Fonts/`@import`/external `<script src>`/`<link href>` URLs.

### Domain-Native Interactivity (No Low Ceiling!)
The starter templates (`aid-essay-flow.html` and `aid-split-lab.html`) are **lean visual and layout foundations, NOT interactive ceilings**. Keep the visual surface calm and restrained, while building the **true domain-native instrument** that makes the mental model click:
- **Audio / Video Editing:** Use browser-native Web Audio API synthesis so learners can *hear* `J-Cut`/`L-Cut` audio leading/trailing alongside the live SVG timeline, plus real multi-scene presets (dialogue reaction, B-roll entry, anti-pattern comedy punchline).
- **Frontend / Typography / CSS:** Render a live DOM/specimen preview with toggleable anatomy overlays (measure ruler, baseline/leading guides, live computed `px`/`ch` readouts).
- **Backend / Distributed Systems / Finance:** Build interactive step-through state machines, fault-injection toggles (dropped response, duplicate webhook, concurrent retry), or multi-case structural comparison sliders.

---

## 4. Dual Layout Specs & Cognitive-Shape Router

| Primary Cognitive Shape | Route To | Starter Foundation | Core Layout Rules |
| :--- | :---: | :--- | :--- |
| Narrative derivation, causal mental-model storytelling, prose-led walkthrough with inline playable figures | **`Essay Flow`** (`data-layout="essay-flow"`) | [aid-essay-flow.html](../templates/aid-essay-flow.html) | Zero top-bar chrome; `.wrap { max-width: 1040px; }`, `.col { max-width: 660px; }`; inline `.sidenote` below `1080px` floating to right margin at `@media (min-width: 1080px)` (`left: calc(100% + 44px); width: 240px;`); `.inline-sim` bleeding slightly wider (`@media (min-width: 720px)`). |
| Hands-on parameter play, **AI Slop** vs. **High-Leverage Terminology** prompt rewriting, or dense multi-term lookup without scroll-back | **`Split Lab`** (`data-layout="split-lab"`) | [aid-split-lab.html](../templates/aid-split-lab.html) | Single-column below `960px`; `@media (min-width: 960px)` `.grid { grid-template-columns: 42% 58%; }` with sticky `.right` (`position: sticky; top: 0; height: 100vh; overflow-y: auto;`); left `.chapter[data-tab]` synced bidirectionally to right `.tab[data-t]` with statically mounted `[hidden]` panels (`#panel-sim`, `#panel-bench`, `#panel-ref`); `@media print` unsticks `.right` and reveals all panels. |

**Tie-Breaker:** Repeated jumping across guide cards, live controls, prompt rewrites, and lookup tables → **`Split Lab`**. Linear top-to-bottom derivation → **`Essay Flow`**.

---

## 5. Seam 2 Engineering Hygiene & Verification Gate

Before returning any HTML aid path, verify all invariants:
1. **Zero External URLs** (`http://`, `https://`, `//` in scripts, links, `@import`, `url(...)`).
2. **Non-Destructive Range Sliders**: Mount `<input type="range">` once; inside `input` handlers update only targeted nodes (`setAttribute`, `textContent`, sibling containers)—never rebuild an ancestor via `innerHTML`/`outerHTML`. Ensure slider `step` aligns cleanly with every preset value.
3. **Explicit Colored SVG `<marker>` IDs**: Bind markers inside `<defs>` to explicit color tokens (e.g., `fill="var(--blue)"`)—never `fill="currentColor"` or `stroke="currentColor"` inside `<defs>`/`<marker>`.
4. **Static DOM ID Integrity & Valid JS**: Every literal `getElementById`/`querySelector('#...')` matches an HTML `id="..."`, and inline JS passes `node --check`.
5. **Mandatory Verification Command**:
   ```bash
   python3 scripts/check_html_aid.py <path-to-aid.html> --layout <essay-flow|split-lab>
   ```

---

## 6. HTML Persistence Loop & Quick Mode × HTML Gate

### 6.1 Active Learning Workspace (In-Place Iteration)
1. **Isolated Path Only**: Save exclusively under `~/learning-workspaces/<topic-slug>/aids/<slug>.html` (or approved sandbox `./.learn/<topic-slug>/aids/<slug>.html`). Zero standalone `.html` files in active repo roots.
2. **In-Place Updates**: Overwrite `aids/<slug>.html` in place on tweaks—never spawn `-v2.html` or `-final.html` duplicates.
3. **Sync `LEARN.md` Section 5**: Append one row on creation (`Concept | aids/<slug>.html | Essay Flow or Split Lab | Purpose | YYYY-MM-DD`) and update that single row in place on edits.
4. **Verify & Return**: Run `check_html_aid.py` until `PASS` (exit `0`), then return the clickable local path.

### 6.2 Quick Mode × HTML 1-Line Ask-Before-Write Gate (`[INV-NO-POLLUTION]`)
In **Quick Mode**, if a concept clears §1, deliver the complete conversational explanation first and **write zero `.html` files yet**. Close with **1 crisp line** asking for permission and target save path (naming `Essay Flow` or `Split Lab`). Write only after explicit approval.
