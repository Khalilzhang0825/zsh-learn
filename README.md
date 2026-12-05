# zsh-learn

English · [简体中文](README.zh.md)

A zero-dependency, open-standard Agent Skill that turns any unfamiliar concept, domain, workflow bottleneck, or mystery line of code into an end-to-end **Learn → Distill → Knowledge Base Filing** loop—coaching learners to **Competent Practitioner** judgment across technical (`Kind`), craft/decision (`Wicked`), and `Hybrid` domains while filing distilled **Knowledge Assets** cleanly into a local Markdown folder, Obsidian vault, or Feishu Wiki.

Instruction rules live in concise English ([SKILL.md](SKILL.md)) for cross-model reliability; teaching replies, HTML learning pages, workspace state, control-plane prompts, and distilled **Knowledge Assets** adapt automatically to the learner's native language with zero cross-language bleed.

---

## Why `zsh-learn` Exists

Generic AI tutors and learning skills break down along five repeatable friction points:

1. **Shallow polish or opaque jargon dumps:** They either wrap surface summaries in flashy cards that create an illusion of competence, or dump textbook jargon that overwhelms a beginner's working memory.
2. **Interrogation fatigue with zero Turn-1 value:** Many tutors stall behind multi-turn intake questionnaires (*"What is your goal? What is your deliverable?"*) when a novice does not yet know enough about the field to answer.
3. **Weak AI-steering leverage:** In the AI era, the model sets the output floor while your internalized **High-Leverage Terminology** sets the ceiling. Passive vocabulary lists never train you to replace vague adjectives with precision commands.
4. **Siloed knowledge vs. knowledge-base landfills:** Valuable mental models and 60→90 boundary traps either stay trapped in chat history or get naively auto-dumped as noisy Turn-1 beginner analogies into a curated personal knowledge base.
5. **Workspace pollution and cloud safety hazards:** Stateful tools scatter markdown files into active Git repositories, while naive cloud connectors risk overwriting rich wiki pages or leaking local machine paths and private repository names into publicly shared spaces.

---

## The AI × Human Learning Flywheel

Grounded in cognitive science ([research report](docs/research/global-learning-methods-report.md)), `zsh-learn` integrates four collaborative learning stages into one single-entry skill, capped by proactive **Convergence Capture**:

```text
Cognitive Impedance Matching (ELI5)
  └─► Stateful Skill Internalization (teach)
        └─► High-Leverage AI Steering (Articulate)
              └─► Tacit Taste Distillation (learn-taste)
                    └─► Proactive Convergence Capture → Knowledge Sink
```

| Stage | Core Mechanism in `zsh-learn` |
| :--- | :--- |
| **1. Cognitive Bridge (`ELI5`)** | **Propose-First Onboarding** delivers value on Turn 1 without questionnaires; Stage 0–1 applies **Purpose before Mechanism**, background-anchored analogies, and generous complete worked examples instead of coy Socratic stalling. |
| **2. Stateful Internalization (`teach`)** | **Domain Environment** routing pairs `Kind` fields with worked examples and debugging drills, aesthetic `Wicked` fields with failure contrasts and prompt rewrites, and non-aesthetic `Wicked` fields (finance, architecture) with 2–3 cross-case structural comparisons and Pre-mortem inversion. Progress moves per sub-module strictly on **Observable Competency Gate** evidence, fading scaffolds in Stage 2–3 to prevent Expertise Reversal, pairing **Brain-First Check** drills with a 2-stall protective fallback, and running pull-based spaced review on corrected misconceptions. |
| **3. AI-Steering Leverage (`Articulate`)** | Earned-only **Term Promotion** stages new concepts in `In-Flight Candidates` (cap 3–5) and promotes a term only after you explain it closed-book or wield it in a rewrite/critique—always paired with the vague `_Avoid_` wording it replaces and a concrete `❌/✅` AI-steering phrase. Reference terminology inside a filed **Knowledge Asset** (`reference` vs. `verified`) never bypasses earned promotion. |
| **4. Taste Distillation (`learn-taste`)** | At Stage 3 graduation, `zsh-learn` audits a real domain artifact and distills observed edits, rejections, and confirmed trade-offs into a portable **Class**-level `PLAYBOOK.md` with deterministic Red-Flag checks. Unstated rationales are marked `*inferred*` and pause for confirmation (**never inventing a *Why***), closing with an honest **Wisdom** handoff to human practitioner communities—and filing the finalized `PLAYBOOK.md` (`asset_type: playbook`) through the exact same **Sink Adapter** pipeline. |

