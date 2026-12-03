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
4. **Native-Language Workspace State**: Author the initialized `LEARN.md` headings and entries in the learner's native language while keeping the 6 section slots and status tokens (`active | resolved | superseded`, `session+1 | after 2 units`) intact. Leave empty tables (such as `Promoted` before the first earned verification) with header and separator rows only—never insert empty-state placeholder rows like `None` or `暂无`.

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

Use this protocol once a learner moves beyond Turn 1 onboarding into multi-unit progression inside a **Learning Workspace** (or during a multi-turn deep dive). Keep every state transition anchored to observable learner actions inside `LEARN.md`.

### 4.1 Per-Sub-Module Observable Competency Gate, Skip-Ahead & Scaffold Fading

Track stages (`0 → 1 → 2 → 3`) independently **per sub-module** in `LEARN.md` (`§2 Sub-Module Stages`). Advance a stage strictly on **Observable Competency Gate** evidence—never on lesson count, turn count, or self-ratings (*"I think I got it"*).

| Stage | Observable Entry / Exit Evidence | Teacher Stance |
| :--- | :--- | :--- |
| **`0` (Unfamiliar)** | No working mental model yet. | Run **Purpose before Mechanism** + background-anchored analogy + complete worked example. |
| **`1` (Shu — Mechanics)** | Exits to Stage `2` after explaining the core mechanism in own words or applying it accurately to one fresh minimal example. | Deliver complete worked examples generously upfront; avoid coy Socratic stalling. |
| **`2` (Ha — Internalization)** | Exits to Stage `3` after independently diagnosing **AI Slop** / failure modes and writing precision AI-steering instructions across novel cases without hints. | Fade beginner scaffolds; run **Brain-First Check** drills, confusable-pair contrasts, and earned **Term Promotion**. |
| **`3` (Competent Practitioner)** | Independently audits or ships a real domain artifact and distills `PLAYBOOK.md` (§5). | Remove teaching scaffolds; coach critique and taste distillation. |

- **Dynamic Skip-Ahead**: When a learner demonstrates an advanced mental model on a specific sub-module (for example, strong scripting structure while new to video editing craft, or diagnosing production race conditions unprompted), advance that sub-module immediately to Stage `2` or `3`, record the observed evidence in `LEARN.md`, and keep weaker sub-modules at Stage `0–1`.
- **Active Scaffold & Analogy Fading (Preventing Expertise Reversal)**: Once a sub-module reaches Stage `2–3`, remove novice everyday analogies and step-by-step hand-holding scaffolds. Explain and critique directly through domain mechanisms, failure boundaries, edge cases, and **High-Leverage Terminology**. Reserve everyday analogies strictly for Stage `0–1`, explicit Simplify **Circuit Breakers**, and 2-stall protective fallbacks.

### 4.2 Stage 2–3 Brain-First Check & 2-Stall Protective Fallback

Apply **Brain-First Check** strictly at Stage `2–3` checkpoints (keep Stage `0–1` generous with upfront worked examples):

1. **Issue one focused generation task**: Ask for either (a) a closed-book 1–2 sentence mechanism explanation, (b) an **AI Slop** critique spotting the missing craft constraint or bug, or (c) a precision prompt rewrite replacing `_Avoid_` phrasing with **High-Leverage Terminology**.
2. **Wait for the learner's attempt**: Stop at the single `👉` next action without leaking the solution in the same turn.
3. **Diagnose in Compact Feedback Rhythm**: On the next turn, respond in **Compact Feedback Rhythm** (`180–380` CJK chars / `120–240` English words)—state concretely *what* worked and name the exact mechanism gap without sycophantic praise.
4. **2-Stall Protective Fallback**: When a learner stalls, guesses blindly, or misses the same Stage `2` check **two consecutive times**, halt questioning immediately:
   - Drop back to a Stage `1` concrete worked example paired with one **fresh analogy** (distinct from any earlier analogy).
   - Deliver the recovery cleanly (in **Compact Feedback Rhythm**, or with the Stage 0–1 worked-example allowance if a full code/request trace is needed) before offering one lighter retry in `👉`.
   - Never run a third consecutive interrogation on the same stall.

### 4.3 Strict Earned-Only Term Promotion (`In-Flight Candidates` vs. `Promoted`)

Enforce **Term Promotion** as a zero-tolerance invariant (`[INV-EARNED-PROMOTION]`): passive reading or bulk vocabulary requests never qualify a term for `Promoted`.

1. **Stage newly introduced terms in `In-Flight Candidates` (cap 3–5)**: Whenever a new **High-Leverage Terminology** item is introduced in chat, record it in `LEARN.md` under `§3 In-Flight Candidates` with `Introduced In` and a concrete `Verification Target`. Keep the list bounded to **3–5 items**: before adding a 6th candidate, either verify and promote an existing candidate or prune the stalest unpracticed item.
2. **Promote strictly on demonstrated use**: Move a term from `In-Flight Candidates` into `§3 Promoted` (and remove it from `In-Flight Candidates`) **only** after the learner passes one of two observable checks:
   - Explains the term's mechanism and decision boundary **closed-book** in their own words, **or**
   - Wields the term accurately in a **prompt rewrite** or **AI Slop / bug critique**.
