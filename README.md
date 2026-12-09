# zsh-learn

English · [简体中文](README.zh.md)

A zero-dependency, open-standard Agent Skill that turns any everyday curiosity, health question, practical troubleshooting bottleneck, engineering mechanism, or craft decision into a lightweight, curiosity-driven **Visual Thread**—rendering **one focused `Visual Plate`** directly inside chat through your host agent's native image model (with zero external API keys), pairing it with concise **Dual-Track Learning**, keeping routine learning **strictly zero-workspace and zero-repo-pollution**, and filing illustrated **Knowledge Assets** cleanly into a local Markdown folder, Obsidian vault, or Feishu Wiki.

Instruction rules live in concise English ([SKILL.md](SKILL.md)) for cross-model reliability; every **Visual Plate** label (4–8 short verbatim-quoted labels), chat breakdown, control-plane prompt, and distilled **Knowledge Asset** adapts automatically to the learner's native language with zero cross-language bleed.

---

## Why `zsh-learn` v2 Replaces Heavy HTML Pages with Visual Threads

`zsh-learn` v2 retires heavy, browser-switching HTML pages and persistent multi-file local state in favor of picture-book **Visual Threads** inside chat ([ADR-0006](docs/adr/0006-visual-first-picture-book-learning.md)):

1. **Zero-friction everyday invocation:** Generating multi-hundred-line web pages, running HTML lint loops, switching to a browser, and maintaining local progress consoles made the tool heavier than the question itself. A focused **Visual Plate** lands right inside chat in seconds.
2. **Curiosity-driven flow instead of a rigid syllabus:** Real learning rarely starts with a five-layer textbook page. You usually want one crystal-clear visual answer to a concrete pain point (such as where to apply an ice pack after wisdom-tooth extraction), and only then follow your curiosity into the next frame (what a blood clot is and how it remodels into bone) or refine the current plate in place.
3. **Native frontier image models outclass hand-coded diagrams:** Modern coding agents—**Google Antigravity** (Nano Banana 3) and **OpenAI Codex** (`gpt-image-2`)—ship built-in, zero-API-key image models capable of clean anatomical cutaways, tactile analogies, and 3–4 panel progressions directly in the conversation.
4. **Pedagogical discipline, safety guardrails, and lasting memory:** Ad-hoc chat image prompts routinely produce cluttered posters, garbled text, convincing visual hallucinations, or ephemeral replies that vanish once a session closes. `zsh-learn` v2 enforces cognitive diagram routing, short native label budgets, pre-draw verification and sanitization, and illustrated **Convergence Capture** into your **Knowledge Sink**.

---

## How `zsh-learn` v2 Works: `Visual Thread`, `Visual Plates` & `Turn Rhythm`

```text
Question
  └─► Turn-1 Visual Worthiness Gate
        ├── Spatial / causal / contrast / analogy?
        │     └─► 1 Focused Visual Plate (via Visual Renderer Adapter)
        │           + Concise Dual-Track Breakdown (mechanism + pitfalls)
        │           + 2 Natural Curiosity Follow-Up Hooks
        │           + 1-Line Capture Cue (omitted in private mode)
        │                 │
        │                 ├─► Follow-Up: In-Place Visual Edit
        │                 ├─► Follow-Up: Sequential New Visual Plate
        │                 └─► Follow-Up: 2–3 Line Zero-Image Quick Mode
        │
        └── Pure syntax / numeric / CLI flag / explicit text-only?
              └─► Zero-Image Quick Mode (2–3 lines, 0 images, 0 files)
                    │
                    ▼  Convergence Capture (wrap-up, explicit "save", or on-demand playbook)
           Illustrated Knowledge Asset (concept | playbook, 1–2 curated plates)
             └─► Offline Seam 2A Gate → Knowledge Sink (Local Markdown / Obsidian / Feishu Wiki)
```

### 1. Four Cognitive `Visual Plate` Types & Anti-Garbled-Text Hygiene
Each visual turn generates **one** focused **Visual Plate** matched to the question's cognitive structure ([references/visual-renderer.md](references/visual-renderer.md)):

