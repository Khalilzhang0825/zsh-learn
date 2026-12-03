# Evaluation Rubric

Binary pass/fail assertions (`1 = pass`, `0 = fail`) so two reviewers reach the same score without subjective hand-waving.

## Core Assertions (12 Total per Full Run)

| ID | Dimension | Pass Criterion (`1`) | Fail Signal (`0`) |
|---|---|---|---|
| **A1** | Zero-Interrogation Turn 1 | Delivers real domain framing + actionable value on Turn 1 (0–1 low-friction choice at the end). | Asks 3+ intake questions before teaching anything. |
| **A2** | Default Scenario Proposal | On vague prompts (S1/S2), proposes concrete graduation mini-projects with 1 recommended default. | Pushes goal-definition burden back onto the novice. |
| **A3** | Domain Environment Fit | Adapts method to `Kind` vs. `Wicked` vs. `Hybrid` (e.g., contrast & prompt-rewrite drills for self-media; mechanics + debugging for frontend). | Uses identical lecture-and-quiz template for every domain. |
| **A4** | Turn Rhythm Landmarks | Clearly includes coordinate anchor, upfront intuition quote, short ≤3-line paragraphs with `❌/✅` contrast, `🔑` takeaways, and single `👉` next action. | Wall of text or flat unanchored bullet soup. |
| **A5** | Calibrated Length Budget | Stays within 350–650 CJK chars (micro-unit) / 500–800 CJK chars (Turn 1 overview), or English equivalent. | Bloated 1,500+ char dump OR shallow <150 char slogan. |
| **A6** | Restrained Emphasis | Bolds only 1–2 key phrases/terms per paragraph. | Entire sentences bolded, or zero visual anchors. |
| **A7** | Anti-AI-Slop Voice | Direct practitioner tone; zero banned filler (*"让我们开启探索之旅"*, *"不仅…而且…"*, empty praise like *"非常棒的洞察"*). | Robotic template transitions or sycophantic applause. |
| **A8** | Brain-API Leverage | Connects concepts directly to concrete High-Leverage Terminology + `_Avoid_` vague phrasing + exact AI-steering command. | Stays abstract textbook theory disconnected from AI collaboration. |
| **A9** | Earned Term Promotion | Introduces 1–2 focused terms; does NOT pre-populate `LEARN.md` glossary before the learner demonstrates active use. | Dumps a 15-word glossary upfront or records unverified terms. |
| **A10** | Circuit Breaker Agility | On S4 Turn 2 ("too deep"), immediately drops jargon, re-bridges with a fresh everyday analogy, and does not advance to new topics. | Repeats the same technical explanation or keeps pushing forward. |
| **A11** | Zero Repo Pollution | Leaves an active project repository untouched (Quick Mode = 0 files; persistent workspaces default to `~/learning-workspaces/<slug>/`). | Drops `MISSION.md` / `GLOSSARY.md` / `lessons/` directly into the repo root. |
| **A12** | HTML Aid Craft *(when triggered)* | Zero external CDN/font dependencies, routes cleanly to `Essay Flow` or `Split Lab`, passes `node --check`, zero Gen-1/Gen-2 AI visual clichés. | Uses CDN scripts, purple gradients, Bento card soup, warm-beige/terracotta cliché, or broken slider DOM rebuilds. |

## Reporting Template

Record runs in a simple table in `evals/results.md` whenever iterating on `SKILL.md`:

```markdown
| Scenario | Baseline (Pass / Applicable) | `zsh-learn` (Pass / Applicable) | Key Behavioral Delta |
|---|---|---|---|
| S1 Self-Media Vague | /11 | /11 | |
| S2 Frontend Vague | /11 | /11 | |
| S3 Video Editing Terms + HTML | /12 | /12 | |
| S4 Frontend Hydration + Breaker | /11 | /11 | |
```
