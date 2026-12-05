# Unified HTML Visual System Protocol

Single source of truth for `zsh-learn`'s **HTML-First Unified Learning Page** architecture: mandatory **Top Inline Overview `<svg>`**, unified light-first WCAG AA tokens, **Plain-Language First** controls, thorough **Competent Practitioner** substance, **`Split Lab`** & **`Essay Flow`** layouts, anti-**AI Slop** craft, zero-pollution in-place persistence, and **Seam 2** verification.

---

## 1. HTML-First Unified Page Architecture (One Complete File)

When a learner invokes `zsh-learn` to learn any concept, term, bottleneck, or domain, generate **one complete, offline, zero-dependency HTML learning page** and return **only the clickable file link with at most a 1-line click hint and 1-line capture cue (`2–3` lines max; zero redundant chat lecture)**.

Every unified learning page combines **five cohesive layers in one file**:
1. **Top Inline Overview `<svg>` (`data-role="overview-svg"`):** A crisp, paper-white bird's-eye visual map right at the top of the page so the learner grasps the big picture in 5 seconds before diving into details.
2. **Plain-Language Foundation & Everyday Analogy:** Jargon-free explanation + concrete everyday analogy right after the overview SVG, establishing intuition before any specialist terminology appears.
3. **Hands-On Interactive Workbench:** Clean, beginner-friendly controls where every switch/slider leads with **plain everyday human words** and tucks the **High-Leverage Terminology** cleanly underneath as a secondary badge.
4. **Thorough Practitioner Depth (Starter ≠ Length Ceiling):** Keep starter templates lean to save input tokens and keep controls uncluttered—**but write the generated page's progressive chapters thoroughly enough to truly master the topic** (underlying mechanism, 3–4 non-obvious boundary traps, decision tables, system-level extensions, and a 10-second AI output audit checklist).
5. **Printable Native-Language Terminology & AI-Steering Dictionary:** Complete lookup table mapping plain meaning → native **High-Leverage Terminology** → `_Avoid_` vague words → copy-ready AI-steering phrases.

**Native Language & Native-First Terminology:** Set `<html lang="...">` and author every kicker, overview SVG label, chapter tag (`第 01 章`, not `CHAPTER 01`), control label, prose chapter, and table natively with zero cross-language bleed. For Chinese learners, express **High-Leverage Terminology** in natural Chinese by default; include English terms *only* when explicitly requested by the learner, or for literal code/protocol identifiers and exact words the learner typed.

---

## 2. Unified Light-First WCAG AA Token Contract

Both **`Split Lab`** and **`Essay Flow`** (and their inline overview `<svg>`) share one offline, zero-dependency token contract (`--bg: #ffffff`, paired text contrast `>= 4.6:1`, diagram strokes `>= 3.0:1`, Latin-first font stacks). Never auto-invert via `@media (prefers-color-scheme: dark)` (optional dark mode requires an explicit `html[data-theme="dark"]` toggle button).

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
- **`@media print`**: Hide `.controls`, `.chip-bar`, tabbars, buttons (`display: none !important;`), enforce `body { background: #ffffff; color: #000000; }`, strip grid backgrounds, unstick `.right`, reveal `.tab-panel[hidden]`, and apply `break-inside: avoid;` on overview SVG, simulation stages, and cards.

---

## 3. Anti-AI-Slop Craft & Domain-Native Interactivity

- **Do:** Calm paper-white editorial typography, hairline borders, Okabe-Ito functional accents, self-contained inline CSS/SVG/JS, and authentic domain-native instruments (Web Audio API synthesis for audio/editing, live rendered typography/DOM rulers for frontend/design, live AI output transformation switches for prompting/writing, step-through state machines for backend).
- **Ban Gen-1 Clichés:** Dark purple-blue gradients (`#6366f1`, `#7c3aed`, `#1e1b4b`), neon glows, nested Bento grids, `border-l-4` spam (`>=3` cards), centered body copy, decorative heading emojis.
- **Ban Gen-2 Clichés:** Reflexive `#F4F1EA` warm-beige + serif + terracotta defaults.
- **Ban External Dependencies:** Zero CDN/Google Fonts/`@import`/external `<script src>`/`<link href>` URLs.