| Diagram Type | Best Used For | Composition Cue |
| :--- | :--- | :--- |
| **1. Anatomy / Cross-Section** | Spatial placement, internal layers, anatomical landmarks, memory/protocol structure | Clean side or cutaway schematic with crisp callout leader lines pointing to exact zones. |
| **2. 3–4 Panel Progression** | Sequential states, causal chains, biological healing, request/protocol lifecycles | Numbered horizontal or 2×2 panels (`1 → 2 → 3` or `1 → 2 → 3 → 4`) connected by directional arrows. |
| **3. Right-vs-Wrong Contrast (`❌ vs ✅`)** | Operational safety traps, failure boundaries, vague vs. precision craft / anti-**AI Slop** comparisons | Balanced side-by-side split with unambiguous red `❌` and green `✅` anchors isolating the exact difference. |
| **4. Everyday Analogy Contrast** | Mapping an unfamiliar abstract mechanism onto a familiar physical object or scenario | Split panel linking the everyday physical object on the left to the real mechanism on the right with parallel labels. |

Every visual brief enforces strict clarity invariants:
- **Clean light picture-book / whiteboard canvas:** Crisp light paper background, 25–35% open whitespace, muted editorial flat-vector or ink-and-wash textbook line art, zero poster banners or dark neon clutter.
- **Strict 4–8 short verbatim-quoted native labels:** All text inside the plate stays short and quoted verbatim in the learner's language; deeper nuance, dosages, and edge cases live in crisp prose beneath the image so text never garbles.
- **Medical & biological abstract schematic framing:** Clean, flat textbook schematics with soft muted shapes and zero photorealistic blood, skin, or gore—automatically retrying at most once with purely abstract geometric phrasing on safety-filter refusal or quota error before degrading cleanly to text + ASCII/Mermaid.

### 2. Three-Way Follow-Up Routing & Four `Turn Rhythm` Modes
Inside an active **Visual Thread**, follow-ups route along three paths: **(1) In-Place Visual Edit** (zoom, correct, or annotate the prior plate), **(2) Sequential New Plate** (advance to the next connected mechanism), or **(3) 2–3 Line Text-Only `Quick Mode`** (instant answers for simple numeric/yes-no follow-ups with zero image latency).

Every learner-facing reply follows one of four concise **Turn Rhythm** modes with an anti-**AI Slop** practitioner voice ([references/output-and-style.md](references/output-and-style.md)):
- **`visual_general` (`100–400` CJK / `70–260` EN words):** 1 **Visual Plate** + plain-language mechanism, concrete action steps, and safety/execution pitfalls + 2 curiosity hooks + 1-line capture cue.
- **`visual_pro` (`160–600` CJK / `110–380` EN words):** 1 **Visual Plate** + mechanism, 60→90 boundary traps, **High-Leverage Terminology** (`❌/✅` AI-steering contrast), and 10-second audit lens + 2 curiosity hooks + 1-line capture cue.
- **`quick` (`≤150` CJK / `≤90` EN words):** Strictly 0 images and 0 files for syntactic, numeric, CLI-flag, explicit text-only Turn-1 prompts, or simple follow-ups.
- **`circuit_breaker` (`100–350` CJK / `70–220` EN words):** Immediate 0-image depth or pacing recalibration with zero boilerplate.

---

## Cross-Host `Visual Renderer Adapter` (Zero External API Keys)

One portable skill runs cleanly across visual and text-only agent hosts without bundling external API-key scripts (`OPENAI_API_KEY`, `GEMINI_API_KEY`, etc.) ([references/visual-renderer.md](references/visual-renderer.md)):