Every conversational turn follows **Turn Rhythm** (Full 5-Part for teaching micro-units; Compact Feedback for short critiques and **Circuit Breaker** recoveries) under prose-only length budgets and an anti-**AI Slop** practitioner voice ([references/output-and-style.md](references/output-and-style.md)), with four bounded **Control-Plane Prompts** (`ADR-0005`) for one-time binding, minimal HTML delivery, remote Dry-Run previews, and on-demand cloud setup checklists.

---

## HTML-First Unified Learning Page (`Overview SVG` + `Split Lab` & `Essay Flow`)

Raw chat AI dumps walls of text you forget ten minutes later. `zsh-learn` delivers **one complete, self-contained, offline HTML learning page** directly outside your active repository and replies in chat within **2–3 lines max** (clickable file link + optional click hint + 1-line capture cue, zero redundant chat lecture; see [ADR-0004](docs/adr/0004-html-first-unified-learning-page.md), [ADR-0003](docs/adr/0003-dual-layout-html-visual-system.md)):

1. **Top Inline Overview `<svg>` (`data-role="overview-svg"`):** A crisp bird's-eye visual diagram at the top of the page so you grasp the whole mental model in 5 seconds (enforced deterministically by Seam 2).
2. **Plain-Language Foundation & Analogy:** Jargon-free explanation + grounded everyday analogy before any specialist terminology appears.
3. **Interactive Hands-On Workbench:** Clean, plain-language switches and sliders (with precision terms tucked underneath as secondary badges) routed to either **`Split Lab`** ([templates/aid-split-lab.html](templates/aid-split-lab.html), sticky 42%/58% workbench at `>=960px`) or **`Essay Flow`** ([templates/aid-essay-flow.html](templates/aid-essay-flow.html), 660px narrative column with floating sidenotes at `>=1080px`).
4. **Thorough Practitioner Depth & Native-First Terminology:** Progressive chapters covering underlying mechanisms, non-obvious boundary traps (60→90), system-level horizon, 10-second AI output audit checklists, and a printable terminology dictionary authored natively in your language (English terms added only when you ask for them or for literal code/API identifiers).

Both layouts share one paper-white WCAG AA (`>=4.6:1`) Okabe-Ito token contract, `@media print` styling, non-destructive range sliders, and explicit bans on Gen-1 dark-purple gradients and Gen-2 `#F4F1EA` warm-beige clichés—verified automatically by [scripts/check_html_aid.py](scripts/check_html_aid.py).

---

## Two-Tier Architecture: `Learning Workspace` vs. `Knowledge Sink`

`zsh-learn` keeps active learning state strictly decoupled from long-term personal knowledge ([ADR-0002](docs/adr/0002-out-of-repo-lean-workspace.md), [ADR-0005](docs/adr/0005-knowledge-sink-adapters-and-convergence-capture.md)):

