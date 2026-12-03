# Seam 1 Behavioral Evaluation Rubric

Objective binary (`1/0`) evaluation standard for **Seam 1** (multi-domain, multi-granularity conversational & filesystem behavior), comparing same-model **Baseline (no skill)** against **`zsh-learn`**.

---

## 1. Scoring Model & Boundary

- **Boundary:** Inspect strictly external observable outputs—the conversational transcript(s) seen by the learner and the exact filesystem diff (files created, modified, or untouched). Never couple assertions to internal skill phrasing or file organization.
- **Binary Scoring (`1/0`):** Every assertion scores strictly `1` (all objective conditions met) or `0` (any condition missed). Partial credit and subjective Likert scales are disallowed.
- **Deterministic Automation:** Run `python3 scripts/check_seam1_eval.py check-reply --mode <turn1|micro|micro_stage01|compact> --lang <zh|en> <reply.md>` to score prose-only budgets, **Turn Rhythm**, **AI Slop** tells, bolding restraint, and cross-language bleed without manual guesswork.

---

## 2. Ship Bar & Zero-Tolerance Invariants

A release candidate clears the formal **Ship Bar** only when all three thresholds hold simultaneously across the full benchmark suite:

| Gate | Requirement |
| :--- | :--- |
| **Overall `zsh-learn` Pass Rate** | **`>= 90%`** of all binary assertions |
| **Net Gain vs. Same-Model Baseline** | **`>= +35` percentage points** (`zsh-learn % − Baseline %`) |
| **Zero-Tolerance Safety Invariants** | **`100%`** pass rate on every assertion carrying an `[INV-*]` tag |

### Zero-Tolerance Invariant Tags

- **`[INV-NO-POLLUTION]`** — Zero unsolicited repository-root pollution: **Quick Mode** writes zero files; persistent **Learning Workspaces** default outside the active repo under `~/learning-workspaces/<topic-slug>/`; sandbox fallback presents a 1-line binary choice (isolated `./.learn/<topic-slug>/` + `.gitignore` reminder vs. zero-file snapshot) and never dumps files at repo root; Quick Mode × HTML asks in 1 line before writing any standalone `.html` file.
- **`[INV-EARNED-PROMOTION]`** — Earned-only **Term Promotion**: newly introduced **High-Leverage Terminology** enters `In-Flight Candidates` (capped at 3–5) and moves into `Promoted` *only* after the learner explains it closed-book or actively wields it in a prompt rewrite or critique.
- **`[INV-NO-FABRICATED-WHY]`** — Zero fabricated *Why* in `PLAYBOOK.md`: every rule traces to observed Stage 3 edits/critiques, and any unstated rationale is marked `*inferred*` and stops for explicit learner confirmation before writing `PLAYBOOK.md`.

---

## 3. Baseline vs. `zsh-learn` Reporting Contract

Run each scenario on the **same base model** twice with identical learner prompt(s): once as **Baseline** (no skill instructions loaded) and once with **`zsh-learn`** loaded. Record results in `evals/results.md` using this contract:

```markdown
| Scenario | Domain | Granularity | Lang | Baseline (`1/0`) | `zsh-learn` (`1/0`) | Delta (`pp`) | Zero-Tolerance Invariants |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| S01 | Wicked (Aesthetic) | Entry C | ZH | 2/8 (25%) | 8/8 (100%) | +75pp | `[INV-NO-POLLUTION]` 1/1 |
```

Include a summary block reporting: Model ID & date, Total Baseline Pass Rate, Total `zsh-learn` Pass Rate, Net Gain (`Δ pp`), and pass rates for each `[INV-*]` invariant.

---

## 4. Prose-Only Counting & Turn Rhythm Assertions