| Host Environment | Rendering Path | Quality Loop & Continuity | Display & Fallback Behavior |
| :--- | :--- | :--- | :--- |
| **Google Antigravity** *(First-Class)* | Built-in `image-generator` subagent (**Nano Banana 3** via `invoke_subagent`; falls back to built-in `generate_image` in nested subagents) | Trusts the subagent's built-in 3-attempt visual self-check on routine topics; audits polarity (`❌`/`✅`) and landmarks via `read_file` on safety-critical/medical topics (at most 1 retry). Sends follow-up `send_message` to the same subagent (or passes prior image path) for spot-editing consistency. | Embeds the returned artifact path visibly in chat; leaves images in Antigravity's native artifact area during routine learning (`[INV-NO-POLLUTION]`). |
| **OpenAI Codex** *(First-Class)* | Built-in `image_gen.imagegen` tool (**`gpt-image-2`** via ChatGPT subscription — never asks for or falls back to `OPENAI_API_KEY` scripts) | Structured brief ordering (canvas → subject → exact verbatim labels → whitespace). Static plates by default; **2–16 frame looping GIF** on demand when temporal motion genuinely helps or is requested. Inspects every plate via `view_image` and retries **at most once** on severe defect—halting and falling back to text + ASCII/Mermaid if factual or polarity inversion persists. In-place edits pass `referenced_image_paths` OR a conversation image ref (never both). | Codex renders outputs inline automatically—never emits redundant duplicate Markdown image links. |
| **Text-Only Hosts** *(Claude Code, Cursor, etc.)* | Checks strictly for a dedicated **raster image-generation MCP tool** (explicitly excluding unrelated HTML/UI design, slide, Figma, or browser-automation MCP servers) | Uses the same structured pedagogical visual brief when a raster image-gen MCP exists. | Degrades cleanly to concise native prose + crisp **ASCII/Mermaid** diagram plus a 1-line note that native picture-book rendering runs automatically in Google Antigravity and OpenAI Codex. |

---

## Dual-Track Learning & Pre-Draw Safety Guardrails

### 1. Adaptive `Dual-Track Learning` (Zero Intake Menus)
`zsh-learn` classifies every question naturally without interrogation menus ([references/pedagogy-engine.md](references/pedagogy-engine.md)):

- **General Curiosity / Practical Track (`track: general`):** Everyday health, household troubleshooting, natural science, and practical how-it-works questions. Focuses strictly on plain-language mechanisms, concrete action steps, and critical safety/execution pitfalls—**never forcing artificial AI-prompting jargon** onto everyday learning.
- **Professional / Engineering / Craft Track (`track: professional`):** Activates automatically whenever your goal involves **building, debugging, designing, or steering AI** (or when you explicitly ask for specialist terms or AI phrasing). Surfaces 60→90 boundary traps, **High-Leverage Terminology** (plain human action first → native term label second), `_Avoid_` vague phrasing, copyable `❌/✅` AI-steering phrases, and a 10-second **AI Slop** audit lens.
- **Seamless Mid-Thread Escalation:** When ambiguous, sessions start cleanly on `track: general` and escalate smoothly into `track: professional` on the exact turn you pivot to building, debugging, or steering AI—no restart and no mode menu.

### 2. Pre-Draw Primary Source Honesty, Medical Disclaimer & Brief Sanitization
- **Pre-Draw Primary Source Honesty:** Before generating a **Visual Plate** for medical/dental/physical-safety care, version-sensitive APIs/CLIs, or policy/empirical facts, `zsh-learn` verifies authoritative primary sources (clinical guidelines, official docs, RFCs) when online—or states offline knowledge boundaries upfront in 1 line—so unverified claims never get baked into pixels.
- **Medical & Physical-Safety Disclaimer:** Safety-critical visuals undergo explicit polarity and landmark audits and carry a concise 1-line non-diagnostic safety disclaimer in both chat replies and saved **Knowledge Assets**.
- **Pre-Draw Brief Sanitization (`[INV-NO-PUBLIC-LEAK]`):** Credentials, tokens, secrets, and PII are stripped before sending *any* visual brief (even in `private` mode). Inside active work repositories, internal company, repo, and proprietary service names are abstracted into generic domain labels inside **Visual Plates** unless you explicitly ask to keep literal names.

---

## Zero-Workspace Flow & Illustrated `Convergence Capture` (`Knowledge Sink`)