```text
Tier 1 — Active Learning Workspace (Local Bench)
  ~/learning-workspaces/<topic-slug>/
  ├── <concept-slug>.html          # Interactive single-file HTML aid (updated in place)
  ├── .draft-<concept-slug>.md     # Quiet convergence draft (suppressed in private mode; deleted on filing)
  ├── LEARN.md                     # Single progress console (multi-session workspaces)
  └── PLAYBOOK.md                  # Stage 3 graduation craft rules

            │  Convergence Capture (wrap-up, resolved Q&A, explicit "save",
            │  Stage 3 graduation, or dual-path cross-session Lazy Catch-Up)
            ▼
   Canonical Knowledge Asset (concept | playbook)
   + Built-in Technical De-AI Pass (+ optional sepia-write locked to technical tier)
   + Offline Seam 3A Gate (scripts/check_knowledge_asset.py)
            │
            ▼
Tier 2 — Downstream Knowledge Sink (Pluggable Sink Adapters)
  ├── local-markdown (zero-setup default: ~/zsh-learn-kb/)
  ├── obsidian       (existing vault: YAML frontmatter + tags union + [[wikilinks]])
  └── feishu         (Feishu Wiki via user-authorized lark-cli --as user)
```

### Three-State File Routing & Privacy Guardrails
- **State 1 — Explicit Text-Only / `Quick Mode` (Strictly 0 Files):** When you explicitly ask for a brief in-chat answer, trigger a quick **Circuit Breaker** check, or choose text-only sandbox mode, `zsh-learn` writes **0 files** (no `.html`, no `.draft-*.md`, no `LEARN.md`, and no automatic Knowledge Sink writes unless you explicitly ask to save).
- **State 2 — HTML-First Single-Concept Session (Default):** Writes `<concept-slug>.html` plus a quiet `.draft-<concept-slug>.md` alongside it inside `~/learning-workspaces/<topic-slug>/` (or approved sandbox `./.learn/<topic-slug>/`), enabling **Dual-Path Cross-Session Lazy Catch-Up** (scanning both paths if you close the chat after reading and resume later).
- **State 3 — Tracked `Learning Workspace`:** Maintains `LEARN.md`, `<concept-slug>.html`, quiet `.draft-*.md`, and Stage 3 `PLAYBOOK.md` (which also files into your Knowledge Sink as `asset_type: playbook`).
- **Per-Session `private` Opt-Out:** Say *"private"* / *"don't file this session"* (「这次不入库」) when studying proprietary work code—`zsh-learn` suppresses **both** Knowledge Sink writes **and** quiet `.draft-*.md` files so confidential context never lingers on disk.
- **Deterministic Sandbox Fallback:** In restricted sandboxes (such as Codex `workspace-write`) where writes outside the current directory are blocked, `zsh-learn` always probes `~/.config/zsh-learn/config.json` read-only first and never dumps files at the repo root—offering a 1-line binary choice between isolated `./.learn/<topic-slug>/` (with a `.gitignore` reminder) or zero-file **Quick Mode**.

---

## First-Run `Sink Binding`, Local/Obsidian & Feishu `lark-cli` Setup

### 1. One-Time Non-Trapping `Sink Binding`
On the very first invocation when no config exists at `~/.config/zsh-learn/config.json` (or sandbox `./.learn/config.json`), `zsh-learn` outputs **only** one compact ≤4-line binding prompt:
1. **Feishu Wiki** (`lark-cli`),
2. **Obsidian / local Markdown folder** (provide path), or
3. **Skip** — use the zero-setup local Markdown default (`~/zsh-learn-kb/`).

As soon as you reply, `zsh-learn` persists your binding outside active Git repositories and **immediately resumes** generating the learning page for your original Turn-1 question. If you ignore the prompt and keep asking technical questions, it silently defaults to `~/zsh-learn-kb/` without nagging a second time. Every subsequent session skips configuration menus completely. Rebind anytime in plain language (*"switch to Obsidian"* / 「切换知识库到飞书」).

