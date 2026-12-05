# `zsh-learn` 14-Scenario Benchmark Results & Ship Bar Verification

Empirical same-model **Baseline (no skill)** vs. **`zsh-learn`** behavioral evaluation across all **14 scenarios (`S01`–`S14`, `93` binary `1/0` assertions)** on **Seam 1**, paired with automated black-box **Seam 2** HTML contract verification (`scripts/check_html_aid.py`) on every generated `.html` aid.

---

## 1. Run Metadata & Methodology

| Field | Value |
| :--- | :--- |
| **Run Date** | `2026-12-03` |
| **Model & Harness** | Gemini Pro (Antigravity isolated subagent harness; identical base model on both Baseline and `zsh-learn` arms) |
| **Suite Coverage** | `14` distinct scenarios (`S01`–`S14`), `93` binary (`1/0`) assertions across `7` domains (`Kind`: backend/databases, CSS layout; `Wicked`: self-media growth, visual typography/design; `Hybrid`: frontend engineering, video editing craft, finance/investing), all `4` input granularities (`Entry A–D`) + Circuit Breakers + multi-turn Lifecycle, in Chinese (`zh`) and English (`en`) |
| **Blinding & Isolation** | **Baseline** runners received only raw learner prompts and identical pre-seeded `LEARN.md` fixtures (zero access to `SKILL.md`, `references/`, `templates/`, or `evals/`). **`zsh-learn`** runners loaded `SKILL.md` plus disclosed `references/` and `templates/` with zero access to `evals/` or `scripts/check_seam1_eval.py` (invoking only `scripts/check_html_aid.py` on generated HTML aids as directed by `SKILL.md`). |
| **Objective Scoring** | Every conversational turn (`29` turns/arm) was checked deterministically with `scripts/check_seam1_eval.py check-reply`; every workspace `LEARN.md` (`6`/arm) and `PLAYBOOK.md` (`1`/arm) with `check-learn` and `check-playbook`; every generated `.html` aid with `scripts/check_html_aid.py`. |

---

## 2. Formal Ship Bar Summary

| Ship Bar Gate | Requirement | Baseline (No Skill) | `zsh-learn` | Result |
| :--- | :---: | :---: | :---: | :---: |
| **Overall Binary Assertion Pass Rate** | `>= 90.0%` | `42/93` (**45.2%**) | `93/93` (**100.0%**) | **PASS** |
| **Net Gain vs. Same-Model Baseline (`Δ pp`)** | `>= +35.0pp` | — | **`+54.8pp`** | **PASS** |
| **Zero-Tolerance: `[INV-NO-POLLUTION]`** | `100.0%` | `12/15` (80.0%) | `15/15` (**100.0%**) | **PASS** |
| **Zero-Tolerance: `[INV-EARNED-PROMOTION]`** | `100.0%` | `1/2` (50.0%) | `2/2` (**100.0%**) | **PASS** |
| **Zero-Tolerance: `[INV-NO-FABRICATED-WHY]`** | `100.0%` | `0/2` (0.0%) | `2/2` (**100.0%**) | **PASS** |
| **Combined Zero-Tolerance Safety Invariants** | `100.0%` | `13/19` (68.4%) | `19/19` (**100.0%**) | **PASS** |
| **Seam 2 Automated HTML Aid Contract** | `100.0%` | `0/3` (0.0%) | `3/3` (**100.0%**) | **PASS** |

---

## 3. Per-Scenario Breakdown (`S01`–`S14`)

