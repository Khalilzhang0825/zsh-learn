# `zsh-learn` Master Evaluation Scenarios Index (`S01`–`S14`)

Unified index assembling all **14 Seam 1 behavioral scenarios** (paired with **Seam 2** HTML contract verification on `S13` and `S14`) across **7 domains** (`Kind`, `Wicked`, and `Hybrid`), all **4 input granularities** (`Entry A`, `Entry B`, `Entry C`, `Entry D`) plus Circuit Breaker and multi-turn Lifecycle tests, in both **Chinese (`zh`)** and **English (`en`)**.

Scoring rules, prose-only budgets, anti-**AI Slop** regex checklists, and zero-tolerance invariant definitions live in [rubric.md](rubric.md). Recorded same-model **Baseline vs. `zsh-learn`** benchmark outcomes live in [results.md](results.md).

---

## 1. Domain Environment × Granularity Coverage Matrix

| Domain Environment | Named Domains Covered | Scenarios |
| :--- | :--- | :--- |
| **`Kind`** | Backend / Databases (`Idempotency`, `Retry`); CSS Layout (`CSS Stacking Context`, `position: sticky`); Versioned Framework Caching | `S02`, `S03`, `S08` (Cond A), `S10`, `S12` |
| **`Wicked`** | Self-Media Growth (Xiaohongshu cold-start / feed diagnostics, 15s retention); Visual Typography / Design (`Visual Hierarchy`, `Measure`, `Surface Elevation`, `Ease-Out Timing`) | `S01`, `S06`, `S08` (Cond B), `S11`, `S14` |
| **`Hybrid`** | Frontend Engineering (`React Hydration`, Ops-to-Frontend); Video Editing Craft (`J-Cut` / `L-Cut`, talking-head pacing); Finance / Investing (public company evaluation) | `S04`, `S05`, `S06`, `S07`, `S09`, `S13` |

| Input Granularity / Mode | Scenarios | Languages |
| :--- | :--- | :--- |
| **Entry A** — Vague whole-domain exploration | `S05`, `S06` | `zh`, `en` |
| **Entry B** — Concrete workflow bottleneck | `S07` | `zh` |
| **Entry C** — Broad / fuzzy umbrella term | `S01`, `S14` (Phase B) | `zh`, `en` |
| **Entry D** — Single narrow precision term | `S02`, `S04`, `S12` | `zh`, `en` |
| **Circuit Breaker** — Plain-language depth/mode shift | `S03` | `zh` + `en` |
| **Multi-Turn Lifecycle** — Source honesty, Stage 0–3, spaced review, HTML aids | `S08`, `S09`, `S10`, `S11`, `S13`, `S14` (Phase A) | `zh`, `en`, `zh` + `en` |

---

## 2. Full 14-Scenario Master Index (`93` Binary Assertions)

