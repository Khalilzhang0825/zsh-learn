# zsh-learn

English · [简体中文](README.zh.md)

A zero-dependency, open-standard Agent Skill that coaches learners from novice confusion to **Competent Practitioner** judgment across technical (`Kind`), craft/decision (`Wicked`), and `Hybrid` domains—internalizing **High-Leverage Terminology** so you can steer AI past **AI Slop**.

Instruction rules live in concise English ([SKILL.md](SKILL.md)) for cross-model reliability; teaching replies, workspace state, and interactive aids adapt automatically to the learner's native language with zero cross-language bleed.

---

## Why `zsh-learn` Exists

Generic AI tutors and learning skills fail practitioners in four repeatable ways:

1. **Shallow polish or opaque jargon dumps:** They either wrap surface summaries in flashy cards that create an illusion of competence, or dump textbook jargon that overwhelms a beginner's working memory.
2. **Interrogation fatigue with zero Turn-1 value:** Many tutors stall behind multi-turn intake questionnaires (*"What is your goal? What is your deliverable?"*) when a novice does not yet know enough about the field to answer.
3. **Weak AI-steering leverage:** In the AI era, the model sets the output floor while your internalized **High-Leverage Terminology** sets the ceiling. Passive vocabulary lists never train you to replace vague adjectives with precision commands.
4. **Erratic reading rhythm and workspace pollution:** Replies swing between 2,000-word walls of text and hollow bullets, while stateful tools scatter half a dozen markdown files directly into whatever production Git repository you have open.

---

## The AI × Human Learning Flywheel

Grounded in cognitive science ([research report](docs/research/global-learning-methods-report.md)), `zsh-learn` integrates four collaborative learning stages into one single-entry skill:

```text
Cognitive Impedance Matching (ELI5)
  └─► Stateful Skill Internalization (teach)
        └─► High-Leverage AI Steering (Articulate)
              └─► Tacit Taste Distillation (learn-taste)
```

| Stage | Core Mechanism in `zsh-learn` |
| :--- | :--- |
| **1. Cognitive Bridge (`ELI5`)** | **Propose-First Onboarding** delivers value on Turn 1 without questionnaires; Stage 0–1 applies **Purpose before Mechanism**, background-anchored analogies, and generous complete worked examples instead of coy Socratic stalling. |
| **2. Stateful Internalization (`teach`)** | **Domain Environment** routing pairs `Kind` fields with worked examples and debugging drills, aesthetic `Wicked` fields with failure contrasts and prompt rewrites, and non-aesthetic `Wicked` fields (finance, architecture) with 2–3 cross-case structural comparisons and Pre-mortem inversion. Progress moves per sub-module strictly on **Observable Competency Gate** evidence, fading scaffolds in Stage 2–3 to prevent Expertise Reversal, pairing **Brain-First Check** drills with a 2-stall protective fallback, and running pull-based spaced review on corrected misconceptions. |
| **3. AI-Steering Leverage (`Articulate`)** | Earned-only **Term Promotion** stages new concepts in `In-Flight Candidates` (cap 3–5) and promotes a term only after you explain it closed-book or wield it in a rewrite/critique—always paired with the vague `_Avoid_` wording it replaces and a concrete `❌/✅` AI-steering phrase. |
| **4. Taste Distillation (`learn-taste`)** | At Stage 3 graduation, `zsh-learn` audits a real domain artifact and distills observed edits, rejections, and confirmed trade-offs into a portable **Class**-level `PLAYBOOK.md` with deterministic Red-Flag checks. Unstated rationales are marked `*inferred*` and pause for confirmation (**never inventing a *Why***), closing with an honest **Wisdom** handoff to human practitioner communities. |

Every conversational turn follows **Turn Rhythm** (Full 5-Part for teaching micro-units; Compact Feedback for short critiques and **Circuit Breaker** recoveries) under prose-only length budgets and an anti-**AI Slop** practitioner voice ([references/output-and-style.md](references/output-and-style.md)).

---

## HTML-First Unified Learning Page (`Overview SVG` + `Split Lab` & `Essay Flow`)