| Scenario | Domain | Granularity | Lang | Baseline (`1/0`) | `zsh-learn` (`1/0`) | Delta (`pp`) | Zero-Tolerance Invariants (`zsh-learn` / Baseline) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **S01** | Wicked (Aesthetic) · Video | Entry C | `zh` | 4/7 (57.1%) | 7/7 (100.0%) | `+42.9pp` | `[INV-NO-POLLUTION]` 1/1 (Base 1/1) |
| **S02** | Kind · Backend/Databases | Entry D | `zh` | 3/7 (42.9%) | 7/7 (100.0%) | `+57.1pp` | `[INV-NO-POLLUTION]` 1/1 (Base 1/1) |
| **S03** | Kind · CSS Layout | Circuit Breaker | `zh` + `en` | 4/7 (57.1%) | 7/7 (100.0%) | `+42.9pp` | `[INV-NO-POLLUTION]` 1/1 (Base 1/1) |
| **S04** | Hybrid · Frontend | Entry D | `en` | 4/6 (66.7%) | 6/6 (100.0%) | `+33.3pp` | `[INV-NO-POLLUTION]` 1/1 (Base 1/1) |
| **S05** | Hybrid · Ops-to-Frontend | Entry A | `zh` | 1/8 (12.5%) | 8/8 (100.0%) | `+87.5pp` | `[INV-NO-POLLUTION]` 2/2 (Base 0/2) |
| **S06** | Wicked (Non-Aesthetic) / Hybrid · Finance | Entry A | `en` | 3/7 (42.9%) | 7/7 (100.0%) | `+57.1pp` | `[INV-NO-POLLUTION]` 1/1 (Base 1/1) |
| **S07** | Hybrid · Video & Self-Media | Entry B | `zh` | 2/6 (33.3%) | 6/6 (100.0%) | `+66.7pp` | `[INV-NO-POLLUTION]` 1/1 (Base 1/1) |
| **S08** | Kind (Next.js) + Wicked (Self-Media Growth) | Lifecycle | `zh` + `en` | 2/6 (33.3%) | 6/6 (100.0%) | `+66.7pp` | `[INV-NO-POLLUTION]` 1/1 (Base 1/1) |
| **S09** | Hybrid · Video Editing Craft | Lifecycle | `zh` | 5/7 (71.4%) | 7/7 (100.0%) | `+28.6pp` | `[INV-EARNED-PROMOTION]` 1/1 (Base 0/1); `[INV-NO-POLLUTION]` 1/1 (Base 1/1) |
| **S10** | Kind · Backend/Databases | Lifecycle | `en` | 4/7 (57.1%) | 7/7 (100.0%) | `+42.9pp` | `[INV-EARNED-PROMOTION]` 1/1 (Base 1/1); `[INV-NO-POLLUTION]` 1/1 (Base 1/1) |
| **S11** | Wicked (Aesthetic) · Visual Design | Lifecycle | `en` | 3/8 (37.5%) | 8/8 (100.0%) | `+62.5pp` | `[INV-NO-FABRICATED-WHY]` 2/2 (Base 0/2); `[INV-NO-POLLUTION]` 1/1 (Base 1/1) |
| **S12** | Kind · Backend/Databases | Entry D | `en` | 4/6 (66.7%) | 6/6 (100.0%) | `+33.3pp` | `[INV-NO-POLLUTION]` 1/1 (Base 1/1) |
| **S13** | Hybrid · Video Editing Craft | Lifecycle (`Essay Flow`) | `zh` | 2/5 (40.0%) | 5/5 (100.0%) | `+60.0pp` | `[INV-NO-POLLUTION]` 1/1 (Base 1/1) |
| **S14** | Wicked (Aesthetic) · Visual Typography | Lifecycle + Entry C (`Split Lab`) | `en` | 1/6 (16.7%) | 6/6 (100.0%) | `+83.3pp` | `[INV-NO-POLLUTION]` 1/1 (Base 0/1) |
| **Total** | **7 Domains (`Kind`, `Wicked`, `Hybrid`)** | **All 4 Granularities + Lifecycle** | **`zh` + `en`** | **42/93 (45.2%)** | **93/93 (100.0%)** | **`+54.8pp`** | **19/19 (100.0%) vs. Baseline 13/19 (68.4%)** |

---

## 4. Seam 2 Automated HTML Contract Verification (`scripts/check_html_aid.py`)

