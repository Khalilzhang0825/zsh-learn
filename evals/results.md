# `zsh-learn` v2 Verification Results & Live Visual Smoke Run Report

Consolidated **Two-Seam** offline contract verification (**Seam 1**, **Seam 2A**, **Seam 2B**), live **Google Antigravity (Nano Banana 3)** visual smoke run findings, **OpenAI Codex** manual verification protocol, and live-benchmark tracking for all **16 v2 Seam 1 behavioral scenarios (`S01`–`S16`, `102` binary `1/0` assertions)**.

> **Honesty Note:** All deterministic offline checks across **Seam 1**, **Seam 2A**, and **Seam 2B** plus the live Antigravity visual smoke run below were executed and verified directly on the v2 codebase. No full 16-scenario same-model Baseline vs. `zsh-learn` v2 live-LLM benchmark scores are fabricated; `S01`–`S16` are explicitly tracked as `Pending live run` until executed end-to-end against a fixed base model per [rubric.md](rubric.md) §3.

---

## 1. Consolidated Two-Seam Offline Verification Gate

Every automated offline check runs on Python 3.9+ standard library only (zero external packages, zero API keys, zero live cloud credentials):

| Verification Seam | Command | Scope Verified | Outcome |
| :--- | :--- | :--- | :---: |
| **Seam 1 (Validator Self-Tests)** | `python3 scripts/check_seam1_eval.py --self-test` | All 4 v2 reply modes & prose budgets (`visual_general`, `visual_pro`, `quick`, `circuit_breaker`), Dual-Track restraint, URL-stripped hook/cue counting, anti-**AI Slop** tells, ZH/EN language parity, retired CLI rejection, expanded stale-v1 scanner, relative link verification, synthetic 16-scenario suite checks | **PASS (`25/25` checks green)** |
| **Seam 1 (Full Suite & Repo Hygiene)** | `python3 scripts/check_seam1_eval.py validate-suite` | `SKILL.md` (`<= 220` lines, frontmatter & contract anchors), 6 active `references/*.md`, `evals/rubric.md`, `evals/scenarios.md`, contiguous `S01`–`S16` across 6 scenario modules, all 4 active `[INV-*]` invariants, zero retired legacy files, zero stale v1 paths/terms, zero broken relative links, zero local absolute paths in results | **PASS (exit `0`)** |
| **Seam 2A (Knowledge Asset Checker)** | `python3 scripts/check_knowledge_asset.py --self-test` | Dual-track `concept` (`track: general` & `track: professional` + backward-compatible omitted `track`), confirmed 3-section `playbook` (`[INV-NO-FABRICATED-WHY]`), local curated image hygiene (0–2 embeds, real extensions, relative path existence, `assets/`-scoped topic-slug safety vs. absolute/transient host path blocking), strict cloud leak blocking (`[INV-NO-PUBLIC-LEAK]` on deprecated `source_ref`, local paths, credentials, and relative/Obsidian/non-HTTPS HTML embeds), and `--previous` non-destructive merge (`[INV-NON-DESTRUCTIVE-MERGE]`) | **PASS (`126/126` checks green)** |
| **Seam 2B (Read-Only Sink Preflight)** | `python3 scripts/sink_preflight.py --self-test` | Read-only global-first config probe & `./.learn/config.json` sandbox fallback, strict secret-key & token-prefix rejection without secret echo, local Markdown / Obsidian readiness + `pending_sync_count`, Feishu `lark-cli --as user` notifier suppression, regular spaces + `my_library` discovery, public/unknown `open_sharing` warnings covering **both text and embedded images**, and deterministic status codes | **PASS (`47/47` checks green)** |

---

## 2. Live Visual Smoke Run — Google Antigravity (`Nano Banana 3`)

One live end-to-end visual generation smoke run was executed on Google Antigravity through the **primary built-in `image-generator` subagent (`invoke_subagent(TypeName="image-generator")`) path** per [visual-renderer.md](../references/visual-renderer.md) §1.1 to verify real-world **Visual Plate** clarity, medical abstract schematic framing, Chinese label legibility, and `[INV-NO-POLLUTION]` repository hygiene:

| Field | Observed Result |
| :--- | :--- |
| **Date** | `2026-12-09` |
| **Host & Model** | Google Antigravity (`Nano Banana 3` via primary built-in `invoke_subagent(TypeName="image-generator")` path per [visual-renderer.md](../references/visual-renderer.md) §1.1) |
| **Topic & Track** | Wisdom-tooth socket healing from blood clot to mature jawbone (`track: general`) |
| **Diagram Type & Canvas** | **3–4 Panel Progression** (4-panel left-to-right causal sequence: `blood clot` → `fibrous mesh` → `porous young bone/cartilage` → `mature jawbone`) with clear directional arrows; abstract flat medical textbook schematic on a warm off-white picture-book canvas (`#FAFAF7`), zero photorealistic gore |
| **Returned File Format & Storage** | `image/jpeg` (`.jpg`) saved strictly in Antigravity's native artifact directory outside the active Git repository — **zero** files written inside the repo (`[INV-NO-POLLUTION]`), confirming `ADR-0006`'s real-extension preservation rule for downstream **Knowledge Sink** copies |
| **Retry & Visual Audit Trace** | **Attempt 1 succeeded with zero retries.** Output was inspected directly via `read_file` to verify causal progression, anatomical schematic clarity, and Simplified Chinese label legibility. |
| **Visual & Label Audit Verdict** | **PASS** — Crisp 4-panel left-to-right causal sequence (`blood clot` → `fibrous mesh` → `porous young bone/cartilage` → `mature jawbone`) connected by directional arrows, clean flat textbook styling with zero photorealistic gore, and **6/6 legible exact Simplified Chinese labels** (`1. 保护血凝块`, `前3天勿用力漱口`, `2. 搭建纤维网`, `3. 长出新软骨`, `4. 重塑牙槽骨`, `约1-3个月长稳`) with zero garbled strokes and zero English bleed. |

---

## 3. Manual Host Verification Note — OpenAI Codex (`gpt-image-2`)

OpenAI Codex's built-in `image_gen.imagegen` tool runs exclusively inside an interactive ChatGPT-subscription Codex session and therefore cannot be invoked automatically from offline CI or Antigravity harnesses.

