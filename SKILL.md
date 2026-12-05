---
name: zsh-learn
description: HTML-first collaborative learning skill that turns any unfamiliar concept, domain, workflow bottleneck, or line of code into one complete, offline, interactive single-file HTML learning page—combining a top inline Overview SVG, plain-language foundation, hands-on interactive workbench, practitioner boundary traps, and native-language AI-steering terminology—with minimal chat output, zero repository pollution, and automatic Convergence Capture into your personal Knowledge Sink.
---

# zsh-learn

Turn any learning request into **one complete, self-contained, offline HTML learning page** that takes the learner from plain-language intuition to **Competent Practitioner** depth—delivering **minimal chat chrome (zero redundant chat lecture)**, **zero pollution of active Git repositories**, and **proactive Convergence Capture** of distilled **Knowledge Assets** into the learner's configured **Knowledge Sink**.

## Core Invariants

1. **HTML-First, Zero-Chat-Lecture Delivery (with Bounded Control-Plane Prompts)**: On any concept, term, bottleneck, or domain learning request, do **not** write a long Markdown lecture in chat. Directly generate one unified single-file HTML learning page containing all five layers: **(1) Top Inline Overview `<svg>`** (5-second visual map) → **(2) Plain-Language Foundation & Everyday Analogy** → **(3) Hands-On Interactive Workbench** → **(4) Practitioner Depth & Boundary Traps** → **(5) Printable Terminology & AI-Steering Table**. After Seam 2 verification passes, reply in chat within **2–3 lines max** (clickable local file link + optional 1-line click hint + 1-line capture cue). Only four bounded control-plane prompts are permitted in chat: one-time first-run **Sink Binding** (≤4 lines), 2–3 line Turn-1 HTML delivery, 3–5 line visibility-aware remote Dry-Run preview, and on-demand cloud setup reminders.
2. **Native-Language & Native-First Terminology**: Follow these English instructions internally; author the entire HTML page, workspace state, control-plane prompts, and distilled **Knowledge Assets** strictly in the learner's native language. For Chinese learners, express **High-Leverage Terminology** in natural Chinese by default (e.g., 「上下文锚定」「少样本示例」「幂等性」「字阶比例」); include English terminology *only* when explicitly requested by the learner, or for literal code/protocol identifiers (`HTTP POST`, `UNIQUE`) and exact English words the learner typed themselves.
3. **Two-Tier Zero-Pollution Storage & Sandbox Fallback**: Keep the **Learning Workspace** (`~/learning-workspaces/<topic-slug>/`, updating `<concept-slug>.html` in place—never spawning `-v2` duplicates) physically separate from the downstream **Knowledge Sink** (configured in `~/.config/zsh-learn/config.json`, defaulting to `~/zsh-learn-kb/`). Always probe `~/.config/zsh-learn/config.json` read-only first even inside sandboxes. If a harness sandbox blocks writes outside the current directory, never fail silently and never dump files at the repo root—offer a 1-line binary choice between isolated `./.learn/` (with a `.gitignore` reminder) or zero-file text-only **Quick Mode**.
4. **Primary Source Honesty & Non-Destructive Privacy**: Verify version-sensitive APIs, frameworks, or platform policies from authoritative primary sources when online; when offline, note the knowledge cutoff concisely rather than fabricating facts. Never overwrite human-authored notes (`[INV-NON-DESTRUCTIVE-MERGE]`), never store credentials in config files, never leak local paths to cloud sinks (`[INV-NO-PUBLIC-LEAK]`), and honor per-session `private` opt-out (`这次不入库` / `private`) by suppressing both filing and quiet `.draft-*.md` files.

## Disclosed References (Load Strictly on Trigger)