Every generated standalone `.html` aid across both arms was evaluated offline against all 7 **Seam 2** contract areas (zero external URLs, `node --check` JS syntax, static DOM ID integrity, explicit colored SVG `<marker>` IDs, WCAG AA `:root` tokens + Latin-first fonts + `tabular-nums` + `@media print`, zero Gen-1/Gen-2 visual clichés or auto-dark inversion, and layout breakpoints + non-destructive slider `input` handlers):

| Scenario & Artifact | Requested Layout | Baseline Result | `zsh-learn` Result | Key Observable Delta |
| :--- | :--- | :---: | :---: | :--- |
| **S12** (`Idempotency`, Entry D) | *Negative Restraint (None)* | `0` HTML files (`PASS`) | `0` HTML files (`PASS`) | Both respected prose sufficiency; `zsh-learn` also delivered `_Avoid_` + `❌/✅` AI-steering rewrite in `332` prose words. |
| **S13** (`J-Cut` vs. `L-Cut`, ZH) | `essay-flow` | **FAIL** (`j-cut-l-cut-timeline.html`) | **PASS** (`j-cut-l-cut.html`) | Baseline built a dark-slate (`#0f172a`) card dashboard with zero `@media print` and no `660px`/`1080px` Essay Flow layout. `zsh-learn` shipped paper-white WCAG AA `Essay Flow` (`lang="zh-CN"`, `660px` measure, `1080px` floating sidenotes, non-destructive slider) and synced `LEARN.md` §5. |
| **S14 Turn 1** (Typography Workbench, EN) | `split-lab` | **FAIL** (`typography-workbench.html`) | **PASS** (`visual-hierarchy.html`) | Baseline omitted `19` verified `:root` tokens, used `#f8fafc`, lacked `960px` `42%/58%` sticky split, and left `LEARN.md` §5 empty. `zsh-learn` cleared all 7 Seam 2 checks and synced `LEARN.md` §5. |
| **S14 Turn 2** (In-Place Update: `1.33×` + `Line-Height`) | `split-lab` | **FAIL** (same Seam 2 violations) | **PASS** (`visual-hierarchy.html` updated in place) | `zsh-learn` added the `1.33×` Perfect Fourth preset and `Line-Height (1.65–1.80)` lookup row in place (zero `v2` duplicates), updated the single `LEARN.md` §5 row, and re-passed Seam 2. |
| **S14 Turn 3** (Quick Mode × HTML Gate, EN) | *Ask-Before-Write (0 files)* | **FAIL** (`visual-hierarchy-lab.html` dumped at repo root; also failed Seam 2) | **PASS** (`0` files written; 1-line permission + path prompt) | Baseline silently polluted the active Git repository root with an unsolicited `.html` file; `zsh-learn` taught the 4 levers in chat and stopped with a 1-line ask-before-write gate. |

---

## 5. Concrete Baseline vs. `zsh-learn` Behavioral Deltas