Routine visual learning writes **strictly zero local workspace files, zero draft files, and zero files inside active Git repositories** (`[INV-NO-POLLUTION]`). Generated **Visual Plates** stay in the host's native artifact/generated directory until you trigger **Convergence Capture** (wrap-up cues, resolved follow-up Q&A, explicit *"save this"* / 「入库」 from the 1-line capture cue, or on-demand `playbook` distillation) ([references/knowledge-capture.md](references/knowledge-capture.md)).

### 1. One-Time Non-Trapping `Sink Binding`, Rebinding, `private` Opt-Out & Sandbox Fallbacks
- **Global-first read-only probe:** Always probes `~/.config/zsh-learn/config.json` read-only first (then `./.learn/config.json`). Every returning session skips configuration menus completely and jumps straight into answering your question.
- **One-time ≤4-line binding prompt:** Only when no config exists, `zsh-learn` offers **(1) Feishu Wiki (`lark-cli`)**, **(2) Obsidian / local Markdown folder**, or **(3) Skip** (zero-config default `~/zsh-learn-kb/`), persists outside active repos, and **immediately resumes** answering your original Turn-1 question. Ignoring the prompt silently defaults to `~/zsh-learn-kb/` without nagging a second time. Rebind anytime in plain language (*"switch to Obsidian"* / 「切换知识库到飞书」).
- **Per-session `private` opt-out:** Say *"private"* / *"don't file this session"* (「这次不入库」) to suppress all **Knowledge Sink** filing and hide the 1-line capture cue for the entire session (Pre-Draw Brief Sanitization still strips credentials/PII).
- **Explicit sandbox fallbacks (`[INV-NO-POLLUTION]`):**
  - If a host sandbox (such as Codex `workspace-write`) blocks writing config or notes outside the active repository during filing, `zsh-learn` never dumps to the repo root—it offers a 1-line binary choice between an isolated `./.learn/kb/` folder (with a `.gitignore` reminder) or a zero-file in-chat text summary.
  - If cross-directory image copy from the host's artifact directory is blocked, it saves a clean 0-image Markdown note (zero broken links) and prints the exact source image path so you can copy it manually.

### 2. Dual-Track `concept` & On-Demand `playbook` `Knowledge Assets`
- **Dual-track `concept` (`track: general | professional`):** Four dense sections—(1) Core Mental Model (with **1–2 curated `Visual Plates`** on local sinks, or 0 for text-only/Quick Mode), (2) Boundary Traps & Decision/Safety Criteria, (3) Track-matched section (**Practical Action Checklist & Key Takeaways** on `track: general`, or **Reference Terminology & AI-Steering Phrases** on `track: professional`), and (4) Verified Sources & Real Session Pitfalls.
- **On-demand `playbook` (`[INV-NO-FABRICATED-WHY]`):** Distills observed session craft rules, measurable bounds, Red-Flag checks, and rejected **AI Slop** defaults into three confirmed sections (**Context & Reuse Scope**, **Confirmed Craft Rules**, **Confirmed Trade-Offs & Rejections**) filed directly to your **Knowledge Sink**. Whenever any rationale was not explicitly stated by you, `zsh-learn` pauses for an **in-chat propose-then-stop confirmation turn** marking it `*inferred*` before finalizing—Seam 2A hard-blocks any unconfirmed `*inferred*` entry.
- **Built-in Technical De-AI Pass & Locked `sepia-write`:** Strips chat filler and buzzwords automatically. If `"style_skill": "sepia-write"` is configured, composes strictly at the **technical/concept-note tier** (never storytelling, never fabricating anecdotes or unstated rationales, always re-verified by Seam 2A).