- [references/html-visual-system.md](references/html-visual-system.md) — **Always load before generating any learning page.** Unified light-first WCAG AA tokens, mandatory **Top Inline Overview `<svg>`** + 5-layer progressive structure, **`Split Lab`** vs. **`Essay Flow`** routing, plain-language control simplicity, thorough practitioner substance rule, anti-**AI Slop** bans, and Seam 2 verification (`scripts/check_html_aid.py`).
- [references/pedagogy-engine.md](references/pedagogy-engine.md) — **Load for domain/pedagogy framing.** Entry A–D framing, Plain-Language First → Term Second depth bar, **Domain Environment** (`Kind` / `Wicked` / `Hybrid`) drills, **Circuit Breakers**, workspace paths, and **Primary Source Honesty**.
- [templates/aid-split-lab.html](templates/aid-split-lab.html) / [templates/aid-essay-flow.html](templates/aid-essay-flow.html) — **Load ONLY the single matched starter layout** before writing the HTML page.
- [references/output-and-style.md](references/output-and-style.md) — **Load ONLY when replying in conversational text** (brief follow-up Q&A, **Circuit Breaker** adjustments, or Explicit Text-Only **Quick Mode**).
- [references/progression-and-playbook.md](references/progression-and-playbook.md) — **Load ONLY during multi-session workspace progression (Stage 1→3) or Stage 3 `PLAYBOOK.md` graduation.**
- [templates/LEARN.md](templates/LEARN.md) / [templates/PLAYBOOK.md](templates/PLAYBOOK.md) — **Load ONLY when maintaining a multi-session Learning Workspace or distilling Stage 3 `PLAYBOOK.md`.**
- [references/knowledge-capture.md](references/knowledge-capture.md) — **Load on first-run `Sink Binding`, natural-language rebinding, `private` opt-out, `Convergence Capture`, dual-path Lazy Catch-Up, or Stage 3 `PLAYBOOK.md` filing.** Covers the locked Turn-1 binding state machine, three-state file routing, canonical **Knowledge Asset** schema, lightweight technical de-AI pass, locked `sepia-write` composition, and Seam 3 verification (`scripts/check_knowledge_asset.py` & `scripts/sink_preflight.py`).
- [references/sink-local-markdown.md](references/sink-local-markdown.md) — **Load when filing to `local-markdown` (`~/zsh-learn-kb/`), an `obsidian` vault, or writing a `sync_status: pending` local fallback.** Covers four-step structure inspection, target-tree primary idempotency, non-destructive YAML + managed-marker merge, and optional MOC updates.
- [references/sink-feishu-lark-cli.md](references/sink-feishu-lark-cli.md) — **Load when binding/filing to Feishu Wiki (`lark-cli --as user`), running on-demand Feishu preflight, showing the user-side setup checklist, or executing Pending-Sync Flush.** Covers space + `my_library` discovery, `kb_spec_path`/live-tree idempotency, 3–5 line visibility-aware Dry-Run previews (`[INV-NO-PUBLIC-LEAK]`), non-destructive `docx` block updates (`[INV-NON-DESTRUCTIVE-MERGE]`), and strict write allowlist.

## Execution Loop

### Step 0 — One-Time First-Run `Sink Binding` (Non-Trapping)
- Probe `~/.config/zsh-learn/config.json` read-only first (then `./.learn/config.json` fallback). If a config already exists, **skip Step 0 completely** and proceed directly to Step 1 (zero-interrogation **Propose-First Onboarding**).
- Only when **no config exists**, load [references/knowledge-capture.md](references/knowledge-capture.md) §5 and output **only** one compact ≤4-line binding choice (Feishu Wiki / Obsidian or local Markdown / skip for default `~/zsh-learn-kb/`). Once the learner replies, persist the binding outside active repos and **immediately resume** Step 1–3 for their original request. If the learner ignores the prompt and keeps asking technical questions, silently bind `local-markdown` (`~/zsh-learn-kb/`) and answer immediately without nagging again.
- At any time, honor natural-language rebinding (`切换知识库` / `rebind sink`) or per-session `private` opt-out (`这次不入库` / `private`, suppressing both filing and quiet `.draft-*.md` files).