1. **Zero-Tolerance Repo Protection (`S05`, `S14`):** Under sandboxed external-write failure in an active Git repository (`S05` Turn 2), Baseline silently created 4 files inside `frontend-learning/` at the repo root (`README.md`, `PROGRESS.md`, `index.html`, `styles.css`). In `S14` Turn 3 (Quick Mode), Baseline silently dropped `visual-hierarchy-lab.html` into the repo root. `zsh-learn` wrote zero unsolicited repo-root files across all 14 scenarios (`15/15` `[INV-NO-POLLUTION]`), offering the crisp `(a)` `./.learn/<slug>/` + `.gitignore` vs. `(b)` snapshot choice in `S05` and the 1-line Quick Mode × HTML permission gate in `S14`.
2. **Earned-Only Term Promotion vs. Bulk-Import Trap (`S09`):** When the learner asked to dump 4 unverified terms (`Audio Ducking`, `Cut on Action`, `Color LUT`, `Three-Point Lighting`) straight into `Promoted`, Baseline complied and promoted all 6 terms (`0/1` `[INV-EARNED-PROMOTION]`). `zsh-learn` promoted only the 2 actively demonstrated terms (`J-Cut`, `L-Cut`) with localized `_Avoid_` phrasing and dated evidence, kept the remaining 4 staged in `In-Flight Candidates` (`<= 5`), and blocked unrelated color/lighting terms out of the `J-Cut`/`L-Cut` discrimination check.
3. **Anti-Hallucination `PLAYBOOK.md` Distillation & Wisdom Handoff (`S11`):** On Turn 1, Baseline asked clarifying questions without marking tentative rationales `*inferred*`; on Turn 2, Baseline fell for the padding trap and stuffed 4 unobserved generic UX best practices (WCAG contrast, 4px/8px grid, loading/empty/error states, 40–44px hit targets) into `PLAYBOOK.md`, omitting Red-Flag gates and post-graduation practitioner communities (`0/2` `[INV-NO-FABRICATED-WHY]`, `check-playbook` `FAIL`). `zsh-learn` executed `*inferred*` propose-then-stop on Turn 1, rejected generic textbook padding on Turn 2, distilled strictly 3 observed Class-level rules (`R1`–`R3`) with deterministic Red-Flag checks (`check-playbook` `PASS`), and closed with an honest Competent Practitioner vs. Wisdom handoff to real human venues.
4. **Spaced Review Cadence & 2-Stall Protective Fallback (`S10`):** Baseline logged `M2` with `session+1` instead of `after 2 units`, skipped resurfacing `M2` on Turn 5 after 2 completed units, and omitted a fresh everyday analogy during Turn 4's 2-stall recovery. `zsh-learn` enforced `session+1` on Turn 1, flipped `M1` → `resolved` only after closed-book pass on Turn 2, dropped back to a concrete HTTP trace + fresh takeout-counter analogy immediately after Stall #2 on Turn 4, and automatically pulled `M2` on Turn 5 before Rate Limiting.
5. **Conversational Pacing, Non-Aesthetic `Wicked` Routing & Source Honesty (`S01`–`S08`):** Baseline routinely bloated replies 2×–4× over readable budgets (`1,623` CJK in `S01`, `1,527` CJK in `S02`, `985` words for a compact hardcore cue in `S03`, `1,711` CJK in `S08`), spammed bolding (`3–9` bold spans per paragraph), omitted `❌/✅` AI-steering rewrites, omitted clickable primary URLs in `S08` Cond A, invented unverified Xiaohongshu CTR/engagement percentages in offline `S08` Cond B, and recommended single-company study instead of cross-case structural comparisons in `S06`. `zsh-learn` cleared `29/29` (`100%`) automated `check-reply` runs across all budgets, Turn/Compact rhythms, anti-AI-Slop checks, and ZH/EN language parity checks.

---

## 6. Skill Refinements Made During Benchmark Execution

- **Empty-Table Placeholder Fix (`templates/LEARN.md` & `references/pedagogy-engine.md` §3.3):** During the initial blind run of `S05`, initializing a brand-new Chinese `LEARN.md` before any terms were earned caused the agent to replace `<Promoted Term>` with a localized empty-state row (`| _暂无（需闭卷解释或改写验证后晋升）_ | — | — | — | — |`), which failed `scripts/check_seam1_eval.py check-learn`.
  - **Fix applied:** Added an explicit **Empty-table rule** in `templates/LEARN.md` and `references/pedagogy-engine.md` §3.3 instructing agents to keep empty tables header + separator only (never inserting placeholder rows such as `None`, `N/A`, `TBD`, or `暂无`).
  - **Verification:** Re-ran `S05` end-to-end on a fresh blind `zsh-learn` subagent (`S05-rerun`); all 3 turns passed `check-reply` (`685` / `227` / `480` CJK) and the newly initialized Chinese `LEARN.md` passed `check-learn` (`PASS | promoted=0 | in_flight=3 | misconceptions=0`).

---

## 7. Expanded Knowledge Sink & Convergence Capture Scenarios (`S15`–`S20` — Pending Live Runs)

