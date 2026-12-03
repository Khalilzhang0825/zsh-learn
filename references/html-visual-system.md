# HTML Visual System Protocol

Single source of truth for **Interactive Teaching Aid** restraint, unified light-first WCAG AA visual tokens, anti-**AI Slop** visual craft, **`Essay Flow`** architecture, and **Seam 2** engineering hygiene.

---

## 1. Non-Prose Necessity Gate (Restraint First)

Dialogue is the primary teaching channel. Generate a single-file HTML **Interactive Teaching Aid** *only* when static prose genuinely falls short and the concept clears at least one of these **4 triggers**:

1. **Dynamic Parameter Simulation** — manipulating a continuous or discrete variable reveals cause-and-effect immediately (e.g., audio/video `J-Cut`/`L-Cut` offset timeline, flexbox alignment, interest/drawdown curves).
2. **Interactive AI Slop vs. High-Leverage Terminology Workbench** — toggling precision terms dynamically contrasts vague prompts against concrete mechanism-backed prompts.
3. **Multi-Step Visual State Machine / Topology** — spatial transitions, request lifecycles, or architectural data flows lose clarity in linear bullet lists.
4. **Dense Printable Reference / Lookup Sheet** — a multi-attribute comparison matrix the learner will keep open or print during real work.

### Restraint Rule (Skip HTML by Default)
When concise prose, a `❌/✅` contrast, and a static code or request example explain the mechanism completely (for example, defining API `Idempotency` or explaining a single ratio), **generate zero HTML**. Never wrap ordinary explanations in decorative HTML cards.

### Native-Language Rendering
Set `<html lang="...">` to the learner's native language and write every heading, sidenote, diagram label, control caption, and rewrite example natively with zero cross-language bleed (retaining exact technical terms like `J-Cut` or `Idempotency` only where practitioners naturally keep them).

---

## 2. Unified Light-First WCAG AA Token Contract

Both **`Essay Flow`** and **`Split Lab`** share one zero-dependency, offline-openable design token contract.

- **Light-First Stability:** Always render paper-white light mode (`--bg: #ffffff`) by default so contrast and printability stay deterministic. Never auto-invert via `@media (prefers-color-scheme: dark)`. If a learner explicitly asks for dark mode, gate it exclusively behind an explicit in-page button toggling `html[data-theme="dark"]`.
- **Verified Contrast:** Paired text tokens meet WCAG 2.1 AA **`>= 4.6:1`** on their paired light surfaces; diagram strokes and highlights meet **`>= 3.0:1`**.
- **Latin-First Bilingual Font Stacks:** Always list Latin serif/sans fonts *before* CJK fallbacks so English terms, numbers, and punctuation inside bilingual aids render crisply without ugly CJK fallback metrics.

```css
:root {
  --bg: #ffffff;          --bg-subtle: #f7f7f5;  --bg-stage: #fafaf8;
  --ink: #171715;         --ink-secondary: #4e4e48; --ink-muted: #64645c;
  --border: #e5e5df;      --border-strong: #c8c8be;
  /* Okabe-Ito colorblind-safe accents: text >= 4.6:1 on paired surfaces; strokes >= 3.0:1 */
  --blue: #006ba6;        --blue-bg: #eef6fb;    /* primary / visual / term */
  --green: #007554;       --green-bg: #edf8f4;   /* secondary / valid / audio */
  --orange: #945700;      --orange-bg: #fdf6e9;  --orange-stroke: #c97a00; /* highlight / overlap */
  --red: #b84200;         --red-bg: #fdf1ec;     /* friction / AI slop */
  --serif: "Iowan Old Style", Georgia, "Songti SC", "STSong", "Noto Serif CJK SC", serif;
  --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
  --mono: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);    /* press 120ms, state 160-180ms */
}
```

### Numeric Alignment, Motion & Print Contract
- **`tabular-nums`:** Apply `font-variant-numeric: tabular-nums;` on slider readouts, timecodes, metric badges, section numbers, and data tables so values never jitter while dragging.
- **Reduced Motion:** Keep transitions tactile (`120ms` press, `160–180ms` state via `var(--ease-out)`) and disable them under `@media (prefers-reduced-motion: reduce)`.
- **`@media print`:** Always include a print block that hides interactive chrome (`.controls`, `.chip-bar`, tabbars, buttons → `display: none !important;`), sets `body { background: #ffffff; color: #000000; }`, strips decorative background grids (`background-image: none;`), and puts `break-inside: avoid;` on simulation stages and comparison panels.

---

## 3. Anti-AI-Slop Visual Craft (Positive Targets & Explicit Bans)

Design like an editorial technical explainer (calm paper-white typography, hairline borders, high-signal diagrams) rather than a SaaS landing page.