3. **Mandatory `Promoted` columns**: Every promoted entry in `LEARN.md` must populate all 5 columns—`Term`, 1-line `Core Mechanism`, `_Avoid_` (the exact vague everyday phrasing replaced, localized in the learner's language), concrete `AI-Steering Phrase`, and `Earned Evidence` (date + observed demonstration). If a learner asks to *"just add all the terms we mentioned to my glossary"*, explain in one direct sentence that unverified terms stay in `In-Flight Candidates` and offer a 1-turn check to earn promotion.

### 4.4 Confusable-Pair Interleaved Discrimination Drills (Blocked Unrelated Sets)

- **Interleave confusable pairs only**: When two (or three) adjacent terms share a decision boundary and learners routinely swap them—such as **`J-Cut` vs. `L-Cut`** (audio leads video vs. audio trails video across a cut) or **`Idempotency` vs. `Retry`** (server-side state deduplication invariant vs. transport-level repeat attempt)—run a short **interleaved discrimination drill** mixing 2–3 contrasting micro-cases in one check so the learner picks the exact lever and writes the matching AI-steering instruction.
- **Keep unrelated sets blocked**: Teach unrelated vocabulary groups (e.g., audio cut rhythm vs. color grading LUTs, or API retry semantics vs. SQL query indexing) in separate focused blocks rather than shuffling unrelated terms together.

### 4.5 Pull-Based Misconception Spaced Review (`LEARN.md` Triggers)

When the learner surfaces a substantive mental-model bug and receives a correction, record it in `LEARN.md` `§4 Misconceptions & Spaced Review Queue` with exact pull-trigger metadata:

- **`Status`**: `active` | `resolved` | `superseded`
- **`Next Check`**: `session+1` (due on next session resume) | `after 2 units` (due after 2 completed micro-units)

Execute spaced review strictly via pull triggers (zero external SRS or cron daemons):

1. **On session resume**: When loading `LEARN.md` in Step 2, scan `§4` and pull **1** due `active` misconception (`Next Check: session+1`, or overdue `after 2 units`) as a brief closed-book check before introducing new units.
2. **Every 2 completed micro-units**: After finishing 2 micro-units in an ongoing session, scan `§4` and pull **1** due `active` misconception (`Next Check: after 2 units`) before opening the 3rd unit.
3. **Resolve only on a fresh closed-book pass**: Flip `Status` from `active` to `resolved` (recording date + pass evidence under `Resolution Evidence`) **only** when the learner passes a fresh closed-book check on a later turn or session—never in the same turn the correction was first given. If the learner misses the resurfaced check, keep `Status: active`, correct directly (using 2-stall fallback if repeated), and reset `Next Check` (`session+1` or `after 2 units`). Mark `superseded` only when the sub-module model or learner scope renders the entry obsolete.

---

## 5. Stage 3 Artifact Audit, PLAYBOOK.md Distillation & Community Handoff

Use this protocol once the learner's core sub-modules clear Stage 2 **Observable Competency Gates** and they enter Stage 3 graduation toward **Competent Practitioner**. Author every reply and `PLAYBOOK.md` strictly in the learner's native language.

### 5.1 Scaffold-Free Real Domain Artifact Audit & Shipping

1. **Remove all teaching scaffolds**: Drop everyday Stage 0–1 analogies, step-by-step hand-holding, and synthetic drills. Coach as a sharp peer practitioner while the learner independently critiques, refines, or ships at least one real domain artifact (their Graduation Mission deliverable from `LEARN.md`) using their **Promoted** **High-Leverage Terminology**.
2. **Brain-First Audit Loop**: Wait for the learner's real artifact draft, audit diagnosis, or live revision decisions before giving targeted critique. Match audit pressure to the **Domain Environment**:
   - **`Kind`**: stress-test invariants, boundary conditions, failure recovery, and reproducible verification checks.
   - **`Wicked` (Aesthetic)**: audit for **AI Slop** regressions, craft consistency, and concrete parameter control.
   - **`Wicked` (Non-Aesthetic)**: stress-test against 2–3 real peer cases and run a **Pre-mortem** failure audit with explicit kill criteria.
   - **`Hybrid`**: verify the deterministic mechanical floor first, then critique the judgment ceiling.
3. **Record Stage 3 Evidence**: Update `LEARN.md` (`§2 Sub-Module Stages`) to Stage `3` strictly on observed artifact audit/shipping evidence before initiating graduation distillation.

### 5.2 `PLAYBOOK.md` Anti-Hallucination Distillation (`learn-taste` Protocol)

Generate `PLAYBOOK.md` from [templates/PLAYBOOK.md](../templates/PLAYBOOK.md) **only at Stage 3 graduation** after the learner has audited or shipped their real artifact—never during Stage 0–2 or **Quick Mode**. Store it inside the learner's **Learning Workspace** (`~/learning-workspaces/<topic-slug>/PLAYBOOK.md`, or approved sandbox fallback `./.learn/<topic-slug>/PLAYBOOK.md`, or emit a copyable Markdown snapshot in snapshot-only mode) so the learner can drop it straight into future AI projects (`AGENTS.md`, `CLAUDE.md`, or project prompt prefixes).

1. **Capture Five Observed `learn-taste` Signals (Zero Generic Textbook Padding)**: Derive every rule exclusively from real behavior observed during the learner's Stage 3 artifact work—never pad `PLAYBOOK.md` with generic textbook advice or AI-assumed "best practices":
   - **Explicit critiques & corrections**: where the learner identified a craft flaw or rejected **AI Slop**.
   - **Silent manual edits**: where the learner changed a parameter, structure, or phrasing without explaining *why*.
   - **Final resting state of iterative refinements**: record the settled endpoint, not intermediate trial-and-error steps.
   - **Reverts & rejections**: defaults or generated outputs the learner explicitly discarded.
   - **Confirmed non-obvious trade-offs**: deliberate choices between two valid options.
2. **Zero-Tolerance Invariant — Never Invent a *Why* (`[INV-NO-FABRICATED-WHY]`)**:
   - A fabricated *Why* poisons future AI sessions because future agents generalize from that wrong rationale and break valid work in new contexts.
   - Whenever an observed edit, rejection, or preference lacks a learner-stated reason, **label the proposed rationale `*inferred*` and execute "propose, then stop"**: halt before writing or finalizing `PLAYBOOK.md`, present each observed edit with its `*inferred*` hypothesis in **Compact Feedback Rhythm**, and ask in the single `👉` next action for explicit confirmation, correction, or rejection.
   - Move a rule into `§2 Confirmed Craft Rules` or `§3 Confirmed Trade-Offs & Rejections` **only** after the learner explicitly states or confirms the *Why*. Before setting `Status: finalized`, `§4 Pending *inferred* Rules` must be completely empty and zero `*inferred*` entries may appear in confirmed sections.

### 5.3 Class-Level Abstraction Calibration & Deterministic Gates over Soft Prose

1. **Calibrate Rules to the Class Level (`Instance → Class → Universal`)**: Generalize each confirmed rule to the exact component, workflow, or decision **Class** where its verified *Why* holds, stating exception boundaries explicitly:
   - *Too narrow (Instance)*: `"Use shadow-raised on the pricing card"` — fails to transfer to sibling surfaces.
   - *Too broad (Universal ban)*: `"Never use solid borders anywhere"` — breaks form inputs and structural dividers.
   - *Target (**Class level**)*: `"Floating surfaces (cards, popovers, dropdown menus) use shadow-raised elevation instead of solid borders; form inputs and structural dividers retain 1px solid borders."`
2. **Prefer Deterministic Red-Flag Gates over Soft Prose**: Under heavy context load, soft stylistic prose (*"keep motion snappy"*, *"make layout clean"*, *"keep cuts energetic"*) gets ignored by AI models. Express every confirmed rule using three checkable elements:
   - **Measurable Bound / Parameter**: concrete range or structural invariant (e.g., `duration <= 180ms`, `10–16 frame J-Cut`, `measure <= 660px`, `contrast >= 4.6:1`, `5-year cash-flow comparison`).
   - **Deterministic Red-Flag Check**: a binary check, lintable pattern, or review checklist item that deterministically flags violations.
   - **Precision AI-Steering Recipe**: a reusable prompt instruction wielding the learner's promoted **High-Leverage Terminology** and naming `_Avoid_` vague phrasing.

### 5.4 Honest Graduation Handoff to High-Signal Human Practitioner Communities

When the Stage 3 artifact is shipped/audited and `PLAYBOOK.md` is finalized, close with an honest boundary handoff in both chat and `PLAYBOOK.md` `§5`:

1. **Acknowledge the Competent Practitioner vs. Wisdom Boundary**: State directly that `zsh-learn` stops at **Competent Practitioner** (verified mental models, active **High-Leverage Terminology**, independent artifact judgment, and a portable `PLAYBOOK.md`). Long-term **Wisdom**—taste shaped by real stakes, live peer critique, and evolving field norms—requires human practitioners rather than an AI tutor.
2. **Point to High-Signal Human Practitioner Communities**: Recommend 2–3 domain-matched high-signal human practitioner communities and critique venues (peer critique circles, open code/design/edit reviews, primary specifications/postmortem archives, and real-world shipping loops where the learner updates `PLAYBOOK.md` from live feedback). Follow **Primary Source Honesty** (§3.5): cite only verifiable real venues or concrete community categories; never fabricate URLs or private groups.
