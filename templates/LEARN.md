# LEARN: <Topic Title>

<!--
Single-console Learning Workspace state (ADR-0002).
- Default path: ~/learning-workspaces/<topic-slug>/LEARN.md
- Sandbox fallback path: ./.learn/<topic-slug>/LEARN.md (remind learner to add `.learn/` to `.gitignore`)
- Native-language rule: When initializing for a learner, author all headings and entries in the learner's native language while preserving these exact 6 section slots and status tokens.
- Empty-table rule: Whenever a table has zero real rows yet (e.g., `Promoted`, `Misconceptions`, `Aids Index`, `Verified Primary Sources`), keep ONLY the header and separator rows — never insert empty-state placeholder rows like `None`, `N/A`, `TBD`, or `暂无`.
-->

- **Topic Slug:** `<topic-slug>`
- **Storage Mode:** `out-of-repo (~/learning-workspaces/<topic-slug>/)` <!-- or: local-sandbox (./.learn/<topic-slug>/) | snapshot-only -->
- **Last Updated:** `<YYYY-MM-DD>`
- **Current Focus:** `<Active Sub-Module & Micro-Unit>`

---

## 1. Mission & Domain Environment

- **Graduation Mission (Competent Practitioner Artifact):** `<Concrete real-world deliverable or audit target>`
- **Learner Background & Analogy Anchor (Stage 0–1 only):** `<Stated role/domain background; fade analogies in Stage 2–3>`
- **Domain Environment:** `<Kind | Wicked (Aesthetic) | Wicked (Non-Aesthetic) | Hybrid>`
- **Pedagogy Route:** `<e.g., Kind mechanics first via worked examples -> Wicked good-vs-bad contrasts & AI Slop rewrites | Non-Aesthetic Wicked cross-case structural comparisons + Pre-mortem inversion>`
- **Selected Branch / Bottleneck:** `<Chosen fork from Entry A or concrete problem from Entry B>`

---

## 2. Sub-Module Stages

<!--
Stage scale (Observable Competency Gate — advance strictly on demonstrated evidence, never lesson count or self-rating):
0 = Unfamiliar | 1 = Shu (worked examples & mechanics) | 2 = Ha (active judgment, Brain-First Check, scaffold fading) | 3 = Competent Practitioner (scaffold-free artifact audit & PLAYBOOK.md)
-->

| Sub-Module | Domain Env | Stage (`0–3`) | Observable Competency Gate Evidence | Next Unlock |
| :--- | :--- | :---: | :--- | :--- |
| `<Sub-Module 1>` | `<Kind / Wicked / Hybrid>` | `1` | `<Observed learner explanation, critique, or build evidence>` | `<Next concrete gate>` |

---

## 3. High-Leverage Terminology

### Promoted

<!-- Earned-only glossary (Term Promotion): move a term here ONLY after closed-book explanation or accurate prompt/critique use. Never pre-populate unverified vocabulary, and leave the table empty (header + separator only, zero placeholder rows like `None` or `暂无`) until a term is earned. -->

| Term | Core Mechanism (1 line) | `_Avoid_` (Vague Phrasing Replaced) | AI-Steering Phrase | Earned Evidence |
| :--- | :--- | :--- | :--- | :--- |
| `<Promoted Term>` | `<Exact lever or invariant>` | `_Avoid_: "<vague adjective or phrase>"` | `"<Precision instruction commanding AI>"` | `<Date + how learner demonstrated use>` |

### In-Flight Candidates

<!-- Staging area capped at 3–5 unverified terms recently introduced in chat. Promote once actively verified, or prune stale items. -->

| Term | Introduced In | Verification Target |
| :--- | :--- | :--- |
| `<Candidate Term>` | `<Micro-Unit / Date>` | `<Closed-book explanation / AI Slop critique / Prompt rewrite>` |

---

## 4. Misconceptions & Spaced Review Queue

<!--
Pull-based spaced review triggers:
- Status: active | resolved | superseded
- Next Check: session+1 | after 2 units
Pull 1 due `active` item on session resume or after every 2 completed micro-units; mark `resolved` ONLY after a fresh closed-book pass.
-->

| ID | Sub-Module | Misconception -> Corrected Model | Status (`active \| resolved \| superseded`) | Next Check (`session+1 \| after 2 units`) | Resolution Evidence |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `M1` | `<Sub-Module>` | `<Old mental-model bug> -> <Verified mechanism>` | `active` | `session+1` | `<Pending fresh closed-book pass>` |

---

## 5. Interactive Teaching Aids Index

<!-- Generated strictly on demand when static prose fails the Non-Prose Necessity Gate. Update existing files in place (zero v2/final copies). -->

| Concept | File Path | Layout (`Essay Flow \| Split Lab`) | Purpose | Last Updated |
| :--- | :--- | :---: | :--- | :---: |
| `<Concept>` | `<concept-slug>.html` | `<Essay Flow \| Split Lab>` | `<Dynamic mechanism / AI Slop workbench / lookup>` | `<YYYY-MM-DD>` |

---

## 6. Verified Primary Sources

<!-- Primary Source Honesty: cite verified authoritative docs when online; record 1-line offline cutoff + learner-supplied seed docs when offline. -->

| Source / Authoritative Doc | URL or Seed-Doc Ref | Provenance (`online-verified \| offline-cutoff \| learner-seed`) | Verified Date | Key Grounding Note |
| :--- | :--- | :---: | :---: | :--- |
| `<Official spec, RFC, primary textbook, or seed doc>` | `<https://... or local/pasted ref>` | `online-verified` | `<YYYY-MM-DD>` | `<What concrete claim or API this grounds>` |
