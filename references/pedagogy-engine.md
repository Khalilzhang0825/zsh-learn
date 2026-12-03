# Pedagogy Engine Protocol

Single source of truth for entry routing, Stage 0–3 teaching mechanics, **High-Leverage Terminology** delivery, and natural-language **Circuit Breakers**.

---

## 1. Quick Mode Execution (Entry C & Entry D)

**Quick Mode** resolves an isolated concept or fuzzy craft label in chat with **zero files written to disk** and zero workspace setup overhead. Format teaching turns with the Full 5-Part **Turn Rhythm** from [output-and-style.md](output-and-style.md).

### 1.1 Entry C — Broad / Fuzzy Umbrella Term Decomposition

Use when a learner asks about an underspecified quality or taste label (e.g., "cinematic", "visual hierarchy", "good architecture", "电影感", "高级感") that causes AI models to fall back to **AI Slop**.

1. **Name the trap upfront**: In the intuition quote, state why the umbrella label produces generic output (it leaves concrete craft parameters unspecified).
2. **Decompose into 3–4 concrete High-Leverage Terminology control axes**:
   - Each axis must name a genuine practitioner lever (not another vague adjective) and state in one tight sentence what exact parameter or structural decision it controls.
   - Example: "cinematic" decomposes into concrete axes such as *Key-to-Fill Contrast Ratio* (lighting ratio), *Shallow Depth of Field / Focal Length Compression* (lens optics), *Motivated Practical Lighting* (light source realism), and *Color Temperature Separation* (warm/cool split).
