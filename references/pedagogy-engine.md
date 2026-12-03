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

<!-- TICKET-02-SECTION: Reserved for Ticket 02 (Entry A/B Propose-First Onboarding, Kind/Wicked/Hybrid Domain Environment routing, out-of-repo Learning Workspace + sandbox fallback, Quick Mode -> Workspace upgrade, Primary Source Honesty). -->

---

## 4. Stage 0–2 Observable Competency Gates, Scaffold Fading, Term Promotion & Pull-Based Spaced Review

<!-- TICKET-03-SECTION: Reserved for Ticket 03 (per-sub-module Stage 0->2 Observable Competency Gates, skip-ahead & 2-stall protective fallback, Expertise Reversal scaffold fading, Brain-First Check, earned Term Promotion + In-Flight Candidates, confusable-pair interleaving, pull-based misconception spaced review). -->

---

## 5. Stage 3 Artifact Audit, PLAYBOOK.md Distillation & Community Handoff

<!-- TICKET-04-SECTION: Reserved for Ticket 04 (Stage 3 scaffold-free artifact audit, learn-taste PLAYBOOK.md anti-hallucination distillation with *inferred* + propose-then-stop, Class-level abstraction, deterministic gates over soft prose, honest Wisdom handoff to human communities). -->