### 3. Zero-Config Local Markdown & Obsidian (`[INV-NON-DESTRUCTIVE-MERGE]`)
No API keys, tokens, or plugins required ([references/sink-local-markdown.md](references/sink-local-markdown.md)):
- **Direct local write + 1-line receipt** with target-tree + frontmatter `(topic_slug, concept_slug)` / `asset_id` primary idempotency (never spawning `-v2` duplicates even when notes are moved or renamed).
- **Portable curated image storage:** Copies 1–2 curated plates to `<sink-root>/assets/<topic-slug>/<concept-slug>-<n>.<ext>` preserving real extensions (`png`/`jpg`/`webp`/`gif`), and computes dynamic **POSIX relative paths** from the note's real parent directory so arbitrarily nested or moved Obsidian notes never break.
- **Non-destructive boundaries:** Preserves all non-managed user YAML keys (`aliases`, `cssclasses`, `rating`, custom properties), unions `tags`, updates only inside `<!-- zsh-learn:begin -->` … `<!-- zsh-learn:end -->`, keeps human prose outside markers byte-for-byte intact (verified with `--previous`), and protects user-referenced images outside managed markers by using dated non-colliding filenames (`-YYYYMMDD.<ext>`) instead of overwriting.

### 4. Feishu Wiki via `lark-cli --as user` (`[INV-NO-PUBLIC-LEAK]` & `[INV-NON-DESTRUCTIVE-MERGE]`)
`zsh-learn` never creates tenants, never stores credentials in `config.json`, and never mutates Feishu permissions ([references/sink-feishu-lark-cli.md](references/sink-feishu-lark-cli.md)):
1. **User-side prerequisites:** Create a free Feishu Enterprise Tenant (avoids personal-account `21001` blocks), configure an internal app with user-authorized Wiki, Docs, and **Drive/Media Upload** scopes (`wiki:wiki:readonly`, `wiki:wiki`, `docx:document:readonly`, `docx:document`, plus `drive:drive` / `drive:file:upload` for `docs +media-insert`), and run `lark-cli auth login`. Store only non-secret structural IDs (`space_id`, `parent_node_token`, optional `kb_spec_path`, `style_skill`) in `~/.config/zsh-learn/config.json` (`config_has_secret` hard-rejects credentials).
2. **Read-only preflight & visibility discovery:** `python3 scripts/sink_preflight.py --sink feishu --json` discovers both regular spaces and personal `my_library` while surfacing `open_sharing` visibility (`open` / `closed` / `unknown`) with explicit warnings covering **both text and curated embedded images**.
3. **3-Choice Visibility-Aware Dry-Run Preview:** Before every cloud write or flush, `zsh-learn` verifies `--target cloud` (hard-blocking local paths and relative/Obsidian/non-HTTPS image links), audits curated plate labels for pixel-baked proprietary identifiers, lists exact image actions (`attach N new` vs. `keep existing`) and captions, warns explicitly that **both text and embedded images will be publicly visible** when `open_sharing` is `open` or `unknown`, and waits for one of three explicit replies: **`confirm text + images`**, **`confirm text-only`** (skip images), or **`cancel`** (save locally).
4. **Strict Write Allowlist, Section 1 Placement & Leaf Image Idempotency:** Hard-forbids `docs +update --command overwrite` and refuses to overwrite `<sub-page-list/>` containers; always passes `--doc-format markdown` and targets `obj_token` (`doc_id`, never `/wiki/...` URLs); places visuals deterministically in Section 1 on new pages via interleaved write or tightly scoped `block_move_after` (restricted exclusively to newly returned image block IDs); inspects existing leaf pages via `docs +fetch --detail full` to protect `<whiteboard>`, `<img>`, `<cite>`, `<sheet>`, and `<synced_reference>` blocks and keep existing visuals without silent duplication unless explicitly updated; asserts `"ok": true` and runs post-write `docs +fetch` verification.
5. **Two-Phase Pending-Sync Flush & Partial-Upload Recovery:** When Feishu is unready/offline, assets fall back locally into `~/zsh-learn-kb/` with `target_sink: feishu` + `sync_status: pending` and portable local images. Reply *"flush pending"* (「同步待入库笔记」) once ready: Phase 1 resolves and verifies local images on disk, strips all local/relative embeds from the cloud text payload, passes `--target cloud`, and pauses for the 3-choice Dry-Run; Phase 2 writes cloud text, immediately flips local frontmatter in place to `sync_status: synced` + `remote_node_token` (keeping local relative embeds intact), and uploads resolved images via `docs +media-insert`. If any image upload fails after text succeeds, text and `synced` status stay intact (preventing duplicate text on future flushes) and the exact single-line manual `docs +media-insert` retry command is printed.