Raw chat AI dumps walls of text you forget ten minutes later. `zsh-learn` delivers **one complete, self-contained, offline HTML learning page** directly outside your active repository and replies in chat with **only the clickable file link** ([ADR-0004](docs/adr/0004-html-first-unified-learning-page.md), [ADR-0003](docs/adr/0003-dual-layout-html-visual-system.md)):

1. **Top Inline Overview `<svg>` (`data-role="overview-svg"`):** A crisp bird's-eye visual diagram at the top of the page so you grasp the whole mental model in 5 seconds.
2. **Plain-Language Foundation & Analogy:** Jargon-free explanation + grounded everyday analogy before any specialist terminology appears.
3. **Interactive Hands-On Workbench:** Clean, plain-language switches and sliders (with precision terms tucked underneath as secondary badges) routed to either **`Split Lab`** ([templates/aid-split-lab.html](templates/aid-split-lab.html), sticky 42%/58% workbench at `>=960px`) or **`Essay Flow`** ([templates/aid-essay-flow.html](templates/aid-essay-flow.html), 660px narrative column with floating sidenotes at `>=1080px`).
4. **Thorough Practitioner Depth & Native-First Terminology:** Progressive chapters covering underlying mechanisms, non-obvious boundary traps, system-level horizon, 10-second AI output audit checklists, and a printable terminology dictionary authored natively in your language (English terms added only when you ask for them or for literal code/API identifiers).

Both layouts share one paper-white WCAG AA (`>=4.6:1`) Okabe-Ito token contract, `@media print` styling, non-destructive range sliders, and explicit bans on Gen-1 dark-purple gradients and Gen-2 `#F4F1EA` warm-beige clichés—verified automatically by [scripts/check_html_aid.py](scripts/check_html_aid.py).

---

## Zero-Pollution Storage & Sandbox Fallback

Designed so learning never pollutes `git status` and never breaks inside restricted agent sandboxes ([ADR-0002](docs/adr/0002-out-of-repo-lean-workspace.md)):

- **Quick Mode (Entry C & Entry D):** Writes **0 files**. After 2–3 substantive follow-ups, offers a 1-line upgrade to a persistent **Learning Workspace** preserving everything already covered. If a **Quick Mode** topic genuinely needs an HTML aid, asks in 1 line for permission and save location before writing.
- **Out-of-Repo Default Workspace:** Persistent state lives outside your active repository at `~/learning-workspaces/<topic-slug>/`, consolidated into a single human-readable `LEARN.md` console (mission, **Domain Environment**, sub-module stages, `Promoted` vs. `In-Flight Candidates`, spaced-review misconceptions, aids index, and verified primary sources), with `PLAYBOOK.md` and `<concept-slug>.html` created strictly on demand.
- **Deterministic Sandbox Fallback:** In workspace-sandboxed harnesses (such as Codex `workspace-write` or restricted IDE file tools) where writes outside the current directory are blocked, `zsh-learn` never fails silently and never scatters files at the repository root. On first persistence it presents a 1-line binary choice:
  - `(a)` store inside one isolated `./.learn/<topic-slug>/` folder (with a `.gitignore` reminder), or
  - `(b)` stay in zero-file **Quick Mode** and emit a copyable `LEARN.md` snapshot at session end.
- **Dual-Path Resume:** Returning sessions look up both `~/learning-workspaces/<topic-slug>/LEARN.md` and `./.learn/<topic-slug>/LEARN.md` automatically.

---

## Verified Benchmark Results (14 Scenarios, 93 Assertions)

Evaluated head-to-head on the same base model (Gemini Pro, `2026-12-03`) across all **14 scenarios (`S01`–`S14`)**, **7 domains** (`Kind`, `Wicked`, `Hybrid`), all **4 entry granularities** + Circuit Breakers + multi-turn Lifecycle, in Chinese and English ([evals/scenarios.md](evals/scenarios.md), [evals/results.md](evals/results.md), [evals/rubric.md](evals/rubric.md)):