| Visual Target (Do This) | Banned Anti-Pattern (Never Ship) |
| :--- | :--- |
| Crisp paper-white (`#ffffff`) and stone neutrals (`#f7f7f5`, `#fafaf8`) with Okabe-Ito functional accents | **Gen-1 Clichés:** Dark purple-blue gradients (`#6366f1`, `#7c3aed`, `#1e1b4b`), neon glows, nested Bento card grids, excessive `border-l-4` accent bars (`>=3` cards), centered body copy, decorative heading emojis |
| Purposeful `#ffffff` editorial paper ground with verified ink hierarchy | **Gen-2 Clichés:** Reflexive `#F4F1EA` warm-beige + serif + terracotta defaults |
| Deterministic light-first palette (`html[data-theme="dark"]` button only if explicitly requested) | Automatic `@media (prefers-color-scheme: dark)` inversion |
| Self-contained inline CSS/SVG/JS using system font stacks | External CDNs, Google Fonts, `@import` URLs, external `<script src>` / `<link href>`, third-party chart or icon libraries |

---

## 4. `Essay Flow` Layout Specification

Use **`Essay Flow`** when step-by-step narrative derivation and mental-model prose carry the primary load, supported by inline playable simulations. Start from [templates/aid-essay-flow.html](../templates/aid-essay-flow.html) (`<html data-layout="essay-flow">`).

- **Zero Top-Bar Chrome:** Open directly with a subtle monospace kicker, editorial serif `<h1>`, and concise intuition lead—no navbar, hero banner, or floating badges.
- **660px Reading Measure:** Wrap the document in `.wrap { max-width: 1040px; margin: 0 auto; }` and anchor the prose column at `.col { max-width: 660px; margin: 0 auto; position: relative; }`.
- **Floating Margin Sidenotes (`>= 1080px`):** Below `1080px`, render `.sidenote` inline with a subtle `border-left: 2px solid var(--border)`. At `@media (min-width: 1080px)`, shift `.col { margin: 0 0 0 80px; }` and float `.sidenote` cleanly into the right margin (`position: absolute; left: calc(100% + 44px); width: 240px; border-left: 1px solid var(--border);`).
- **Inline Playable Simulation (`.inline-sim`):** Bleed slightly wider than the prose column (`margin: 2rem -1rem 2.2rem;` → `margin: 2rem -2rem 2.2rem; border-radius: 6px;` at `@media (min-width: 720px)`) on `var(--bg-stage)` with preset pills, a non-destructive range slider, and a live caption.
- **Inline Terminology Rewrite Box (`.rewrite-box`):** Pair selectable **High-Leverage Terminology** chips with a 2-column `.diff-row` (`@media (min-width: 640px) { grid-template-columns: 1fr 1fr; }`) contrasting vague **AI Slop** prompts against precision AI-steering prompts.

---

## 5. Interactive Engineering Hygiene & Seam 2 Gate

Every generated HTML aid must satisfy these engineering invariants before returning the path to the learner:

1. **Zero External URLs:** Zero `http://`, `https://`, or `//` URLs in `<script src>`, `<link href>`, `@import`, or CSS `url(...)`. Every aid opens cleanly via `file://` completely offline.
2. **Non-Destructive Range Slider Updates (60fps, Zero Focus Loss):** Mount `<input type="range">` once in the DOM. Inside its `input` listener, update *only* targeted child nodes (`el.setAttribute(...)`, `readout.textContent = ...`, sibling SVG container updates). Never call `innerHTML` or `outerHTML` on `document.body` or any ancestor containing the `<input type="range">`.
3. **Explicit Colored SVG `<marker>` IDs:** Inside `<defs>`, define dedicated markers bound to explicit color tokens (e.g., `<marker id="arrow-blue">...fill="var(--blue)"</marker>`). Never use `fill="currentColor"` or `stroke="currentColor"` inside `<defs>` or `<marker>`.
4. **Static DOM ID Integrity & Clean JS:** Every literal `getElementById('x')` or `querySelector('#x')` in inline `<script>` must match an existing `id="x"` in the HTML, and all inline JavaScript must parse cleanly under `node --check`.
5. **Mandatory Verification Gate:** Run the zero-dependency **Seam 2** checker before finishing:
   ```bash
   python3 scripts/check_html_aid.py <path-to-aid.html> --layout essay-flow
   ```
   **Done when:** The checker exits `0` (`PASS`) across all 7 contract areas.

---

<!-- EXTENSION-TICKET-06: Ticket 06 appends §6 Split Lab Layout Specification, Cognitive-Shape Router (Essay Flow vs. Split Lab), In-Place HTML Iteration (aids/<slug>.html + LEARN.md Aids Index), and Quick Mode x HTML 1-line Ask-Before-Write Gate here. -->
