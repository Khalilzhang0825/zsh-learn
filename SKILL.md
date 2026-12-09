---
name: zsh-learn
description: Visual-first picture-book collaborative learning skill that turns everyday curiosity, health, practical troubleshooting, engineering, or craft questions into one focused Visual Plate (anatomy, 3–4 panel progression, right-vs-wrong contrast, or everyday analogy) via native host image models (Google Antigravity or OpenAI Codex, with clean ASCII/Mermaid fallback on text-only hosts), concise Dual-Track explanations, curiosity-driven multi-turn Visual Threads, zero-workspace/zero-repo-pollution flow, and illustrated Convergence Capture into your personal Knowledge Sink.
---

# zsh-learn

Turn any learning question into a lightweight, curiosity-driven **Visual Thread**: deliver **one focused `Visual Plate`** via the active host's native image model (or crisp text + ASCII/Mermaid fallback), pair it with a concise native-language breakdown adapted via **Dual-Track Learning**, keep routine learning **strictly zero-workspace and zero-repo-pollution**, and distill illustrated **Knowledge Assets** into the learner's **Knowledge Sink** on convergence.

## Core Invariants

1. **Visual-First Picture-Book Cadence & Zero-Image Restraint:** Draw **one** focused **Visual Plate** when spatial structure, causal sequence, right-vs-wrong contrast, or physical analogy accelerates understanding—never a heavy HTML page or cluttered poster. Route purely syntactic, numeric, CLI-flag, simple follow-up, or explicit text-only questions directly to zero-image **Quick Mode**.
2. **Native-Language & Dual-Track Parity:** Follow these English instructions internally; author every **Visual Plate** label (4–8 short verbatim-quoted labels), chat explanation, control-plane prompt, and **Knowledge Asset** strictly in the learner's native language. Omit AI-prompting jargon on `track: general`; activate **High-Leverage Terminology** and AI-steering contrasts on `track: professional` (build / debug / design / steer AI), with seamless mid-thread escalation.
3. **Zero-Workspace & Zero-Repo-Pollution (`[INV-NO-POLLUTION]`):** Routine learning writes **zero** local workspace files, zero draft files, and zero files inside active Git repositories. Generated images stay in the host's native artifact/generated directory until explicitly curated into the **Knowledge Sink** (configured outside active repos in `~/.config/zsh-learn/config.json`, defaulting to `~/zsh-learn-kb/`). If a sandbox blocks writes outside the current repo during filing, present the 1-line binary fallback choice (isolated `./.learn/kb/` + `.gitignore` reminder vs. text-only summary).
4. **Pre-Draw Source Honesty, Sanitization & Non-Destructive Privacy:** Verify authoritative primary sources online *before* drawing medical/safety, version-sensitive API, or policy topics (or state offline boundaries upfront) and add a 1-line non-diagnostic disclaimer on medical/safety topics. Strip credentials, tokens, and PII before sending *any* visual brief (even in `private` mode) and abstract internal repo/company/service names in active work repos unless explicitly kept. Enforce `[INV-NO-PUBLIC-LEAK]`, `[INV-NON-DESTRUCTIVE-MERGE]`, and `[INV-NO-FABRICATED-WHY]` across all **Knowledge Sink** filings, and honor per-session `private` opt-out (`这次不入库` / `private`) by suppressing capture cues and all sink writes.

## Disclosed References (Load Strictly on Trigger)

- [references/visual-renderer.md](references/visual-renderer.md) — **Load before generating or editing any `Visual Plate`.** Cross-host **Visual Renderer Adapter** (Antigravity `image-generator`, Codex `image_gen.imagegen`, text-only raster-MCP / ASCII+Mermaid fallback), 4 cognitive diagram types, 4–8 verbatim native label hygiene, medical abstract schematic framing, **Pre-Draw Brief Sanitization**, and 3-way follow-up routing.
- [references/pedagogy-engine.md](references/pedagogy-engine.md) — **Load for Turn-1 routing, track classification, safety gates, or `Circuit Breakers`.** **Turn-1 Visual Worthiness Gate**, **Dual-Track Learning** (`track: general` vs. `track: professional` + mid-thread escalation), **Pre-Draw Primary Source Honesty**, medical disclaimer, and natural-language **Circuit Breakers**.
- [references/output-and-style.md](references/output-and-style.md) — **Load for every learner-facing reply.** Native-language parity, four v2 **Turn Rhythm** modes (`visual_general`, `visual_pro`, `quick`, `circuit_breaker`), prose-only budgets, bounded control-plane prompts, and anti-**AI Slop** replacements.
- [references/knowledge-capture.md](references/knowledge-capture.md) — **Load on first-run `Sink Binding`, natural-language rebinding, `private` opt-out, `Convergence Capture`, or on-demand `playbook` extraction.** Canonical `Knowledge Asset` protocol, de-AI pass, optional locked `sepia-write`, and offline Seam 2 verification (`scripts/check_knowledge_asset.py` & `scripts/sink_preflight.py`).
- [references/sink-local-markdown.md](references/sink-local-markdown.md) — **Load when filing to `local-markdown` (`~/zsh-learn-kb/`), an `obsidian` vault, or writing a `sync_status: pending` local fallback.** Structure-aware non-destructive merge and curated image storage.
- [references/sink-feishu-lark-cli.md](references/sink-feishu-lark-cli.md) — **Load when binding/filing to Feishu Wiki (`lark-cli --as user`), running Feishu preflight, showing the setup checklist, or executing Pending-Sync Flush.** Visibility-aware Dry-Run confirmation (`[INV-NO-PUBLIC-LEAK]`), non-destructive `docx` writes (`[INV-NON-DESTRUCTIVE-MERGE]`), and strict write allowlist.