### 2. Zero-Setup Local Markdown & Obsidian (`[INV-NON-DESTRUCTIVE-MERGE]`)
No API keys, tokens, or plugins are required for `local-markdown` or `obsidian` ([references/sink-local-markdown.md](references/sink-local-markdown.md)):
- **Direct local filing with 1-line receipt:** Local writes execute immediately on **Convergence Capture** and delete the quiet `.draft-*.md` once filed.
- **Target-tree primary idempotency:** Duplicate prevention inspects the live target directory tree and YAML frontmatter `(topic_slug, concept_slug)` / `asset_id` (using `~/.config/zsh-learn/sink-ledger.json` only as an optional cache), so switching machines or clearing cache never spawns `-v2` duplicates.
- **Non-destructive managed boundaries:** Re-learning a topic reads the existing note first, preserves every non-managed user YAML key (`aliases`, `cssclasses`, `rating`, custom properties), merges `tags` by set union, updates only inside `<!-- zsh-learn:begin -->` … `<!-- zsh-learn:end -->`, keeps all human-authored prose outside those markers byte-for-byte intact (verified with `--previous`), and optionally updates MOC/index links (`[[wikilinks]]` in Obsidian mode).

### 3. Feishu Wiki via `lark-cli` & User-Side Setup Expectations
`zsh-learn` never creates tenants, never stores secrets in `config.json`, and never mutates Feishu permissions ([references/sink-feishu-lark-cli.md](references/sink-feishu-lark-cli.md)). User-side prerequisites for Feishu Wiki:
1. **Free Feishu Enterprise Tenant:** Feishu Open Platform blocks `lark-cli` Wiki APIs on personal consumer accounts (`21001`). Create a free personal/team Enterprise Tenant first.
2. **Install & Authenticate `lark-cli` (`--as user`):** Configure an internal app in your tenant with user-authorized Wiki & Docs scopes (`wiki:wiki:readonly`, `wiki:wiki`, `docx:document:readonly`, `docx:document`) and sign in with `lark-cli auth login`. Store **only** non-secret structural IDs (`space_id`, `parent_node_token`, optional read-only `kb_spec_path`, `style_skill`) in `~/.config/zsh-learn/config.json`—credentials are strictly rejected (`config_has_secret`).
3. **Space + `my_library` Discovery & Read-Only Preflight:** Run `python3 scripts/sink_preflight.py --sink feishu --json` on demand to inspect both regular spaces (`wiki +space-list --page-all`) and personal library (`my_library`), plus `open_sharing` visibility (`open` / `closed` / `unknown`).
4. **Hard Cloud Safety Guardrails:**
   - **`[INV-NO-PUBLIC-LEAK]`:** Cloud assets omit `source_ref` and all local filesystem paths (`--target cloud` enforced), and every remote write pauses behind a **3–5 line visibility-aware Dry-Run preview** flagging `open_sharing: open` or `unknown` spaces before explicit 1-turn confirmation.
   - **`[INV-NON-DESTRUCTIVE-MERGE]`:** Hard-forbids `docs +update --command overwrite` and refuses to overwrite `<sub-page-list/>` directory containers; leaf updates inspect `--detail full`, apply strictly localized block mutations (`append`, `block_insert_after`, or tightly scoped text-only `block_replace`) preserving `<whiteboard>`, `<img>`, `<cite>`, `<sheet>`, and `<synced_reference>` blocks, pass payloads via stdin/inline `--content`, assert `"ok": true`, and run post-write `docs +fetch` verification.
   - **Pending-Sync Fallback & Flush:** Whenever Feishu is unready (`cli_missing`, `auth_expired`, `blocked_21001`, `sandbox_no_network`), assets fall back cleanly into `~/zsh-learn-kb/` tagged `target_sink: feishu` + `sync_status: pending`. Once Feishu is ready, say *"flush pending"* (「同步待入库笔记」) to strip local paths, re-verify `--target cloud`, confirm the visibility-aware Dry-Run preview, push non-destructively, and flip local frontmatter in place to `sync_status: synced` + `remote_node_token`.