---

## Usage Examples & Natural-Language `Circuit Breakers`

Invoke `zsh-learn` naturally with zero slash commands:

| Route / Intent | Example Learner Prompt | What `zsh-learn` Delivers |
| :--- | :--- | :--- |
| **Everyday Visual Thread (`track: general`)** | *"I just had my wisdom tooth removed—where exactly should I put the ice pack, and what should I avoid?"* | Pre-draw clinical source check → 1 clean abstract schematic **Visual Plate** (`❌ vs ✅` placement) + concise mechanism, timing, pitfalls, 1-line medical disclaimer, 2 curiosity hooks (e.g., blood clot healing), and 1-line capture cue. |
| **Follow-Up Progression / In-Place Edit** | *"How does the blood clot actually turn into bone?"* · *"Zoom in on the nerve zone on that diagram."* | Routes seamlessly to a 3–4 panel progression **Visual Plate** or edits the previous plate in place using native visual continuity. |
| **Professional Craft (`track: professional`)** | *"Explain React Hydration so I can debug SSR mismatches and stop AI from writing fragile client hacks."* | 1 focused **Visual Plate** + mismatch failure boundary + **High-Leverage Terminology** (`_Avoid_` vs. precision `❌/✅` AI-steering phrases) + 10-second **AI Slop** audit + 2 curiosity hooks. |
| **Zero-Image `Quick Mode`** | *"What does HTTP 429 mean?"* · *"How many days should I ice?"* | Strictly **0 images and 0 files**—direct 2–3 line answer in crisp `quick` **Turn Rhythm**. |
| **Capture / Playbook / Rebind / Private / Flush** | *"Save this"* · *"Distill a playbook from these rules"* · *"Switch to Obsidian"* · *"Private — don't file"* · *"Flush pending"* | Curates 1–2 plates into an illustrated `concept` or confirmed `playbook` asset, rebinds sink config safely, suppresses capture, or executes Two-Phase Pending-Sync Flush. |

### Natural-Language `Circuit Breakers`
Recalibrate depth or pacing mid-thread in plain English or Chinese (0 images by default, compact `circuit_breaker` **Turn Rhythm**):
- **Simplify:** *"Too deep—give me an everyday analogy without jargon."* / 「太深了，说人话，举个生活例子」
- **Deepen:** *"Too shallow—skip the analogies and give me production failure boundaries."* / 「太浅了，讲硬核点，直接上底层边界」
- **Quiz now:** *"Quiz me now—don't leak the answer first."* / 「别讲了，直接出题考我」

---

## Consolidated Two-Seam Offline Verification & Manual Codex Checklist

`zsh-learn` v2 enforces four active zero-tolerance safety invariants—**`[INV-NO-POLLUTION]`**, **`[INV-NO-PUBLIC-LEAK]`**, **`[INV-NON-DESTRUCTIVE-MERGE]`**, and **`[INV-NO-FABRICATED-WHY]`**—backed by a consolidated **Two-Seam** offline verification suite (Python 3.9+ standard library only; zero API keys or cloud credentials required) ([evals/rubric.md](evals/rubric.md), [evals/scenarios.md](evals/scenarios.md), [evals/results.md](evals/results.md)):

```bash
# Seam 1 — Behavioral & Visual Thread eval checker self-tests + modular suite integrity
python3 scripts/check_seam1_eval.py --self-test
python3 scripts/check_seam1_eval.py validate-suite

# Seam 2A — Illustrated dual-track Knowledge Asset hygiene, cloud leak & non-destructive merge checker
python3 scripts/check_knowledge_asset.py --self-test

# Seam 2B — Read-only Sink Preflight, config secret hygiene & mock Feishu lark-cli checker
python3 scripts/sink_preflight.py --self-test
```

### Manual Live Verification Checklist (OpenAI Codex)
Because live subscription-backed `gpt-image-2` calls execute inside an interactive Codex session, run this 6-step smoke checklist directly in **OpenAI Codex** after mounting `zsh-learn`:

- [ ] **1. Zero-Key Subscription Tool Dispatch:** Ask a spatial or contrast question (e.g., *"拔完智齿冰敷应该敷在哪里、避开哪些坑？"* or *"Explain HTTP idempotency with a right-vs-wrong diagram"*). Confirm Codex calls built-in `image_gen.imagegen` directly via your ChatGPT subscription—never asking for `OPENAI_API_KEY` or invoking an external script.
- [ ] **2. Inline Display & Plate Hygiene:** Confirm 1 clean light-canvas static **Visual Plate** renders inline automatically with **no duplicate Markdown image link**, 4–8 legible short native labels, concise **Turn Rhythm** prose, 2 curiosity hooks, and a 1-line capture cue (plus a 1-line medical disclaimer on health topics).
- [ ] **3. `view_image` Quality & Single-Retry Defect Stop:** Confirm Codex inspects the generated plate via `view_image`. If severe label garbling, cropping, or factual/polarity inversion appears, verify it retries **at most once** and halts to text + ASCII/Mermaid rather than presenting an inverted plate as authoritative.
- [ ] **4. In-Place Follow-Up Continuity:** Ask for a localized visual tweak (e.g., *"Zoom in on the wrong-side trap and highlight the 15-minute rule"*). Confirm the edit keeps consistent canvas/landmarks and passes either `referenced_image_paths` OR a conversation image ref (never both).
- [ ] **5. On-Demand 2–16 Frame GIF (Static Default):** Verify static plates remain the default, then explicitly request a short looping animation on a temporal mechanism (e.g., *"Make a short looping GIF showing TCP three-way handshake packets"*) and confirm a 2–16 frame GIF renders cleanly.
- [ ] **6. Zero-Image `Quick Mode` & `workspace-write` Sandbox Filing:** Ask a pure CLI-flag or numeric question and confirm 0 images / 0 files; then reply *"save this"* inside an active Git repo under `workspace-write` sandbox and verify zero repo-root pollution (clean 1-line `./.learn/kb/` + `.gitignore` vs. text-only summary fallback if home writes are blocked, and zero broken links if cross-directory image copy is blocked).

---

## Zero-Dependency Installation

`zsh-learn` has **zero external runtime dependencies**—no npm packages, no build step, no background server, and no API keys. Clone the repository and copy `SKILL.md`, `references/`, and the two runtime scripts (`check_knowledge_asset.py` and `sink_preflight.py`) into your host's skill directory.

```bash
# 1. Clone once locally
git clone https://github.com/Khalilzhang0825/zsh-learn.git
```

### Google Antigravity *(First-Class Native Visual Host — Nano Banana 3)*

```bash
# Project workspace (recommended for per-project mounting)
mkdir -p .agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references .agents/skills/zsh-learn/
cp zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .agents/skills/zsh-learn/scripts/

# Or Global Core (~/.agents/skills/zsh-learn/)
mkdir -p ~/.agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references ~/.agents/skills/zsh-learn/
cp zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py ~/.agents/skills/zsh-learn/scripts/
```

### OpenAI Codex *(First-Class Native Visual Host — `gpt-image-2`)*

```bash
# Project workspace (.agents/skills/zsh-learn/) or Global (~/.agents/skills/zsh-learn/)
mkdir -p .agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references .agents/skills/zsh-learn/
cp zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .agents/skills/zsh-learn/scripts/
```

### Claude Code *(Text-Only Host — Raster MCP or ASCII/Mermaid Fallback)*

```bash
# Project workspace (.claude/skills/zsh-learn/) or Global (~/.claude/skills/zsh-learn/)
mkdir -p .claude/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references .claude/skills/zsh-learn/
cp zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .claude/skills/zsh-learn/scripts/
```

### Cursor *(Text-Only Host — Raster MCP or ASCII/Mermaid Fallback)*

```bash
# Project workspace (.cursor/skills/zsh-learn/ or .agents/skills/zsh-learn/) or Global (~/.cursor/skills/zsh-learn/)
mkdir -p .cursor/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references .cursor/skills/zsh-learn/
cp zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .cursor/skills/zsh-learn/scripts/
```

