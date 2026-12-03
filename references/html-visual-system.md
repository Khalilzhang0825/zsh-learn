# HTML Visual System for Interactive Teaching Aids

Single-file, zero-dependency HTML teaching aids for `zsh-learn`. Built from the visual synthesis of **samwho.dev** (calm narrative clarity + inline playable simulations) and **nicobailon/visual-explainer** (crisp structural navigation + dotted instrument stages), hardened against both Gen-1 and Gen-2 AI design clichés.

## 1. Non-Prose Necessity Gate

Generate an HTML file in `aids/` **only** when the concept clears at least one of these four thresholds:

1. **Dynamic Mechanism Simulation:** Moving a slider, toggling a state, or stepping through time visibly reveals a causal law static text cannot convey (e.g., J-Cut/L-Cut dual-track offset, Flexbox axes, event loop queues).
2. **AI-Slop-vs-Brain-API Workbench:** Clicking High-Leverage Terminology toggles live-rewrites a vague prompt and highlights how AI output changes.
3. **Multi-Step Visual State Machine:** A flow of 3–6 states where highlighting active nodes/edges clarifies sequence and causality.
4. **High-Density Lookup Reference Sheet:** A printable matrix of terms, `_Avoid_` aliases, trade-offs, and decision rules meant for repeated review.

If plain Markdown dialogue already explains the concept cleanly, **do not generate HTML**.

## 2. Cognitive-Shape Layout Router (Two Coexisting Layouts)

Both layouts share one unified token system. Pick the layout that matches the lesson's dominant cognitive load:

| Layout | Template | When to Choose | Structural Signature |
|---|---|---|---|
| **`Essay Flow`** | [`templates/aid-essay-flow.html`](../templates/aid-essay-flow.html) | **Narrative & mental-model derivation lead** (deep conceptual essays where prose builds intuition and 1–2 inline simulations sit directly between paragraphs). | Single 660px reading column, zero top-bar chrome, floating margin sidenotes on wide screens (`>=1080px`), inline playable canvases. |
| **`Split Lab`** | [`templates/aid-split-lab.html`](../templates/aid-split-lab.html) | **Hands-on interaction, comparison, or lookup leads** (parameter labs, AI-Slop-vs-Brain-API prompt benches, multi-concept side-by-side drills). | Sticky 42%/58% two-pane workbench on desktop (`>=960px`): clickable chapter guide on the left, persistent tabbed interactive lab on the right (zero scroll-back). |

## 3. Unified Design Tokens

Keep every generated HTML aid visually cohesive by locking colors, typography, and motion to this exact token sheet:

### Color Palette (Light-First Paper White + Okabe-Ito Colorblind-Safe Accents)
- **Neutrals:** `--bg: #ffffff`, `--bg-subtle: #f7f7f5`, `--bg-stage: #fafaf8`, `--ink: #171715`, `--ink-secondary: #52524c`, `--ink-muted: #76766e`, `--border: #e5e5df`, `--border-strong: #c8c8be`.
- **Functional Accents (Okabe-Ito, >= 4.6:1 contrast paired with tinted surfaces):**
  - Primary / Visual / Term: `--blue: #0072b2` (`--blue-bg: #eef6fb`)
  - Secondary / Audio / Valid: `--green: #008a64` (`--green-bg: #edf8f4`)
  - Highlight / Overlap / Caution: `--orange: #c97a00` (`--orange-bg: #fdf6e9`)
  - Friction / Hard-Cut / AI Slop: `--red: #c44900` (`--red-bg: #fdf1ec`)
- Keep semantic red/green strictly separate from decorative chrome so color always encodes meaning.
- Optional light/dark toggle is welcome on `Essay Flow`; always default to **light mode** for long-form legibility and print fidelity.

### Zero-Dependency Typography & Motion
- **Display headings (`Essay Flow`):** `"Songti SC", "STSong", "Noto Serif CJK SC", "Iowan Old Style", Georgia, serif`
- **Body & UI (`Essay Flow` & `Split Lab`):** `"PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`
- **Labels, telemetry, code, numbers:** `ui-monospace, "SF Mono", Menlo, Consolas, monospace` with `font-variant-numeric: tabular-nums` on every metric, timestamp, or aligned column.
- **Tactile Motion (Emil Kowalski / samwho curve):** `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)`, button press `120ms` (`scale(0.97)`), state swap `160–180ms`. Never use `ease-in` on UI transitions; honor `@media (prefers-reduced-motion: reduce)`.

## 4. Anti-Slop Ban List (Gen-1 & Gen-2 Clichés)

Never ship any of these default LLM patterns:

- **Gen-1 AI Slop:** Dark-mode neon purple-to-blue gradients, glowing drop shadows, nested card-in-card Bento grids, thick colored left stripes (`border-l-4`) on every box, centered body paragraphs, Emoji icons prefixed to headings (`🚀`, `📊`), default Chart.js rainbow palettes.
- **Gen-2 AI Slop:** Reflexive warm-beige `#F4F1EA` background + oversized serif + terracotta orange combo (now an overused LLM default), decorative hero banners that delay the actual content.
- **Dependency Bloat:** Never load Google Fonts, CDN Tailwind, React, or external chart scripts. Every file must open offline in any browser with zero network requests.

## 5. Interactive Engineering & Verification Checklist

Before presenting any generated `.html` file to the learner, verify:

1. **Preserve active controls during interaction:** Never replace an `<input type="range">` element via parent `innerHTML` inside its `input` handler — update only target SVG/readout nodes so slider dragging stays 60fps smooth.
2. **SVG marker fidelity:** Use explicit colored `<marker>` definitions (e.g., `#arrow-muted`, `#arrow-active`) rather than `fill="currentColor"` inside `<defs>` so arrows match edge strokes across Safari and Chrome.
3. **Clean print CSS:** Include `@media print` hiding interactive toolbars while keeping diagrams, contrasts, and reference tables crisp on white paper.
4. **Syntax verification:** When a shell is available, verify inline `<script>` syntax with `node --check` (or equivalent) before handing the file path to the user.