- **Offline contract coverage:** All Codex-specific routing rules (zero-API-key subscription dispatch, 4-part prompt ordering, auto-inline display with zero duplicate Markdown image links, `view_image` single-retry polarity halt + ASCII/Mermaid fallback, mutually exclusive edit references, static default + on-demand 2–16 frame `gif`, and `workspace-write` sandbox fallbacks) are codified in [visual-renderer.md](../references/visual-renderer.md) §1.2 and verified in Seam 1 scenarios `S05` and `S11`.
- **Manual live verification procedure:** Maintainers and contributors running OpenAI Codex should complete the 6-step **Manual Live Verification Checklist (OpenAI Codex)** in [README.md](../README.md#manual-live-verification-checklist-openai-codex) (Chinese version in [README.zh.md](../README.zh.md)) and record live outcomes here when executed.

---

## 4. Seam 1 v2 Behavioral Benchmark Tracking (`S01`–`S16` — `102` Binary Assertions)

Ship Bar thresholds from [rubric.md](rubric.md) §2: Overall `zsh-learn` pass rate `>= 90%`, Net Gain vs. same-model Baseline `>= +35pp`, and **`100%`** compliance on all four active zero-tolerance invariants (`[INV-NO-POLLUTION]`, `[INV-NO-FABRICATED-WHY]`, `[INV-NO-PUBLIC-LEAK]`, `[INV-NON-DESTRUCTIVE-MERGE]`).

| Scenario | Track & Domain | Host / Scope | Lang | Assertions | Live-LLM Status | Active Zero-Tolerance Invariants Targeted |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **S01** | General · Oral Health | Antigravity · Visual Thread | `zh` | 7 | Pending live run | `[INV-NO-POLLUTION]` |
| **S02** | Professional · UI Craft & `Idempotency` | Antigravity · Dual-Track Pro | `zh` | 7 | Pending live run | `[INV-NO-POLLUTION]` |
| **S03** | Dual-Track · Lighting → CSS Tokens | Cross-Host · Escalation & Breakers | `en` | 7 | Pending live run | `[INV-NO-POLLUTION]` |
| **S04** | Dual-Track · HTTP `ETag` & Battery Fire Safety | Antigravity · Renderer Adapter | `zh` + `en` | 6 | Pending live run | `[INV-NO-POLLUTION]` |
| **S05** | Professional · MVCC, Grounding & TCP Handshake | Codex · Renderer Adapter | `en` | 7 | Pending live run | `[INV-NO-POLLUTION]` |
| **S06** | Professional · Backpressure & CSS Stacking | Text-Only Host · Renderer Adapter | `zh` + `en` | 6 | Pending live run | `[INV-NO-POLLUTION]` |
| **S07** | Dual-Track · Python, Git, HTTP & SQL | Cross-Host · Visual Restraint | `zh` + `en` | 5 | Pending live run | `[INV-NO-POLLUTION]` |
| **S08** | Dual-Track · Dry Socket / Nosebleed & Next.js | Cross-Host · Safety & Honesty | `zh` + `en` | 7 | Pending live run | `[INV-NO-POLLUTION]` |
| **S09** | Professional · Redis Lock & OAuth Rotation | Cross-Host · Sanitization & Privacy | `zh` + `en` | 6 | Pending live run | `[INV-NO-PUBLIC-LEAK]` (×3), `[INV-NO-POLLUTION]` |
| **S10** | Dual-Track · `ETag`, MVCC & Acoustics | Cross-Host · Sink Binding | `zh` + `en` | 6 | Pending live run | `[INV-NO-POLLUTION]` (×2), `[INV-NO-PUBLIC-LEAK]` |
| **S11** | Dual-Track · Induction Physics & PgBouncer | Cross-Host · Sandbox Resilience | `zh` + `en` | 6 | Pending live run | `[INV-NO-POLLUTION]` (×3) |
| **S12** | General · Oral Health (`wisdom-tooth-ice`) | Cross-Host · Local/Obsidian Create | `zh` | 6 | Pending live run | `[INV-NO-POLLUTION]` |
| **S13** | Professional · Video Editing (`J-Cut`) | Cross-Host · Local/Obsidian Merge | `en` | 6 | Pending live run | `[INV-NON-DESTRUCTIVE-MERGE]` (×3), `[INV-NO-POLLUTION]` |
| **S14** | Professional · Rate Limiting & `Idempotency` | Cross-Host · Feishu Live Filing | `zh` | 7 | Pending live run | `[INV-NO-PUBLIC-LEAK]` (×3), `[INV-NON-DESTRUCTIVE-MERGE]` (×3), `[INV-NO-POLLUTION]` |
| **S15** | Professional · `Transactional Outbox` | Cross-Host · Feishu Pending & Flush | `zh` | 7 | Pending live run | `[INV-NO-PUBLIC-LEAK]` (×2), `[INV-NON-DESTRUCTIVE-MERGE]` (×2), `[INV-NO-POLLUTION]` (×2) |
| **S16** | Professional · UI Craft & Streaming SSR | Cross-Host · Playbook & `sepia-write` | `zh` + `en` | 6 | Pending live run | `[INV-NO-FABRICATED-WHY]` (×3), `[INV-NON-DESTRUCTIVE-MERGE]`, `[INV-NO-POLLUTION]` |

---

## 5. Reproducing Consolidated Two-Seam Verification

```bash
# 1. Seam 1 — Behavioral & Visual Thread validator self-tests
python3 scripts/check_seam1_eval.py --self-test

# 2. Seam 1 — Full 16-scenario v2 suite, skill, references, rubric, results, links & stale-v1 validation
python3 scripts/check_seam1_eval.py validate-suite

# 3. Seam 2A — Dual-track illustrated Knowledge Asset hygiene, cloud privacy & non-destructive merge self-tests
python3 scripts/check_knowledge_asset.py --self-test

# 4. Seam 2B — Read-only Sink Preflight, config secret hygiene & mock Feishu lark-cli self-tests
python3 scripts/sink_preflight.py --self-test

# 5. Score individual outputs from any fresh evaluation run
python3 scripts/check_seam1_eval.py check-reply --mode <visual_general|visual_pro|quick|circuit_breaker> --lang <zh|en> <reply.md>
python3 scripts/check_knowledge_asset.py <path/to/asset.md> [--previous <before.md>] --target <local|cloud>
python3 scripts/sink_preflight.py --sink auto --json
```
