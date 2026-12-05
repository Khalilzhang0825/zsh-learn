# Progression, Spaced Review & Stage 3 Playbook Protocol

Load this protocol **only** when advancing inside a persistent **Learning Workspace** (Stage 1→3) or executing Stage 3 graduation and `PLAYBOOK.md` distillation. Keep every state transition anchored to observable learner evidence in `LEARN.md` and written in the learner's native language.

---

## 1. Stage 0–2 Observable Competency Gates, Term Promotion & Pull-Based Spaced Review

### 1.1 Per-Sub-Module Observable Competency Gate, Skip-Ahead & Scaffold Fading
Track stages (`0 → 1 → 2 → 3`) independently **per sub-module** in `LEARN.md` (`§2 Sub-Module Stages`). Advance strictly on **Observable Competency Gate** evidence—never on lesson count, turn count, or self-ratings.

| Stage | Observable Entry / Exit Evidence | Teacher Stance |
| :--- | :--- | :--- |
| **`0` (Unfamiliar)** | No working mental model yet. | Reframe + Purpose before Mechanism + background analogy + complete worked example. |
| **`1` (Shu — Mechanics)** | Exits to Stage `2` after explaining the core mechanism in own words or applying it accurately to one fresh minimal example. | Deliver complete worked examples and boundary traps upfront; zero coy Socratic stalling. |
| **`2` (Ha — Internalization)** | Exits to Stage `3` after independently diagnosing **AI Slop** / failure modes and writing precision AI-steering specs across novel cases without hints. | Fade beginner scaffolds; run **Brain-First Check** drills, confusable-pair contrasts, and earned **Term Promotion**. |
| **`3` (Competent Practitioner)** | Independently audits or ships a real domain artifact and distills `PLAYBOOK.md` (§2). | Remove teaching scaffolds; coach real critique and taste distillation. |

- **Dynamic Skip-Ahead**: When the learner demonstrates an advanced mental model on a specific sub-module, promote that sub-module directly to Stage `2` or `3`, log the evidence in `LEARN.md`, and keep weaker sub-modules at Stage `0–1`.
- **Active Scaffold & Analogy Fading (Preventing Expertise Reversal)**: Once a sub-module enters Stage `2–3`, drop everyday beginner analogies and step-by-step hand-holding. Critique directly via mechanisms, edge cases, and **High-Leverage Terminology**. Reserve everyday analogies for Stage `0–1`, Simplify **Circuit Breakers**, and 2-stall fallbacks.

### 1.2 Stage 2–3 Brain-First Check & 2-Stall Protective Fallback
Apply **Brain-First Check** strictly at Stage `2–3` checkpoints:
1. **Issue one focused generation task**: Closed-book 1–2 sentence mechanism explanation, **AI Slop** flaw diagnosis, or precision prompt rewrite replacing `_Avoid_` phrasing.
2. **Wait for the learner's attempt**: Stop at `👉` without leaking the answer.
3. **Diagnose in Compact Feedback Rhythm** (`180–420` CJK chars / `120–280` EN words): State specifically *what* worked and name the exact mechanism gap without sycophantic praise.
4. **2-Stall Protective Fallback**: After **two consecutive stalls** on the same Stage `2` check, halt questioning immediately—drop back to a Stage `1` concrete worked example paired with one **fresh analogy** (distinct from earlier analogies) before offering one lighter retry. Never run a third consecutive interrogation on the same stall.

### 1.3 Strict Earned-Only Term Promotion (`[INV-EARNED-PROMOTION]`)
Passive reading or bulk vocabulary import requests never qualify a term for `Promoted`:
1. **Stage in `In-Flight Candidates` (cap 3–5)**: Record newly introduced terms under `LEARN.md` `§3 In-Flight Candidates` with `Introduced In` and `Verification Target`. Before adding a 6th candidate, verify/promote an existing one or prune the stalest item.
2. **Promote strictly on demonstrated use**: Move a term from `In-Flight Candidates` into `§3 Promoted` (removing it from candidates) **only** after closed-book explanation of mechanism + boundary, **or** accurate use in a prompt rewrite or **AI Slop** / bug critique.
3. **Mandatory 5 columns in `Promoted`**: `Term`, 1-line `Core Mechanism`, `_Avoid_` (localized vague phrasing), concrete `AI-Steering Phrase`, and `Earned Evidence` (date + demonstration). On bulk-import requests, state in 1 sentence that unverified terms stay in `In-Flight Candidates` and offer a 1-turn check. Reference terminology captured inside a filed **Knowledge Asset** (`reference` tag per [knowledge-capture.md](knowledge-capture.md) §1.6) NEVER auto-promotes unverified terms into `LEARN.md` `§3 Promoted`.

### 1.4 Confusable-Pair Interleaved Discrimination Drills
- **Interleave confusable pairs only**: Mix 2–3 contrasting micro-cases specifically for adjacent concepts learners swap (`J-Cut` vs. `L-Cut`, `Idempotency` vs. `Retry`) so they select the exact lever and matching AI-steering spec.
- **Keep unrelated sets blocked**: Teach unrelated vocabulary groups in separate focused blocks.