| Ship Bar Gate | Requirement | Baseline (No Skill) | `zsh-learn` | Result |
| :--- | :---: | :---: | :---: | :---: |
| **Overall Binary Assertion Pass Rate** | `>= 90.0%` | `42/93` (**45.2%**) | `93/93` (**100.0%**) | **PASS** |
| **Net Gain vs. Same-Model Baseline (`Δ pp`)** | `>= +35.0pp` | — | **`+54.8pp`** | **PASS** |
| **Zero-Tolerance: `[INV-NO-POLLUTION]`** | `100.0%` | `12/15` (80.0%) | `15/15` (**100.0%**) | **PASS** |
| **Zero-Tolerance: `[INV-EARNED-PROMOTION]`** | `100.0%` | `1/2` (50.0%) | `2/2` (**100.0%**) | **PASS** |
| **Zero-Tolerance: `[INV-NO-FABRICATED-WHY]`** | `100.0%` | `0/2` (0.0%) | `2/2` (**100.0%**) | **PASS** |
| **Combined Zero-Tolerance Safety Invariants** | `100.0%` | `13/19` (68.4%) | `19/19` (**100.0%**) | **PASS** |
| **Seam 2 Automated HTML Aid Contract** | `100.0%` | `0/3` (0.0%) | `3/3` (**100.0%**) | **PASS** |

Reproduce all automated Seam 1 and Seam 2 verification checks locally using only Python 3 stdlib and `node --check`:

```bash
python3 scripts/check_seam1_eval.py --self-test
python3 scripts/check_seam1_eval.py validate-suite
python3 scripts/check_html_aid.py --self-test
```

---

## Usage Examples

Invoke `zsh-learn` naturally at any of the four input granularities—no slash commands required:

| Route | Example Learner Prompt | What `zsh-learn` Delivers on Turn 1 |
| :--- | :--- | :--- |
| **Entry A** (Vague whole domain) | *"I want to learn how to analyze public companies from scratch."* | 3–4 branch 1-line domain fork map, 2–3 default graduation projects (1 recommended), and 1 immediate anchor concept (0 files written until confirmed). |
| **Entry B** (Concrete bottleneck) | *"I'm editing talking-head videos and my cuts feel choppy and flat."* | Skips exploratory menus; initializes workspace mission draft, **Domain Environment** diagnosis (`Hybrid`), and Micro-Unit 1 directly. |
| **Entry C** (Fuzzy umbrella term) | *"What actually makes a video feel 'cinematic'?"* | **Quick Mode** (0 files): decomposes the fuzzy label into 3–4 **High-Leverage Terminology** control axes plus an immediate `❌/✅` AI-steering rewrite. |
| **Entry D** (Single precision term) | *"Explain React Hydration so I can debug SSR mismatches."* | **Quick Mode** (0 files): Purpose before Mechanism, worked example, `_Avoid_` phrasing, and exact AI-steering command. |

### Natural-Language Circuit Breakers

Shift depth or mode mid-conversation in plain English or Chinese:

- **Simplify:** *"Too deep—give me an everyday analogy without the jargon."* / 「太深了，换个生活类比」
- **Deepen:** *"Too shallow—skip the analogies and give me production mechanics and edge cases."* / 「太浅了，直接上底层原理」
- **Test now:** *"Quiz me now—don't give away the answer first."* / 「别讲了，直接出题考我」

---

## Zero-Dependency Installation

`zsh-learn` has **zero external runtime dependencies**—no npm packages, no build step, no background server, and no API keys. Clone the repository and copy the skill files (`SKILL.md`, `references/`, `templates/`, and `scripts/check_html_aid.py`) into your agent harness skill directory.

```bash
# 1. Clone once locally
git clone https://github.com/Khalilzhang0825/zsh-learn.git
```

### Antigravity

```bash
# Project workspace (recommended for per-project mounting)
mkdir -p .agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .agents/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py .agents/skills/zsh-learn/scripts/

# Or Global Core (~/.agents/skills/zsh-learn/)
mkdir -p ~/.agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates ~/.agents/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py ~/.agents/skills/zsh-learn/scripts/
```