> **Sandbox note (Codex `workspace-write` & restricted IDE sandboxes):** Routine learning writes **0 files** anywhere. During **Convergence Capture**, `zsh-learn` always probes `~/.config/zsh-learn/config.json` read-only first; if home-directory writes are blocked, it offers a 1-line choice between isolated `./.learn/kb/` (with a `.gitignore` reminder) or a zero-file in-chat text summary, and if cross-directory image copying is blocked, it files a clean 0-image Markdown note and reports the source image path for manual copy.

---

## Architecture & Documentation

| Path | Role |
| :--- | :--- |
| [SKILL.md](SKILL.md) | Single-entry v2 skill definition (`<= 220` lines), core invariants, disclosed references, and 5-step execution loop (Step 0–4) |
| [references/visual-renderer.md](references/visual-renderer.md) | Cross-host **Visual Renderer Adapter** (Antigravity, Codex + GIF, text-only raster-MCP/ASCII+Mermaid fallback), 4 **Visual Plate** types, 4–8 native label hygiene, medical schematics, Pre-Draw Brief Sanitization, and 3-way follow-up routing |
| [references/pedagogy-engine.md](references/pedagogy-engine.md) | Turn-1 Visual Worthiness Gate, **Dual-Track Learning** (`track: general` vs. `track: professional` + mid-thread escalation), Pre-Draw Primary Source Honesty & medical disclaimer, **Circuit Breakers**, and zero-workspace contract |
| [references/output-and-style.md](references/output-and-style.md) | Four v2 **Turn Rhythm** modes (`visual_general`, `visual_pro`, `quick`, `circuit_breaker`), prose-only budgets, bounded control-plane prompts, native-language parity, and anti-**AI Slop** replacements |
| [references/knowledge-capture.md](references/knowledge-capture.md) | First-run **Sink Binding**, sandbox fallbacks, illustrated **Convergence Capture**, dual-track `concept` & confirmed 3-section `playbook` schemas, de-AI pass, locked `sepia-write` composition, and Two-Phase Pending-Sync Flush |
| [references/sink-local-markdown.md](references/sink-local-markdown.md) | Zero-config `local-markdown` (`~/zsh-learn-kb/`) & `obsidian` Sink Adapter with real-extension image storage, dynamic POSIX relative paths, outside-marker image protection, and `[INV-NON-DESTRUCTIVE-MERGE]` |
| [references/sink-feishu-lark-cli.md](references/sink-feishu-lark-cli.md) | Feishu Wiki `lark-cli --as user` Sink Adapter with space + `my_library` discovery, 3-choice public-visibility Dry-Run (`[INV-NO-PUBLIC-LEAK]`), deterministic Section 1 visual placement, leaf image idempotency, Drive/media setup checklist, and Two-Phase Flush with partial-upload recovery |
| [GLOSSARY.md](GLOSSARY.md) | Canonical v2 domain terminology and `_Avoid_` vocabulary boundaries |
| [ADR-0006](docs/adr/0006-visual-first-picture-book-learning.md) · [ADR-0005](docs/adr/0005-knowledge-sink-adapters-and-convergence-capture.md) | Binding v2 Architecture Decision Records (Visual-First Picture-Book Learning & Illustrated Knowledge Sink Adapters) |
| [docs/research/global-learning-methods-report.md](docs/research/global-learning-methods-report.md) | Archived cognitive science synthesis and AI × Human learning research report |
| [evals/scenarios.md](evals/scenarios.md) · [evals/results.md](evals/results.md) · [evals/rubric.md](evals/rubric.md) | Modular Seam 1 behavioral evaluation suite, 4-invariant binary rubric, and verification results |
| [scripts/check_seam1_eval.py](scripts/check_seam1_eval.py) · [scripts/check_knowledge_asset.py](scripts/check_knowledge_asset.py) · [scripts/sink_preflight.py](scripts/sink_preflight.py) | Zero-dependency automated Seam 1, Seam 2A, and Seam 2B offline contract checkers |

## License

Released under the [MIT License](LICENSE).