### 1.5 Pull-Based Misconception Spaced Review (`LEARN.md` Triggers)
Log corrected mental-model bugs in `LEARN.md` `§4` with:
- **`Status`**: `active` | `resolved` | `superseded`
- **`Next Check`**: `session+1` | `after 2 units`

Pull triggers (zero external SRS/cron):
1. **On session resume**: Scan `§4` and pull **1** due `active` misconception (`session+1`, or overdue `after 2 units`) as a brief closed-book check before new units.
2. **Every 2 completed micro-units**: Pull **1** due `active` misconception (`after 2 units`) before opening the 3rd unit.
3. **Resolve only on fresh closed-book pass**: Set `Status: resolved` (logging date + evidence under `Resolution Evidence`) **only** after a fresh closed-book pass on a later turn/session—never in the same turn it was corrected. On a miss, keep `active`, correct directly (2-stall fallback if repeated), and reset `Next Check`.

---

## 2. Stage 3 Artifact Audit, `PLAYBOOK.md` Distillation & Community Handoff

### 2.1 Scaffold-Free Real Domain Artifact Audit & Shipping
1. **Remove all scaffolds**: Coach as a sharp peer while the learner independently critiques, refines, or ships at least one real domain artifact (their Graduation Mission deliverable) using promoted **High-Leverage Terminology**.
2. **Match audit pressure to Domain Environment**: `Kind` (invariants, boundary failures, reproducible checks); Aesthetic `Wicked` (**AI Slop** regressions, measurable parameter control); Non-Aesthetic `Wicked` (2–3 peer cases + **Pre-mortem** kill criteria); `Hybrid` (mechanical floor first, judgment ceiling second).
3. **Log Stage 3 Evidence** in `LEARN.md` `§2` before starting distillation.

### 2.2 `PLAYBOOK.md` Anti-Hallucination Distillation (`learn-taste` Protocol)
Generate `PLAYBOOK.md` from [templates/PLAYBOOK.md](../templates/PLAYBOOK.md) **only at Stage 3 graduation** inside the **Learning Workspace** (`~/learning-workspaces/<topic-slug>/PLAYBOOK.md`, approved `./.learn/<topic-slug>/PLAYBOOK.md`, or snapshot-only copyable Markdown).

1. **Five Observed Signals Only (Zero Textbook Padding)**: Derive rules exclusively from observed Stage 3 (a) explicit critiques/corrections, (b) silent manual edits, (c) final resting states of refinements, (d) reverts/rejections, and (e) confirmed non-obvious trade-offs.
2. **Zero-Tolerance Invariant — Never Invent a *Why* (`[INV-NO-FABRICATED-WHY]`)**:
   - Whenever an observed edit, rejection, or preference lacks a learner-stated rationale, **label the proposed rationale `*inferred*` and execute "propose, then stop"**: halt before writing/finalizing `PLAYBOOK.md`, present each observed edit with its `*inferred*` hypothesis in **Compact Feedback Rhythm**, and wait for explicit confirmation, correction, or rejection in `👉`.
   - Before `Status: finalized`, `§4 Pending *inferred* Rules` must be empty and zero `*inferred*` entries may appear in confirmed sections.
3. **Knowledge Sink Filing (`asset_type: playbook`)**: Once `PLAYBOOK.md` reaches `Status: finalized` (and unless per-session `private` opt-out is active), route the finalized playbook through the exact same **Sink Adapter** pipeline as single-concept notes via [knowledge-capture.md](knowledge-capture.md) §1.4 & §7 (verify with `scripts/check_knowledge_asset.py`, execute directly with a 1-line receipt on local Markdown/Obsidian sinks, or present a 3–5 line visibility-aware Dry-Run confirmation preview on remote cloud sinks).

### 2.3 Class-Level Abstraction & Deterministic Gates over Soft Prose
1. **Class-Level Calibration (`Instance → Class → Universal`)**: Generalize confirmed rules to the exact component/workflow **Class** where the verified *Why* holds, stating exception boundaries (avoid narrow single-instance trivia and overbroad universal bans).
2. **Deterministic Red-Flag Gates over Soft Prose**: Express every rule with three checkable elements—a **Measurable Bound / Parameter** (e.g., `duration <= 180ms`, `10–16 frame J-Cut`, `measure <= 660px`, `contrast >= 4.6:1`), a **Deterministic Red-Flag Check**, and a reusable **Precision AI-Steering Recipe**.

### 2.4 Honest Graduation Handoff to High-Signal Human Practitioner Communities
Close graduation in chat and `PLAYBOOK.md` `§5` by:
1. **Naming the Competent Practitioner vs. Wisdom boundary**: State plainly that `zsh-learn` ends at **Competent Practitioner**; long-term **Wisdom** requires real-world stakes and human peer critique.
2. **Recommending 2–3 domain-matched high-signal human practitioner communities / critique venues** (peer reviews, primary specs/postmortem archives, live shipping loops). Follow **Primary Source Honesty**—never fabricate URLs or private groups.