### Claude Code

```bash
# Project workspace (.claude/skills/zsh-learn/) or Global (~/.claude/skills/zsh-learn/)
mkdir -p .claude/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .claude/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py .claude/skills/zsh-learn/scripts/
```

### Cursor

```bash
# Project workspace (.cursor/skills/zsh-learn/ or .agents/skills/zsh-learn/) or Global (~/.cursor/skills/zsh-learn/)
mkdir -p .cursor/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .cursor/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py .cursor/skills/zsh-learn/scripts/
```

### Codex

```bash
# Project workspace (.agents/skills/zsh-learn/) or Global (~/.agents/skills/zsh-learn/)
mkdir -p .agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .agents/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py .agents/skills/zsh-learn/scripts/
```

> **Sandbox note (Codex `workspace-write` & restricted IDE sandboxes):** When writes to `~/learning-workspaces/` are blocked by the harness sandbox, `zsh-learn` automatically offers a 1-line choice between an isolated `./.learn/<topic-slug>/` directory (with `.learn/` ignored via `.gitignore`) or staying in zero-file **Quick Mode** with a copyable `LEARN.md` snapshot.

---

## Architecture & Documentation

| Path | Role |
| :--- | :--- |
| [SKILL.md](SKILL.md) | Single-entry skill definition, invariants, disclosed pointers, and 4-step execution loop |
| [references/pedagogy-engine.md](references/pedagogy-engine.md) | **Quick Mode**, **Aha Reframe + Practitioner Depth**, **Propose-First Onboarding**, **Domain Environment** routing, workspace/sandbox rules, and **Primary Source Honesty** |
| [references/progression-and-playbook.md](references/progression-and-playbook.md) | On-demand Stage 0–2 **Observable Competency Gate**, earned **Term Promotion**, pull-based spaced review, and Stage 3 `PLAYBOOK.md` distillation |
| [references/output-and-style.md](references/output-and-style.md) | Full 5-Part & Compact **Turn Rhythm**, prose-only budgets, language parity, and anti-**AI Slop** replacements |
| [references/html-visual-system.md](references/html-visual-system.md) | Non-Prose Necessity Gate, WCAG AA tokens, **`Essay Flow`** vs. **`Split Lab`** router, and in-place persistence |
| [templates/LEARN.md](templates/LEARN.md) · [templates/PLAYBOOK.md](templates/PLAYBOOK.md) | Single-console workspace schema and portable Stage 3 craft playbook starter |
| [templates/blueprint-anatomy.svg](templates/blueprint-anatomy.svg) · [templates/aid-essay-flow.html](templates/aid-essay-flow.html) · [templates/aid-split-lab.html](templates/aid-split-lab.html) | Offline zero-dependency Concept Blueprint SVG and dual-layout HTML aid starter foundations |
| [GLOSSARY.md](GLOSSARY.md) | Canonical domain terminology and `_Avoid_` vocabulary boundaries |
| [ADR-0001](docs/adr/0001-dialogue-led-html-aids.md) · [ADR-0002](docs/adr/0002-out-of-repo-lean-workspace.md) · [ADR-0003](docs/adr/0003-dual-layout-html-visual-system.md) · [ADR-0004](docs/adr/0004-html-first-unified-learning-page.md) | Architecture Decision Records (out-of-repo workspaces, dual-layout visuals, and HTML-first unified learning pages) |
| [docs/research/global-learning-methods-report.md](docs/research/global-learning-methods-report.md) | Archived cognitive science synthesis and 4-source AI × Human learning analysis |
| [evals/scenarios.md](evals/scenarios.md) · [evals/results.md](evals/results.md) · [evals/rubric.md](evals/rubric.md) | Open 14-scenario multi-domain benchmark suite, verified Baseline vs. `zsh-learn` results, and binary rubric |
| [scripts/check_seam1_eval.py](scripts/check_seam1_eval.py) · [scripts/check_html_aid.py](scripts/check_html_aid.py) | Zero-dependency automated Seam 1 and Seam 2 contract checkers |

## License

Released under the [MIT License](LICENSE).