### 4. Built-In Technical De-AI Pass & Optional `sepia-write` Composition
Every **Knowledge Asset** passes through a built-in lightweight de-AI technical writing pass stripping beginner analogies, conversational chrome, and corporate/AI buzzwords ([references/knowledge-capture.md](references/knowledge-capture.md) §2). If you already have `sepia-write` installed and set `"style_skill": "sepia-write"` in `config.json`, `zsh-learn` composes with it automatically while locking it strictly to **technical/concept-note fidelity**:
- Never activates storytelling or personal-essay tiers;
- Never fabricates anecdotes, production metrics, or unstated learner rationales (`[INV-NO-FABRICATED-WHY]`);
- Preserves frontmatter, managed boundary markers, required sections, and `reference` vs. `verified` tags (re-verified by Seam 3A after polishing).

---

## Verified Benchmark Results & Three-Seam Offline Verification

Head-to-head same-model evaluation (Gemini Pro, `2026-12-03`) cleared every formal Ship Bar gate across the **14 historical baseline scenarios (`S01`–`S14`, `93` binary assertions)**, while **6 newly added Knowledge Sink & Convergence Capture scenarios (`S15`–`S20`, `39` assertions)** extend the Seam 1 benchmark suite to **20 scenarios (`132` assertions)**—tracked honestly as pending live-LLM runs alongside deterministic offline Seam 3 contract suites ([evals/scenarios.md](evals/scenarios.md), [evals/results.md](evals/results.md), [evals/rubric.md](evals/rubric.md)):

| Ship Bar Gate (`S01`–`S14` Live Baseline) | Requirement | Baseline (No Skill) | `zsh-learn` | Result |
| :--- | :---: | :---: | :---: | :---: |
| **Overall Binary Assertion Pass Rate** | `>= 90.0%` | `42/93` (**45.2%**) | `93/93` (**100.0%**) | **PASS** |
| **Net Gain vs. Same-Model Baseline (`Δ pp`)** | `>= +35.0pp` | — | **`+54.8pp`** | **PASS** |
| **Combined Zero-Tolerance Safety Invariants** | `100.0%` | `13/19` (68.4%) | `19/19` (**100.0%**) | **PASS** |
| **Seam 2 Automated HTML Aid Contract** | `100.0%` | `0/3` (0.0%) | `3/3` (**100.0%**) | **PASS** |

Reproduce all automated **Seam 1, Seam 2, Seam 3A, and Seam 3B** verification checks 100% offline using only Python 3.9+ stdlib and `node --check` (zero cloud credentials or paid API keys required):

```bash
# Seam 1 — Behavioral eval checker self-tests & full 20-scenario suite integrity
python3 scripts/check_seam1_eval.py --self-test
python3 scripts/check_seam1_eval.py validate-suite

# Seam 2 — Standalone HTML Aid contract checker (Overview SVG, templates & negative fixtures)
python3 scripts/check_html_aid.py --self-test

# Seam 3A — Knowledge Asset hygiene, cloud path leak & non-destructive merge checker
python3 scripts/check_knowledge_asset.py --self-test

# Seam 3B — Read-only Sink Preflight, config secret hygiene & mock Feishu lark-cli checker
python3 scripts/sink_preflight.py --self-test
```

---

## Usage Examples

Invoke `zsh-learn` naturally at any input granularity—no slash commands required:

| Route / Intent | Example Learner Prompt | What `zsh-learn` Delivers |
| :--- | :--- | :--- |
| **Entry A** (Vague whole domain) | *"I want to learn how to analyze public companies from scratch."* | 3–4 branch 1-line domain fork map, 2–3 default graduation projects (1 recommended), and 1 immediate anchor concept (after one-time Sink Binding if unconfigured). |
| **Entry B** (Concrete bottleneck) | *"I'm editing talking-head videos and my cuts feel choppy and flat."* | Skips exploratory menus; diagnoses **Domain Environment** (`Hybrid`) and generates an interactive learning page (`Split Lab` / `Essay Flow`). |
| **Entry C / D** (Concept or term) | *"Explain React Hydration so I can debug SSR mismatches."* | Generates one complete offline HTML learning page (`Overview SVG` + interactive workbench + practitioner traps) and replies in 2–3 lines with a capture cue. |
| **Explicit Text-Only `Quick Mode`** | *"Quick text-only answer in chat (no files): why isn't bigger always better for DB connection pools?"* | Writes **0 files** (no HTML, no `.draft`, no automatic sink writes) and answers directly in **Turn Rhythm**. |
| **Capture / Rebind / Private / Flush** | *"Save this"* · *"Switch to Obsidian"* · *"Private — don't file this session"* · *"Flush pending"* | Distills & merges non-destructively into your active Knowledge Sink, rebinds config safely, suppresses `.draft` + writes, or flushes local `pending` assets to Feishu. |

### Natural-Language Circuit Breakers

Shift depth or mode mid-conversation in plain English or Chinese:

- **Simplify:** *"Too deep—give me an everyday analogy without the jargon."* / 「太深了，换个生活类比」
- **Deepen:** *"Too shallow—skip the analogies and give me production mechanics and edge cases."* / 「太浅了，直接上底层原理」
- **Test now:** *"Quiz me now—don't give away the answer first."* / 「别讲了，直接出题考我」

---

## Zero-Dependency Installation

`zsh-learn` has **zero external runtime dependencies**—no npm packages, no build step, no background server, and no API keys. Clone the repository and copy the skill files (`SKILL.md`, `references/`, `templates/`, and the three runtime scripts `check_html_aid.py`, `check_knowledge_asset.py`, `sink_preflight.py`) into your agent harness skill directory.

```bash
# 1. Clone once locally
git clone https://github.com/Khalilzhang0825/zsh-learn.git
```

### Antigravity

```bash
# Project workspace (recommended for per-project mounting)
mkdir -p .agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .agents/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .agents/skills/zsh-learn/scripts/

# Or Global Core (~/.agents/skills/zsh-learn/)
mkdir -p ~/.agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates ~/.agents/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py ~/.agents/skills/zsh-learn/scripts/
```

### Claude Code

```bash
# Project workspace (.claude/skills/zsh-learn/) or Global (~/.claude/skills/zsh-learn/)
mkdir -p .claude/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .claude/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .claude/skills/zsh-learn/scripts/
```

### Cursor

```bash
# Project workspace (.cursor/skills/zsh-learn/ or .agents/skills/zsh-learn/) or Global (~/.cursor/skills/zsh-learn/)
mkdir -p .cursor/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .cursor/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .cursor/skills/zsh-learn/scripts/
```

### Codex

```bash
# Project workspace (.agents/skills/zsh-learn/) or Global (~/.agents/skills/zsh-learn/)
mkdir -p .agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .agents/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .agents/skills/zsh-learn/scripts/
```

> **Sandbox note (Codex `workspace-write` & restricted IDE sandboxes):** `zsh-learn` always probes `~/.config/zsh-learn/config.json` read-only first. When writes outside the working directory are blocked by the harness sandbox, it automatically offers a 1-line choice between an isolated `./.learn/<topic-slug>/` directory (with `.learn/` ignored via `.gitignore`) or staying in zero-file **Quick Mode** with a copyable `LEARN.md` snapshot.

---

## Architecture & Documentation