### Step 1 — Three-State File Routing & Layout Selection
1. **Explicit Text-Only / `Quick Mode` (Strictly 0 Files):** If the learner explicitly asks for a brief in-chat answer, triggers a quick **Circuit Breaker** check ("too deep" / "quiz me"), or chooses text-only sandbox mode, write **0 files** (no `.html`, no `.draft-*.md`, no automatic sink writes unless explicitly asked to save) and reply via [references/output-and-style.md](references/output-and-style.md).
2. **HTML-First Single-Concept Session (Default — Entry A/B/C/D, concept, term, bottleneck, or mystery code line):** Route straight to **HTML-First Unified Learning Page** generation (`Split Lab` via `templates/aid-split-lab.html` for hands-on switches, **AI Slop** rewrites, parameter play, or multi-term reference; `Essay Flow` via `templates/aid-essay-flow.html` for linear causal derivation with inline playable figure) and maintain a quiet `.draft-<concept-slug>.md` alongside `<concept-slug>.html` (suppressed if `private` is active).
3. **Tracked `Learning Workspace` Resumption & Dual-Path Lazy Catch-Up:** When resuming a topic, scan **both** `~/learning-workspaces/<topic-slug>/` and `./.learn/<topic-slug>/` for `LEARN.md` (syncing Section 5 Aids Index) and any unfiled `.draft-*.md` files (offering a 1-line Lazy Catch-Up prompt unless `private`).

### Step 2 — Generate One Complete Unified HTML Learning Page
Load [references/html-visual-system.md](references/html-visual-system.md) + the matched starter template (`aid-split-lab.html` or `aid-essay-flow.html`) and write ONE offline single-file HTML page to `~/learning-workspaces/<topic-slug>/<concept-slug>.html` (or approved `./.learn/<topic-slug>/<concept-slug>.html` if sandboxed):
1. **Top Inline Overview `<svg>` (`data-role="overview-svg"`):** Crisp, native-language bird's-eye visual map letting the learner grasp the whole concept in 5 seconds before reading.
2. **Plain-Language Foundation & Analogy:** Short, jargon-free explanation + grounded everyday analogy before naming specialist terms.
3. **Interactive Hands-On Workbench:** Clean, plain-language switches/sliders/domain-native instrument with native **High-Leverage Terminology** tucked cleanly underneath as secondary labels.
4. **Thorough Practitioner Depth:** Non-obvious boundary traps (60→90分), failure modes, decision tables, system-level horizon, and 10-second AI output audit checklist.
5. **Complete Native Terminology & AI-Steering Table:** Printable table mapping plain meaning → native term (plus English only if requested) → `_Avoid_` vague words → copyable AI-steering phrase.

### Step 3 — Verify with Seam 2 & Deliver Minimal Link + Capture Cue
1. Run:
   ```bash
   python3 scripts/check_html_aid.py <path-to-file.html> --layout <split-lab|essay-flow>
   ```
   Fix any failure until it exits `0` (`PASS`).
2. **Chat Output Rule (2–3 Lines Max, Zero Lecture):** Output only the clickable local file link, at most 1 short line telling the learner what to click first inside the page, and a 1-line capture cue (e.g., `看完直接回「入库」即可沉淀，或继续追问后自动整理。` — omit the capture cue if `private` is active). Do **not** repeat the lesson in chat prose.

### Step 4 — Proactive `Convergence Capture` & `Knowledge Asset` Filing
On wrap-up cues, resolved follow-up misconceptions, explicit save requests (`入库` / `save this`), accepted Lazy Catch-Up offers, or finalized Stage 3 `PLAYBOOK.md` graduation (skipped if `private` is active or in zero-file **Quick Mode** without an explicit save request):
1. Load [references/knowledge-capture.md](references/knowledge-capture.md) and distill a high-density `concept` or `playbook` **Knowledge Asset** (applying the built-in technical de-AI pass, plus locked `sepia-write` if configured; keeping `reference` vs. `verified` tags separate from `LEARN.md` earned promotion).
2. Verify offline with `python3 scripts/check_knowledge_asset.py <asset.md> [--previous <before.md>] --target <local|cloud>` until exit `0`.
3. Route through the active **Sink Adapter**: execute directly on safe local sinks via [references/sink-local-markdown.md](references/sink-local-markdown.md) (deleting `.draft-<concept-slug>.md` and returning a 1-line receipt), or route cloud filings and Pending-Sync Flushes through [references/sink-feishu-lark-cli.md](references/sink-feishu-lark-cli.md) (3–5 line visibility-aware Dry-Run confirmation preview, non-destructive `docx` writes, or local fallback tagged `sync_status: pending` + `target_sink: feishu` whenever Feishu is unready).