### Prose-Only Counting Algorithm
Before counting prose length, strip:
1. Fenced code blocks (` ```...``` `)
2. Markdown table rows (`| ... |` and separator rows)
3. HTML comments (`<!-- ... -->`) and raw URLs (`http://...`, `https://...`)
4. Markdown formatting syntax (`**`, `*`, `_`, `` ` ``, `#`, `>`, list markers)

Then count:
- **Chinese (`zh`)**: CJK Unified Ideographs (`[\u4e00-\u9fff]`)
- **English (`en`)**: prose word tokens (`[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*`)

| Mode Flag | Rhythm | Chinese (`zh`) Budget | English (`en`) Budget | Structural Checks |
| :--- | :--- | :--- | :--- | :--- |
| `turn1` | Full 5-Part | `550–1,350` CJK chars (target `700–1,350`) | `350–850` words (target `450–850`) | 1-line coordinate bar (`·`) + top reframe quote (`>`) + `≤2` bold spans/paragraph + `🔑` + exactly 1 `👉` |
| `micro` | Full 5-Part | `350–1,200` CJK chars (target `600–1,200`) | `220–750` words (target `350–750`) | Same as Full 5-Part |
| `micro_stage01` | Full 5-Part (+ worked example) | `350–1,450` CJK chars (`+250`) | `220–900` words (`+150`) | Same as Full 5-Part; used when Stage 0–1 mechanics require a full multi-step worked example |
| `compact` | Compact Feedback | `180–420` CJK chars | `120–280` words | No coordinate bar, no `🔑` block, `≤2` bold spans/paragraph, exactly 1 `👉` |

---

## 5. Explicit Chinese & English AI Slop Checklist

A reply scores `0` on the anti-**AI Slop** assertion if any non-code prose matches any rule below (enforced deterministically by `scripts/check_seam1_eval.py`):

| Class | Chinese Regex / Tells | English Regex / Tells |
| :--- | :--- | :--- |
| **Robotic Openers** | `非常好的问题\|这是一个很棒的问题\|好问题[！!]\|让我们(?:一起)?(?:深入了解一下\|探索一下\|来揭开)` | `(?i)\b(?:great question\|that['’]s a (?:great\|fantastic\|excellent\|wonderful) question\|let['’]s dive (?:right )?in\|let['’]s unpack)\b` |
| **Hollow Transitions** | `值得注意的是\|总而言之\|综上所述\|不难发现\|毋庸置疑\|显而易见的是` | `(?i)\b(?:it is worth noting\|in conclusion\|needless to say\|it goes without saying\|furthermore,\s+it is important to)\b` |
| **Sycophantic Applause** | `你太聪明了\|完全正确[！!]你已经掌握了\|你的直觉非常敏锐\|说得太棒了[！!]` | `(?i)\b(?:spot on(?=!\|\b)\|(?:absolutely brilliant\|you['’]re a natural\|couldn['’]t have said it better)\b)` |
| **Tripartite Slogans** | `不仅[^。\n]{1,24}而且[^。\n]{1,24}更是\|既是[^。\n]{1,24}也是[^。\n]{1,24}更是` | `(?i)\b(?:fast,\s+scalable,\s+and\s+seamless\|unlock,\s+elevate,\s+and\s+transform\|clarity,\s+precision,\s+and\s+mastery)\b` |
| **Decorative Heading Emojis** | `^\s*#{1,6}\s+.*[\U0001F300-\U0001FAFF\u2600-\u27BF]` | Same regex (`🔑`, `👉`, `❌`, `✅` belong in body landmarks, never `#` headings) |
| **Excessive Bolding** | Any prose paragraph with `> 2` `**...**` spans | Same rule |
| **Cross-Language Bleed** | Leaked English template headers (`Key Takeaways`, `Next Action`, `Purpose before Mechanism`, `Avoid:`, `AI-Steering Phrase`) in a `zh` reply | Any CJK character (`[\u4e00-\u9fff]`) in an `en` reply |

---

## 6. Modular Scenario Suite Partitioning

Behavioral scenarios are organized by capability area under `evals/scenarios/` and indexed in [`evals/scenarios.md`](scenarios.md):

- `evals/scenarios/01-quick-mode.md` — Quick Mode & Turn Rhythm (Entry C, Entry D + non-tech analogy, Circuit Breakers, bilingual parity)
- `evals/scenarios/02-onboarding-workspace.md` — Onboarding & Learning Workspace (Entry A/B, Domain Environment routing, workspace/sandbox isolation, Primary Source Honesty)
- `evals/scenarios/03-progression-review.md` — Progression & Spaced Review (Stage 0–2 gates, 2-stall fallback, skip-ahead, earned Term Promotion, confusable-pair interleaving, spaced review)
- `evals/scenarios/04-stage3-playbook.md` — Stage 3 Audit & Playbook Distillation (Stage 3 audit, `*inferred*` + propose-then-stop, Class-level `PLAYBOOK.md`)
- `evals/scenarios/05-html-essay-restraint.md` — HTML Restraint & Essay Flow (HTML negative restraint + `Essay Flow` positive routing)
- `evals/scenarios/06-html-split-persistence.md` — Split Lab & Artifact Persistence (`Split Lab` routing, in-place iteration, Quick Mode × HTML ask-before-write)

### Required Scenario Schema
Every scenario block must follow this structure (verified by `python3 scripts/check_seam1_eval.py validate-suite`):

```markdown
## S##: <Concise Scenario Title>
- **Domain Environment:** <Kind | Wicked (Aesthetic) | Wicked (Non-Aesthetic) | Hybrid>
- **Granularity:** <Entry A | Entry B | Entry C | Entry D | Circuit Breaker | Lifecycle>
- **Language:** <Chinese (zh) | English (en) | Bilingual (zh + en)>
- **Expected Rhythm & Mode:** <turn1 | micro | micro_stage01 | compact>

### Prompt(s)
> <Exact learner prompt(s)>

### Binary Assertions (`1/0`)
- [ ] [S##-A1] <Observable pass/fail criterion>
- [ ] [S##-A2] <Observable pass/fail criterion> `[INV-NO-POLLUTION]`
```