| Path | Role |
| :--- | :--- |
| [SKILL.md](SKILL.md) | Single-entry skill definition (`<= 220` lines), invariants, disclosed pointers, and 5-step execution loop (Step 0–4) |
| [references/pedagogy-engine.md](references/pedagogy-engine.md) | Explicit Text-Only **Quick Mode**, **Propose-First Onboarding**, **Domain Environment** routing, workspace/sandbox rules, and **Primary Source Honesty** |
| [references/progression-and-playbook.md](references/progression-and-playbook.md) | On-demand Stage 0–2 **Observable Competency Gate**, earned **Term Promotion**, pull-based spaced review, and Stage 3 `PLAYBOOK.md` distillation + sink routing |
| [references/output-and-style.md](references/output-and-style.md) | Full 5-Part & Compact **Turn Rhythm**, bounded Control-Plane Prompts, prose-only budgets, language parity, and anti-**AI Slop** replacements |
| [references/html-visual-system.md](references/html-visual-system.md) | Mandatory inline Overview SVG, WCAG AA tokens, **`Essay Flow`** vs. **`Split Lab`** router, and in-place `<concept-slug>.html` persistence |
| [references/knowledge-capture.md](references/knowledge-capture.md) | Locked first-run **Sink Binding**, three-state file routing, **Convergence Capture** + Dual-Path Lazy Catch-Up, canonical **Knowledge Asset** schema, de-AI pass, locked `sepia-write` composition, and Pending-Sync Flush |
| [references/sink-local-markdown.md](references/sink-local-markdown.md) | Zero-setup `local-markdown` (`~/zsh-learn-kb/`) & `obsidian` Sink Adapter with managed-boundary `[INV-NON-DESTRUCTIVE-MERGE]` and optional MOC updates |
| [references/sink-feishu-lark-cli.md](references/sink-feishu-lark-cli.md) | Feishu Wiki `lark-cli --as user` Sink Adapter with space + `my_library` discovery, visibility-aware Dry-Run (`[INV-NO-PUBLIC-LEAK]`), non-destructive `docx` writes, setup checklist, and Pending-Sync Flush |
| [templates/LEARN.md](templates/LEARN.md) · [templates/PLAYBOOK.md](templates/PLAYBOOK.md) | Single-console workspace schema and portable Stage 3 craft playbook starter |
| [templates/blueprint-anatomy.svg](templates/blueprint-anatomy.svg) · [templates/aid-essay-flow.html](templates/aid-essay-flow.html) · [templates/aid-split-lab.html](templates/aid-split-lab.html) | Offline zero-dependency Concept Blueprint SVG and dual-layout HTML aid starter foundations |
| [GLOSSARY.md](GLOSSARY.md) | Canonical domain terminology and `_Avoid_` vocabulary boundaries |
| [ADR-0001](docs/adr/0001-dialogue-led-html-aids.md) · [ADR-0002](docs/adr/0002-out-of-repo-lean-workspace.md) · [ADR-0003](docs/adr/0003-dual-layout-html-visual-system.md) · [ADR-0004](docs/adr/0004-html-first-unified-learning-page.md) · [ADR-0005](docs/adr/0005-knowledge-sink-adapters-and-convergence-capture.md) | Architecture Decision Records (out-of-repo workspaces, dual-layout visuals, HTML-first learning pages, and Knowledge Sink Adapters & Convergence Capture) |
| [docs/research/global-learning-methods-report.md](docs/research/global-learning-methods-report.md) | Archived cognitive science synthesis and 4-source AI × Human learning analysis |
| [evals/scenarios.md](evals/scenarios.md) · [evals/results.md](evals/results.md) · [evals/rubric.md](evals/rubric.md) | Open 20-scenario multi-domain benchmark suite (`S01`–`S14` live baseline + `S15`–`S20` pending live runs) and 5-invariant binary rubric |
| [scripts/check_seam1_eval.py](scripts/check_seam1_eval.py) · [scripts/check_html_aid.py](scripts/check_html_aid.py) · [scripts/check_knowledge_asset.py](scripts/check_knowledge_asset.py) · [scripts/sink_preflight.py](scripts/sink_preflight.py) | Zero-dependency automated Seam 1, Seam 2, Seam 3A, and Seam 3B offline contract checkers |

## License

Released under the [MIT License](LICENSE).
