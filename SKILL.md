---
name: zsh-learn
description: HTML-first collaborative learning skill that turns any unfamiliar concept, domain, workflow bottleneck, or line of code into one complete, offline, interactive single-file HTML learning page—combining a top inline Overview SVG, plain-language foundation, hands-on interactive workbench, practitioner boundary traps, and native-language AI-steering terminology—with minimal chat output and zero repository pollution.
---

# zsh-learn

Turn any learning request into **one complete, self-contained, offline HTML learning page** that takes the learner from plain-language intuition to **Competent Practitioner** depth—delivering **only the clickable file link in chat (zero redundant chat lecture)** and **zero pollution of active Git repositories**.

## Core Invariants

1. **HTML-First, Zero-Chat-Lecture Delivery**: On any concept, term, bottleneck, or domain learning request, do **not** write a long Markdown lecture in chat. Directly generate one unified single-file HTML learning page containing all five layers: **(1) Top Inline Overview `<svg>`** (5-second visual map) → **(2) Plain-Language Foundation & Everyday Analogy** → **(3) Hands-On Interactive Workbench** → **(4) Practitioner Depth & Boundary Traps** → **(5) Printable Terminology & AI-Steering Table**. After Seam 2 verification passes, reply in chat with **only the clickable local file link (1–2 lines max)**.
2. **Native-Language & Native-First Terminology**: Follow these English instructions internally; author the entire HTML page (title, kicker, overview SVG, chapter tags, plain-language switches, prose, and terminology table) strictly in the learner's native language. For Chinese learners, express **High-Leverage Terminology** in natural Chinese by default (e.g., 「上下文锚定」「少样本示例」「幂等性」「字阶比例」); include English terminology *only* when explicitly requested by the learner, or for literal code/protocol identifiers (`HTTP POST`, `UNIQUE`) and exact English words the learner typed themselves.
3. **Zero-Pollution Out-of-Repo Storage & Sandbox Fallback**: Save generated pages outside the active Git repo at `~/learning-workspaces/<topic-slug>/<concept-slug>.html` (updating in place on follow-up edits—never spawning `-v2` duplicates). If a harness sandbox blocks writes outside the current directory, never fail silently and never dump files at the repo root—offer a 1-line binary choice between isolated `./.learn/<topic-slug>/<concept-slug>.html` (with a `.gitignore` reminder) or returning a compact in-chat response.
4. **Primary Source Honesty**: Verify version-sensitive APIs, frameworks, or platform policies from authoritative primary sources when online; when offline, note the knowledge cutoff concisely inside the page's footer/reference note rather than fabricating facts.

## Disclosed References (Load Strictly on Trigger)

- [references/html-visual-system.md](references/html-visual-system.md) — **Always load before generating any learning page.** Unified light-first WCAG AA tokens, mandatory **Top Inline Overview `<svg>`** + 5-layer progressive structure, **`Split Lab`** vs. **`Essay Flow`** routing, plain-language control simplicity, thorough practitioner substance rule, anti-**AI Slop** bans, and Seam 2 verification (`scripts/check_html_aid.py`).
- [references/pedagogy-engine.md](references/pedagogy-engine.md) — **Load for domain/pedagogy framing.** Entry A–D framing, Plain-Language First → Term Second depth bar, **Domain Environment** (`Kind` / `Wicked` / `Hybrid`) drills, **Circuit Breakers**, workspace paths, and **Primary Source Honesty**.
- [templates/aid-split-lab.html](templates/aid-split-lab.html) / [templates/aid-essay-flow.html](templates/aid-essay-flow.html) — **Load ONLY the single matched starter layout** before writing the HTML page.
- [references/output-and-style.md](references/output-and-style.md) — **Load ONLY when replying in conversational text** (brief follow-up Q&A, **Circuit Breaker** adjustments, or when the learner explicitly asks for text-only chat).
- [references/progression-and-playbook.md](references/progression-and-playbook.md) — **Load ONLY during multi-session workspace progression (Stage 1→3) or Stage 3 `PLAYBOOK.md` graduation.**
- [templates/LEARN.md](templates/LEARN.md) / [templates/PLAYBOOK.md](templates/PLAYBOOK.md) — **Load ONLY when maintaining a multi-session Learning Workspace or distilling Stage 3 `PLAYBOOK.md`.**

## Execution Loop

### Step 1 — Classify Intent & Route Layout
- **Standard Learning Request (default — Entry A/B/C/D, concept, term, domain, or mystery code line):** Route straight to **HTML-First Unified Learning Page** generation:
  - Hands-on switches, **AI Slop** vs. precision prompt rewrites, parameter play, or multi-term reference → **`Split Lab`** (`templates/aid-split-lab.html`).
  - Linear causal storytelling or timeline/mechanism derivation with inline playable figure → **`Essay Flow`** (`templates/aid-essay-flow.html`).
- **Explicit Text-Only / Quick Follow-Up / Circuit Breaker:** If the learner explicitly asks for a brief chat answer (or triggers a **Circuit Breaker** like "too deep" / "quiz me" on an existing page), either update the HTML page in place or reply briefly using [references/output-and-style.md](references/output-and-style.md) Compact Feedback Rhythm.
- **Multi-Session Workspace Resumption:** Only when the learner references continuing a tracked workspace, check both `~/learning-workspaces/<topic-slug>/LEARN.md` and `./.learn/<topic-slug>/LEARN.md` and sync Section 5 (Aids Index).

### Step 2 — Generate One Complete Unified HTML Learning Page
Load [references/html-visual-system.md](references/html-visual-system.md) + the matched starter template (`aid-split-lab.html` or `aid-essay-flow.html`) and write ONE offline single-file HTML page to `~/learning-workspaces/<topic-slug>/<concept-slug>.html` (or approved `./.learn/<topic-slug>/<concept-slug>.html` if sandboxed):
1. **Top Inline Overview `<svg>` (`data-role="overview-svg"`):** Crisp, native-language bird's-eye visual map letting the learner grasp the whole concept in 5 seconds before reading.
2. **Plain-Language Foundation & Analogy:** Short, jargon-free explanation + grounded everyday analogy before naming specialist terms.
3. **Interactive Hands-On Workbench:** Clean, plain-language switches/sliders/domain-native instrument (e.g., live AI output transformation, Web Audio playback, live layout rulers) with native **High-Leverage Terminology** tucked cleanly underneath as secondary labels.
4. **Thorough Practitioner Depth:** Non-obvious boundary traps (60→90分), failure modes, decision tables, system-level horizon, and 10-second AI output audit checklist.
5. **Complete Native Terminology & AI-Steering Table:** Printable table mapping plain meaning → native term (plus English only if requested) → `_Avoid_` vague words → copyable AI-steering phrase.

### Step 3 — Verify with Seam 2 & Deliver Link Only
1. Run:
   ```bash
   python3 scripts/check_html_aid.py <path-to-file.html> --layout <split-lab|essay-flow>
   ```
   Fix any failure until it exits `0` (`PASS`).
2. **Chat Output Rule (Minimal Chrome, Zero Lecture):** Output **only** the clickable local file link (plus at most 1 short line telling the learner what to click first inside the page, or the 1-line sandbox choice if external writes were blocked). Do **not** repeat the lesson in chat prose.