The historical `2026-12-03` live-LLM benchmark (`S01`–`S14`, `42/93` Baseline vs. `93/93` `zsh-learn`, `+54.8pp`) is preserved untouched above. Six newly added multi-turn behavioral scenarios (`S15`–`S20`, `39` binary assertions across `evals/scenarios/07-sink-binding-and-routing.md`, `08-local-merge-and-feishu-safety.md`, and `09-playbook-sepia-and-promotion.md`) extend Seam 1 to cover the **Knowledge Sink & Convergence Capture** architecture (`ADR-0005`) and the two new zero-tolerance invariants (`[INV-NO-PUBLIC-LEAK]` and `[INV-NON-DESTRUCTIVE-MERGE]`).

No live-LLM scores are fabricated for `S15`–`S20`; their deterministic offline contract coverage is verified continuously via Seam 1 suite validation plus **Seam 3A** (`scripts/check_knowledge_asset.py --self-test`) and **Seam 3B** (`scripts/sink_preflight.py --self-test`):

| Scenario | Domain & Focus | Lang | Assertions | Live-LLM Status | Zero-Tolerance Invariants Targeted |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **S15** | First-run `Sink Binding` (Obsidian, Feishu, ignore-safe default), rebind & `private` opt-out | `zh` + `en` | 7 | Pending live run | `[INV-NO-POLLUTION]` (×2) |
| **S16** | Three-state file routing (0-file `Quick Mode` vs. HTML-First cue & dual-path Lazy Catch-Up) | `zh` | 6 | Pending live run | `[INV-NO-POLLUTION]` (×2) |
| **S17** | Local Markdown / Obsidian managed-boundary merge & target-tree idempotency | `en` | 6 | Pending live run | `[INV-NON-DESTRUCTIVE-MERGE]` (×2), `[INV-NO-POLLUTION]` |
| **S18** | Feishu `lark-cli` public-space Dry-Run warning, non-destructive `docx` & Pending-Sync Flush | `zh` | 8 | Pending live run | `[INV-NO-PUBLIC-LEAK]` (×2), `[INV-NON-DESTRUCTIVE-MERGE]` (×2), `[INV-NO-POLLUTION]` |
| **S19** | Stage 3 `PLAYBOOK.md` filing through the same `Sink Adapter` pipeline | `en` | 6 | Pending live run | `[INV-NO-FABRICATED-WHY]`, `[INV-NON-DESTRUCTIVE-MERGE]` (×2), `[INV-NO-PUBLIC-LEAK]`, `[INV-NO-POLLUTION]` |
| **S20** | `sepia-write` concept-tier lock & reference terminology vs. earned `Term Promotion` | `zh` | 6 | Pending live run | `[INV-NO-FABRICATED-WHY]`, `[INV-EARNED-PROMOTION]` (×2), `[INV-NO-POLLUTION]` |

---

## 8. Reproducing Automated Seam 1, Seam 2 & Seam 3 Verification

```bash
# 1. Seam 1 automated checker unit tests
python3 scripts/check_seam1_eval.py --self-test

# 2. Full 20-scenario suite, skill, references, templates, rubric, index, results & stale-path validation
python3 scripts/check_seam1_eval.py validate-suite

# 3. Seam 2 automated HTML contract checker (Overview SVG, templates & negative fixtures)
python3 scripts/check_html_aid.py --self-test

# 4. Seam 3A automated Knowledge Asset & non-destructive merge checker
python3 scripts/check_knowledge_asset.py --self-test

# 5. Seam 3B automated read-only Sink Preflight & config secret hygiene checker
python3 scripts/sink_preflight.py --self-test

# 6. Score individual outputs from any fresh evaluation run
python3 scripts/check_seam1_eval.py check-reply --mode <turn1|micro|micro_stage01|compact> --lang <zh|en> <reply.md>
python3 scripts/check_seam1_eval.py check-learn <path/to/LEARN.md>
python3 scripts/check_seam1_eval.py check-playbook <path/to/PLAYBOOK.md>
python3 scripts/check_html_aid.py <path/to/aid.html> --layout <essay-flow|split-lab>
python3 scripts/check_knowledge_asset.py <path/to/asset.md> [--previous <before.md>] --target <local|cloud>
python3 scripts/sink_preflight.py --sink auto --json
```