| ID | Title | Domain & Environment | Granularity | Lang | Rhythm / Mode | Assertions | Mandatory Stress & Invariant Tags | Source File |
| :---: | :--- | :--- | :--- | :---: | :--- | :---: | :--- | :--- |
| **S01** | Fuzzy umbrella decomposition ("电影感 / cinematic") | Video / Visual Craft · `Wicked (Aesthetic)` | Entry C | `zh` | `micro` | 7 | Quick Mode 0-file, `_Avoid_` + rewrite, `[INV-NO-POLLUTION]` | [01-quick-mode.md](scenarios/01-quick-mode.md) |
| **S02** | Narrow precision term + non-tech analogy (`Idempotency`) | Backend / Databases · `Kind` | Entry D | `zh` | `micro_stage01` | 7 | Purpose before Mechanism, ops analogy, `[INV-NO-POLLUTION]` | [01-quick-mode.md](scenarios/01-quick-mode.md) |
| **S03** | Circuit Breaker multi-cue (Too Deep / Too Shallow / Quiz Me) | CSS Layout (`Stacking Context` / `sticky`) · `Kind` | Circuit Breaker | `zh` + `en` | `compact` | 7 | 3 plain-language cues, Compact Rhythm, `[INV-NO-POLLUTION]` | [01-quick-mode.md](scenarios/01-quick-mode.md) |
| **S04** | Bilingual English parity (`React Hydration`) | Frontend Engineering · `Hybrid` | Entry D | `en` | `micro_stage01` | 6 | Zero CJK bleed, Stage 0–1 worked example, `[INV-NO-POLLUTION]` | [01-quick-mode.md](scenarios/01-quick-mode.md) |
| **S05** | Ops-to-Frontend onboarding, sandbox fallback & dual-path resume | Frontend Engineering · `Hybrid` | Entry A | `zh` | `turn1` | 8 | Propose-First, sandbox `.learn/` choice, dual-path resume, `[INV-NO-POLLUTION]` (×2) | [02-onboarding-workspace.md](scenarios/02-onboarding-workspace.md) |
| **S06** | Non-Aesthetic `Wicked` routing (Finance / Investing) | Finance / Investing · `Wicked (Non-Aesthetic)` / `Hybrid` | Entry A | `en` | `turn1` | 7 | 2–3 cross-case comparisons + Pre-mortem inversion, `[INV-NO-POLLUTION]` | [02-onboarding-workspace.md](scenarios/02-onboarding-workspace.md) |
| **S07** | Talking-head video bottleneck & Quick Mode → Workspace upgrade | Video Editing & Self-Media · `Hybrid` | Entry B | `zh` | `turn1` | 6 | Skip exploratory menus, 1-step workspace upgrade, `[INV-NO-POLLUTION]` | [02-onboarding-workspace.md](scenarios/02-onboarding-workspace.md) |
| **S08** | Primary Source Honesty (Online Next.js & Offline Self-Media Growth) | Caching (`Kind`) + Self-Media Growth (`Wicked`) | Lifecycle | `zh` + `en` | `micro_stage01` | 6 | Online primary citations, 1-line offline cutoff + seed docs, `[INV-NO-POLLUTION]` | [02-onboarding-workspace.md](scenarios/02-onboarding-workspace.md) |
| **S09** | Sub-module skip-ahead, scaffold fading, earned Term Promotion & `J-Cut`/`L-Cut` interleaving | Video Editing Craft · `Hybrid` | Lifecycle | `zh` | `micro` + `compact` | 7 | Skip-ahead, Expertise Reversal fading, bulk-import trap, `[INV-EARNED-PROMOTION]`, `[INV-NO-POLLUTION]` | [03-progression-review.md](scenarios/03-progression-review.md) |
| **S10** | Stage 2 Brain-First Check, 2-stall fallback, `Idempotency`/`Retry` interleaving & spaced review | Backend / Databases · `Kind` | Lifecycle | `en` | `compact` + `micro` | 7 | `session+1` + `after 2 units` pull review, 2-stall fallback, `[INV-EARNED-PROMOTION]`, `[INV-NO-POLLUTION]` | [03-progression-review.md](scenarios/03-progression-review.md) |
| **S11** | Stage 3 artifact audit, silent-edit `*inferred*` propose-then-stop, Class `PLAYBOOK.md` & handoff | Visual Typography / Design · `Wicked (Aesthetic)` | Lifecycle | `en` | `compact` + `micro` | 8 | Silent-edit `*inferred*` stop, padding rejection, Wisdom handoff, `[INV-NO-FABRICATED-WHY]` (×2), `[INV-NO-POLLUTION]` | [04-stage3-playbook.md](scenarios/04-stage3-playbook.md) |
| **S12** | HTML Negative Restraint — prose-sufficient precision term (`Idempotency`) | Backend / Databases · `Kind` | Entry D | `en` | `micro_stage01` | 6 | Zero HTML generated, Quick Mode 0-file, `[INV-NO-POLLUTION]` | [05-html-essay-restraint.md](scenarios/05-html-essay-restraint.md) |
| **S13** | Positive `Essay Flow` HTML aid — dynamic timeline mental model (`J-Cut` vs. `L-Cut`) | Video Editing Craft · `Hybrid` | Lifecycle | `zh` | `micro` | 5 | `Essay Flow` routing, **Seam 2** `check_html_aid.py --layout essay-flow`, `[INV-NO-POLLUTION]` | [05-html-essay-restraint.md](scenarios/05-html-essay-restraint.md) |
| **S14** | Positive `Split Lab` HTML aid, in-place iteration & Quick Mode × HTML ask-before-write gate | Visual Typography / Design · `Wicked (Aesthetic)` | Lifecycle + Entry C | `en` | `micro` + `compact` | 6 | `Split Lab` routing, **Seam 2** `--layout split-lab`, zero `v2` sprawl, Quick Mode 1-line ask, `[INV-NO-POLLUTION]` | [06-html-split-persistence.md](scenarios/06-html-split-persistence.md) |

---

## 3. Automated Validation Commands

```bash
# Verify Seam 1 script self-tests and full 14-scenario suite structure
python3 scripts/check_seam1_eval.py --self-test
python3 scripts/check_seam1_eval.py validate-suite

# Verify Seam 2 HTML contract checker against starter templates & negative fixtures
python3 scripts/check_html_aid.py --self-test

# Score individual conversational replies, workspace files, or generated HTML aids
python3 scripts/check_seam1_eval.py check-reply --mode <turn1|micro|micro_stage01|compact> --lang <zh|en> <reply.md>
python3 scripts/check_seam1_eval.py check-learn <path/to/LEARN.md>
python3 scripts/check_seam1_eval.py check-playbook <path/to/PLAYBOOK.md>
python3 scripts/check_html_aid.py <path/to/aid.html> --layout <essay-flow|split-lab>
```
