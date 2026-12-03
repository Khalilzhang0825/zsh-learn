# PLAYBOOK: <Topic Title>

<!--
Portable Stage 3 graduation playbook (ADR-0002 & learn-taste anti-hallucination distillation).
- Generated ONLY at Stage 3 graduation after auditing or shipping a real domain artifact.
- Stored in the learner's Learning Workspace: ~/learning-workspaces/<topic-slug>/PLAYBOOK.md
  (or approved sandbox fallback ./.learn/<topic-slug>/PLAYBOOK.md, or emitted as a copyable Markdown snapshot).
- Portable reuse: drop directly into future AI projects (AGENTS.md, CLAUDE.md, or project prompt prefix).
- Native-language rule: author all headings and entries in the learner's native language while preserving these exact 5 numbered section slots, the `*inferred*` marker for any unconfirmed rationale, and Status tokens (`draft-pending-confirmation | finalized`).
- Zero-tolerance invariant [INV-NO-FABRICATED-WHY]: every Confirmed rule and trade-off MUST trace to observed Stage 3 edits, critiques, rejections, or confirmed choices with a learner-stated or explicitly confirmed Why. Section 4 MUST be empty before flipping Status to `finalized`.
-->

- **Topic Slug:** `<topic-slug>`
- **Graduation Date:** `<YYYY-MM-DD>`
- **Domain Environment:** `<Kind | Wicked (Aesthetic) | Wicked (Non-Aesthetic) | Hybrid>`
- **Status:** `finalized` <!-- Use `draft-pending-confirmation` only while awaiting learner confirmation on Section 4; switch to `finalized` once Section 4 is empty. -->

---

## 1. Context & Graduation Artifact

- **Audited / Shipped Graduation Artifact:** `<Real artifact independently critiqued, refined, or shipped in Stage 3>`
- **Target AI-Collaboration Reuse Scope:** `<Where and when future AI agents should load this playbook (e.g., UI component PRs, video edit scripts, investment memos)>`
- **Promoted High-Leverage Terminology Carried Forward:** `<Key promoted terms from LEARN.md actively wielded during the Stage 3 audit>`

---

## 2. Confirmed Craft Rules (Class-Level)

<!--
Calibration rules:
- Scope at the Class level (component, workflow, or decision class) — neither single-instance trivia nor overbroad universal bans.
- Express standards as measurable bounds, parameter ranges, and deterministic Red-Flag checks over soft prose.
- Every Verified Why must be learner-stated or explicitly confirmed after propose-then-stop (zero `*inferred*` entries allowed here).
-->

| Rule ID | Class Scope | Confirmed Rule & Measurable Bound | Verified Why (Learner-Stated / Confirmed) | Deterministic Red-Flag Check | AI-Steering Recipe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `R1` | `<Component / workflow / decision class + explicit exception boundary>` | `<Concrete rule + numeric bound or structural invariant>` | `<Date + learner-stated or confirmed rationale from observed edit>` | `<Checkable red-flag condition, lint rule, or binary audit check>` | `"<Precision instruction using promoted High-Leverage Terminology; _Avoid_ vague adjectives>"` |

---

## 3. Confirmed Trade-Offs & Rejections

<!--
Capture observed reverts, rejected AI Slop patterns, and deliberate non-obvious trade-offs from the Stage 3 artifact audit.
Record the final resting state of iterative tweaks rather than intermediate trial steps.
-->

| Rejected / Reverted Pattern | Chosen Alternative | Verified Why (Learner-Stated / Confirmed) | Observed Source |
| :--- | :--- | :--- | :--- |
| `<Specific pattern, default, or AI Slop failure rejected during audit>` | `<Confirmed replacement or boundary>` | `<Date + learner-stated or confirmed trade-off rationale>` | `<Stage 3 audit edit / critique reference>` |

---

## 4. Pending `*inferred*` Rules (Propose-Then-Stop Gate)

<!--
PROPOSE-THEN-STOP GATE ([INV-NO-FABRICATED-WHY]):
- Place any observed edit or preference whose Why was NOT stated by the learner here marked `*inferred*`.
- Stop and ask the learner to confirm, correct, or drop each item before writing it into Section 2 or Section 3.
- This table MUST be completely empty before setting Status to `finalized`.
-->

| Observed Edit / Choice | Proposed Rationale (`*inferred*`) | Confirmation Status |
| :--- | :--- | :--- |
| `<Observed silent edit or choice>` | `*inferred*`: `<Tentative hypothesis awaiting explicit confirmation>` | `pending-confirmation` |

---

## 5. Post-Graduation Practitioner Communities (Wisdom Handoff)

<!--
Honest graduation boundary:
zsh-learn coaches a learner to the Competent Practitioner bar (mental models, High-Leverage Terminology, independent artifact audit, and portable PLAYBOOK.md).
Long-term Wisdom — evolving taste under real stakes, live peer critique, and production/market feedback — belongs to high-signal human practitioner communities.
Never fabricate URLs or private group names; recommend real, verifiable community types, primary venues, and critique loops matched to the learner's domain.
-->

- **Competent Practitioner Boundary:** `<1–2 lines stating what is now verified vs. why long-term Wisdom requires human peer feedback and real-world stakes>`
- **High-Signal Peer Critique Communities:** `<2–3 concrete domain-matched practitioner forums, open critique circles, guild reviews, or working groups>`
- **Primary Specs & Practitioner Literature:** `<Authoritative ongoing references, RFCs, postmortem archives, or domain journals to follow>`
- **Real-World Shipping & Feedback Loop:** `<Concrete cadence for shipping real work, gathering live audience/user/production feedback, and pruning or updating this PLAYBOOK.md>`