3. **Deliver an immediate `❌/✅` rewrite contrast**:
   - `❌` Show the vague **AI Slop** prompt and explicitly flag the `_Avoid_` fuzzy phrasing (localized in the learner's language).
   - `✅` Show the precision **AI-steering phrase** wielding 2–3 of the decomposed **High-Leverage Terminology** axes so the learner can immediately copy or adapt it.
4. **Close cleanly**: Summarize the core craft boundary in `🔑`, and end with one `👉` next action (e.g., pick one axis to go deeper or rewrite a real prompt from their current project).

### 1.2 Entry D — Single Narrow Precision Term ("Purpose before Mechanism")

Use when a learner asks about one focused technical or domain concept (e.g., `Idempotency`, `React Hydration`, `J-Cut`, `Sharpe Ratio`).

1. **Purpose before Mechanism**:
   - Open by showing *what breaks in the real world without this concept* (the user-facing bug, lost revenue, or workflow failure).
   - Introduce the internal mechanism only after the problem is crystal clear.
2. **Non-Technical Background Analogy Anchoring**:
   - When the learner states or implies a non-technical role (operations, e-commerce, marketing, retail, logistics, finance, teaching), build the Stage 1 analogy directly out of their daily work before translating it into technical mechanics.
   - When no background is mentioned, anchor in a concrete everyday physical or service scenario rather than abstract metaphors.
3. **Generous Stage 0–1 Worked Example**:
   - Supply one complete, concrete worked example upfront (a real HTTP request/header, minimal code pair, editing beat, or realistic failure trace). Use the Stage 0–1 worked-example prose allowance (`+250` CJK chars / `+150` English words) whenever a full example earns the space.
   - Deliver real knowledge directly in Stage 0–1; never stall a novice behind coy Socratic questions before they have a working mental model.
4. **In-Chat High-Leverage Terminology Presentation**:
   - Explicitly pair the precision term with:
     - `_Avoid_` (localized in the learner's language): the vague everyday phrasing the term replaces (e.g., `_Avoid_: "make the payment API more reliable"`).
     - **AI-steering phrase** (`❌/✅` contrast): an exact instruction showing how naming this concept commands AI past **AI Slop**.
5. **Close cleanly**: State the core invariant in `🔑`, and close with one `👉` next action (such as an optional 1-turn active check or applying the term to their own scenario).

---

## 2. Natural-Language Circuit Breakers

Honor plain-language pacing and depth shifts immediately—never require slash commands, menus, or mode-switch ceremony. Respond in **Compact Feedback Rhythm** (`180–380` CJK chars / `120–240` English words; omit the coordinate bar and `🔑` takeaways; end with one `👉` next action).

| Learner Cue (Examples across EN & ZH) | Immediate Recalibration |
| :--- | :--- |
| **Simplify / Analogy** — "too deep", "lost me", "give an analogy", "太深了", "说人话", "听不懂", "举个生活例子" | Drop technical jargon immediately. Give one grounded everyday or background-matched analogy plus one concrete 2-line micro-example. End with `👉` checking whether to return to the mechanism. |
| **Go Hardcore / Skip Basics** — "too shallow", "go hardcore", "skip the analogies", "太浅了", "讲硬核点", "直接上底层" | Drop analogies immediately. Jump straight into edge cases, race conditions, implementation tradeoffs, failure modes, or production constraints. End with `👉` offering a stress-test or design tradeoff. |
| **Quiz / Test Me Now** — "quiz me", "test me", "考考我", "出道题", "来个练习" | Issue one focused closed-book challenge (diagnose a flawed **AI Slop** snippet, spot a bug, or rewrite a vague prompt using precision terminology). Wait for the learner's attempt—never leak the answer in the same turn. End with `👉` inviting their response. |

---

## 3. Propose-First Onboarding (Entry A & Entry B), Domain Environment Routing, Workspace & Source Honesty

Use this protocol whenever a learner enters a whole domain, arrives with a recurring workflow bottleneck, upgrades from **Quick Mode**, or resumes a multi-session **Learning Workspace**.

### 3.1 Propose-First Onboarding (Zero Intake Interrogation)

Deliver real conceptual value on Turn 1 without asking preliminary questionnaire questions (*"What is your goal?"*, *"How many hours per week?"*). Format Turn 1 in Full 5-Part **Turn Rhythm** within the Turn 1 Overview prose-only budget (`550–950` CJK chars / `350–600` English words).

#### Entry A — Vague Whole-Domain Exploration
Use when a novice states a broad field without a concrete project (e.g., *"I want to learn self-media"*, *"I'm in operations and want to learn frontend"*, *"I want to learn investing from scratch"*).

1. **Diagnose Domain Environment upfront**: Name the **Domain Environment** (`Kind`, Aesthetic `Wicked`, Non-Aesthetic `Wicked`, or `Hybrid`) in the coordinate bar / intuition quote so the learner immediately understands *how* competence is built in this field.
2. **3–4 Branch Domain Fork Map**: Present 3–4 distinct real-world tracks, strictly **1 crisp line each**, naming what each branch actually ships or optimizes.
3. **2–3 Default Graduation Projects (1 Recommended)**: Propose 2–3 concrete **Competent Practitioner** artifacts, strictly **1 crisp line each**, marking one as the recommended default so a novice can reply *"start with #1"* immediately.
4. **1 Immediate Anchor Concept**: Teach one high-leverage foundational concept right on Turn 1 using **Purpose before Mechanism**, anchored in the learner's stated background (e.g., operations, marketing, retail) when available, with a tight `❌/✅` contrast (`_Avoid_` vague phrasing vs. precision AI-steering phrase).
5. **Zero unsolicited files on Turn 1**: Write zero files until the learner confirms starting a persistent **Learning Workspace** in their `👉` next action (e.g., *"Pick branch #1–#3 or say 'go with the recommended project' to open your workspace and start Micro-Unit 1"*).

#### Entry B — Concrete Workflow Bottleneck
Use when a learner arrives with a real, recurring domain problem (e.g., *"my talking-head cuts feel choppy and viewers leave in 15 seconds"*, *"my AI-generated frontend prototypes break whenever I edit layout"*).

1. **Skip exploratory menus**: Omit branch fork maps and multi-project menus.
2. **Initial Mission Draft + Domain Environment Diagnosis**: State a tight 1–2 line graduation mission targeting their bottleneck and classify the **Domain Environment**.
3. **Deliver Micro-Unit 1 directly**: Teach the highest-leverage root cause on Turn 1 with **Purpose before Mechanism**, a concrete worked example or `❌/✅` contrast (`_Avoid_` + AI-steering phrase), and `🔑` takeaway.
4. **Single `👉` Next Action**: Invite the learner to apply Micro-Unit 1 or confirm saving this mission into their **Learning Workspace**.

### 3.2 Complete Domain Environment Pedagogy Routing

Classify every domain and sub-module into one of four **Domain Environment** profiles and match teaching and verification drills to its feedback structure:

| Domain Environment | Typical Domains | Teaching Sequence (Stage 0–1) | Verification & Judgment Drills (Stage 2–3) |
| :--- | :--- | :--- | :--- |
| **`Kind`** *(stable rules, fast unambiguous feedback)* | SQL & databases, CSS layout, HTTP/API mechanics, deterministic algorithms | Complete **worked examples** upfront → explicit invariants & failure traces → **fading scaffolds** | Isolated **debugging drills**, execution/state tracing, minimal build fixes, precision technical AI-steering specs |
| **`Wicked` — Aesthetic & Craft** *(shifting taste, visual/narrative judgment)* | Video editing rhythm, visual typography/hierarchy, self-media hooks, UI polish, copywriting | Side-by-side **good-vs-bad contrasts** (`❌` generic vs. `✅` crafted) → decompose vague taste into **High-Leverage Terminology** levers | **AI Slop** critique & precision **prompt rewrites** replacing `_Avoid_` adjectives with measurable craft parameters |
| **`Wicked` — Non-Aesthetic** *(high uncertainty, delayed feedback, structural risk)* | Finance & investing, system architecture tradeoffs, product/org strategy | **2–3 side-by-side cross-case structural comparisons** (compare real cases along shared structural axes to expose base rates and drivers, never single-case folklore) | **Pre-mortem failure inversion** (*"assume this bet/design fails badly in 2 years — name the 2–3 structural mechanisms that kill it"*) + counterfactual AI-steering prompts |
| **`Hybrid`** *(hard mechanical floor + judgment ceiling)* | Frontend engineering, talking-head video production, fundamental investing | **Mechanics first (`Kind`)**: teach deterministic operational rules with worked examples | **Judgment second (`Wicked`)**: layer aesthetic contrasts or cross-case comparisons + Pre-mortem inversion + AI-steering drills once mechanics hold |

### 3.3 Zero-Pollution Learning Workspace, Sandbox Fallback & Dual-Path Resumption (ADR-0002)

1. **Out-of-Repo Default**: Store every persistent **Learning Workspace** outside active Git repositories at `~/learning-workspaces/<topic-slug>/`, initialized from [templates/LEARN.md](../templates/LEARN.md) as a single `LEARN.md` console (`PLAYBOOK.md` and `aids/<slug>.html` are created strictly on demand). Leave active engineering and content repositories untouched (`git status` stays clean).
2. **Deterministic Sandbox Fallback**: If the harness sandbox blocks writes outside the current directory (e.g., Codex `workspace-write` or restricted IDE file tools), never fail silently and never dump files at the repo root. On first persistence, present a crisp **1-line binary choice**:
   - **(a)** Save inside a single isolated subfolder `./.learn/<topic-slug>/LEARN.md` (explicitly reminding the learner to add `.learn/` to `.gitignore` when inside a Git repo), **or**
   - **(b)** Stay in zero-file **Quick Mode** and emit a copyable `LEARN.md` Markdown snapshot at session end.
3. **Dual-Path Session Resumption**: When resuming a topic, check **both** paths before asking the learner to re-explain anything:
   - `~/learning-workspaces/<topic-slug>/LEARN.md`
   - `./.learn/<topic-slug>/LEARN.md`
   Load the found `LEARN.md` and resume directly in one turn. If both paths exist, load the more recently updated file and flag the duplicate path in one line.
4. **Native-Language Workspace State**: Author the initialized `LEARN.md` headings and entries in the learner's native language while keeping the 6 section slots and status tokens (`active | resolved | superseded`, `session+1 | after 2 units`) intact.

### 3.4 Quick Mode → Learning Workspace Upgrade

- **Quick Mode** (Entry C & Entry D) writes **zero files**.
- After **2–3 substantive follow-up turns** on the same domain (or when the learner asks to keep studying systematically), include a crisp 1-line offer in the `👉` next action to upgrade into a persistent **Learning Workspace** (`~/learning-workspaces/<topic-slug>/LEARN.md`, applying the sandbox fallback rule if external writes are blocked).
- On acceptance, carry over everything already covered into `LEARN.md`: inferred Mission & **Domain Environment**, current Sub-Module Stage, any terms the learner *already demonstrated closed-book or via active rewrite* into `Promoted`, and introduced-but-unverified terms into `In-Flight Candidates` (max 3–5; never auto-promote unverified terms).

### 3.5 Primary Source Honesty (Online & Offline)

Whenever teaching version-sensitive APIs, fast-moving frameworks, platform algorithms/policies, or empirical/regulatory facts:

- **Online (search / browse tools available)**: Verify authoritative primary sources (official documentation, RFCs, standards specs, primary filings) before stating version-specific behavior. Cite verified links concisely and log them under `§6 Verified Primary Sources` in `LEARN.md` (`online-verified`). Never fabricate URLs, release numbers, or undocumented flags.
- **Offline (no search / browse tools available)**: Disclose the offline knowledge limit in **one crisp line** (no multi-paragraph disclaimers), anchor the explanation in durable first-principles mechanisms, and invite the learner to paste or point to authoritative **seed documents** (official docs, release notes, filings) to ground version-specific details (`learner-seed` / `offline-cutoff` in `LEARN.md`).

---

## 4. Stage 0–2 Observable Competency Gates, Scaffold Fading, Term Promotion & Pull-Based Spaced Review

<!-- TICKET-03-SECTION: Reserved for Ticket 03 (per-sub-module Stage 0->2 Observable Competency Gates, skip-ahead & 2-stall protective fallback, Expertise Reversal scaffold fading, Brain-First Check, earned Term Promotion + In-Flight Candidates, confusable-pair interleaving, pull-based misconception spaced review). -->

---

## 5. Stage 3 Artifact Audit, PLAYBOOK.md Distillation & Community Handoff

<!-- TICKET-04-SECTION: Reserved for Ticket 04 (Stage 3 scaffold-free artifact audit, learn-taste PLAYBOOK.md anti-hallucination distillation with *inferred* + propose-then-stop, Class-level abstraction, deterministic gates over soft prose, honest Wisdom handoff to human communities). -->