---

## 4. Dual Layout Specs & Cognitive-Shape Router

| Primary Cognitive Shape | Layout & Starter | Structure (Both Start with Top Inline Overview `<svg>`) |
| :--- | :--- | :--- |
| Hands-on switches, **AI Slop** vs. precision prompt rewrites, parameter play, or multi-chapter guide + lookup without scroll-back | **`Split Lab`** (`data-layout="split-lab"`, [aid-split-lab.html](../templates/aid-split-lab.html)) | Full-width top **Overview SVG Hero** (`.overview-band`) → below it, single-column `<960px` / `@media (min-width: 960px)` `.grid { grid-template-columns: 42% 58%; }` with scrollable left thorough guide + plain-language switches and sticky right workbench (`position: sticky; top: 0; height: 100vh; overflow-y: auto;`) with statically mounted `[hidden]` tabs. |
| Linear narrative derivation, causal timeline, or prose-led mental-model walkthrough with inline playable figure | **`Essay Flow`** (`data-layout="essay-flow"`, [aid-essay-flow.html](../templates/aid-essay-flow.html)) | Zero top-bar chrome; `.wrap { max-width: 1040px; }`, `.col { max-width: 660px; }`; opens with **Top Inline Overview `<svg>`** → plain-language intro + analogy → inline playable `.inline-sim` → floating `.sidenote` at `@media (min-width: 1080px)` (`left: calc(100% + 44px); width: 240px;`) → boundary traps & printable terminology table. |

---

## 5. Seam 2 Engineering Hygiene & Verification Gate

Before returning the clickable HTML link to the learner, verify all invariants:
1. **Inline Overview `<svg>` Present:** Page includes an inline `<svg data-role="overview-svg" viewBox="...">` near the top giving a 5-second visual concept map.
2. **Zero External URLs:** Zero `http://`, `https://`, or `//` URLs in `<script src>`, `<link href>`, `@import`, or CSS `url(...)`.
3. **Non-Destructive Range Sliders:** Mount `<input type="range">` once; update only targeted nodes inside `input` handlers—never rebuild an ancestor via `innerHTML`/`outerHTML`. Align `step` with every preset value.
4. **Explicit Colored SVG `<marker>` IDs:** Bind `<marker>` fills inside `<defs>` to explicit colors—never `fill="currentColor"` or `stroke="currentColor"` inside `<defs>`/`<marker>`.
5. **Static DOM ID Integrity & Valid JS:** Every literal `getElementById`/`querySelector('#...')` matches an HTML `id="..."`, and inline JS passes `node --check`.
6. **Mandatory Verification Command:**
   ```bash
   python3 scripts/check_html_aid.py <path-to-file.html> --layout <split-lab|essay-flow>
   ```

---

## 6. Zero-Pollution Persistence & Minimal Chat Delivery

1. **Out-of-Repo Default Path & Quiet Draft:** Save directly to `~/learning-workspaces/<topic-slug>/<concept-slug>.html` (never inside an active Git repo root) and maintain a quiet `.draft-<concept-slug>.md` alongside it for **Convergence Capture** / Lazy Catch-Up (suppressed whenever per-session `private` opt-out is active; deleted once filed to the **Knowledge Sink**).
2. **Sandbox Fallback:** If external writes to `~/` are blocked by a harness sandbox, offer a **1-line binary choice**: `(a)` save to isolated `./.learn/<topic-slug>/<concept-slug>.html` (reminding to add `.learn/` to `.gitignore`), or `(b)` stay in zero-file text-only **Quick Mode**.
3. **In-Place Updates:** When the learner requests refinements, added chapters, or new examples for the same concept, overwrite the exact same `<concept-slug>.html` file in place (zero `-v2` / `-final` duplicates). If a `LEARN.md` workspace exists, sync Section 5 (Aids Index).
4. **Minimal Chat Output (2–3 Lines Max):** Once `check_html_aid.py` exits `0` (`PASS`), return only the clickable local file link, at most 1 short click-hint line, and a 1-line capture cue (omitted in `private` mode)—zero redundant Markdown lecture in chat.