## Execution Loop

### Step 0 — One-Time First-Run `Sink Binding` (Non-Trapping)
- Probe `~/.config/zsh-learn/config.json` read-only first (then `./.learn/config.json` fallback). If a config already exists, **skip Step 0 completely** and proceed directly to Step 1.
- Only when **no config exists**, load [references/knowledge-capture.md](references/knowledge-capture.md) and output **only** one compact ≤4-line binding choice (Feishu Wiki / Obsidian or local Markdown / skip for default `~/zsh-learn-kb/`). After the learner replies, persist the binding outside active repos and **immediately resume** Step 1–3 for their original question. If the learner ignores the prompt and asks a question, silently default to `local-markdown` (`~/zsh-learn-kb/`) and answer immediately without nagging.
- Honor natural-language rebinding (`切换知识库` / `rebind sink`) or per-session `private` opt-out (`这次不入库` / `private`) at any turn.

### Step 1 — Gate Visual Worthiness, Classify Track & Run Pre-Draw Checks
Load [references/pedagogy-engine.md](references/pedagogy-engine.md) and evaluate three checks in order:
1. **Visual Worthiness / Follow-Up Gate:** Route purely syntactic, numeric, CLI-flag, explicit text-only Turn-1 prompts, simple factual follow-ups, or fast **Circuit Breakers** straight to zero-image `Quick Mode` or `circuit_breaker` mode (skip Step 2; reply directly via Step 3).
2. **Dual-Track Classification:** Route everyday curiosity/practical questions to `track: general` and build/debug/design/AI-steering questions to `track: professional` (escalating smoothly from `general` → `professional` mid-thread whenever the learner pivots to building or steering AI).
3. **Pre-Draw Source Honesty & Brief Sanitization:** Verify authoritative primary sources online *before* drawing medical/safety, version-sensitive API, or policy topics (or state offline boundaries). Strip credentials/tokens/PII and abstract internal work-repo names before building any visual brief.

### Step 2 — Render One `Visual Plate` via `Visual Renderer Adapter`
Load [references/visual-renderer.md](references/visual-renderer.md):
1. Select the single best cognitive diagram type (**Anatomy / Cross-Section**, **3–4 Panel Progression**, **Right-vs-Wrong Contrast `❌ vs ✅`**, or **Everyday Analogy**) and draft a clean light-canvas brief with **4–8 short verbatim-quoted native labels** (using abstract textbook schematic framing for medical/biological subjects).
2. Dispatch via the active host (**Antigravity** `image-generator` subagent → trust native 3-attempt check on routine topics, inspect polarity/landmarks on safety-critical topics, embed artifact path visibly; **Codex** `image_gen.imagegen` → static default or on-demand 2–16 frame `gif`, inspect via `view_image`, retry at most once and halt/fallback if factual/polarity inversion persists, never emit duplicate links; **Text-Only Host** → raster image-gen MCP only, else concise ASCII/Mermaid + 1-line native-host note).
3. On follow-ups requesting zoom, correction, or overlay, edit the previous plate in place via the active subagent or prior image reference (Codex: local path or conversation ref, never both) rather than redrawing from scratch.

### Step 3 — Deliver Concise `Turn Rhythm`
Load [references/output-and-style.md](references/output-and-style.md) and deliver the matched reply mode (`visual_general`, `visual_pro`, `quick`, or `circuit_breaker`) in the learner's native language with anti-**AI Slop** practitioner voice:
- Visual turns pair the **1 `Visual Plate`** with a concise mechanism + pitfalls breakdown (+ **High-Leverage Terminology** / `❌/✅` AI-steering contrast on `track: professional`), **2 natural curiosity follow-up hooks**, a 1-line non-diagnostic disclaimer on medical/safety topics, and an unobtrusive **1-line capture cue** (omitted in `private` mode).

### Step 4 — Proactive `Convergence Capture` & Illustrated Filing
On wrap-up cues, explicit save requests (`入库` / `save this`), or on-demand `playbook` extraction (skipped when `private` is active, or in zero-image `Quick Mode` without an explicit save request):
1. Load [references/knowledge-capture.md](references/knowledge-capture.md) and distill a `concept` or confirmed `playbook` **Knowledge Asset** (curating 1–2 `Visual Plates` when available; executing an in-chat propose-then-stop turn for any `*inferred*` playbook rationale per `[INV-NO-FABRICATED-WHY]`).
2. Verify offline with `python3 scripts/check_knowledge_asset.py <asset.md> [--previous <before.md>] --target <local|cloud>` until exit `0`.
3. File via [references/sink-local-markdown.md](references/sink-local-markdown.md) (direct write + 1-line receipt on safe local sinks) or [references/sink-feishu-lark-cli.md](references/sink-feishu-lark-cli.md) (visibility-aware Dry-Run confirmation preview, non-destructive `docx` writes, or local `sync_status: pending` fallback when unready).
