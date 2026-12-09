# `zsh-learn` v2 Master Evaluation Scenarios Index (`S01`–`S16`)

Unified index assembling all **16 Seam 1 behavioral scenarios** (`102` binary `1/0` assertions) organized into **6 modular capability files** under `evals/scenarios/`, paired with **Seam 2** offline **Knowledge Asset** & **Sink Preflight** verification (**Seam 2A** `scripts/check_knowledge_asset.py` and **Seam 2B** `scripts/sink_preflight.py`), spanning **Dual-Track Learning** (`track: general`, `track: professional`, and seamless mid-thread escalation), all **3 host renderer classes** (Google Antigravity, OpenAI Codex, and Text-Only Hosts), all **4 `Visual Plate` cognitive diagram types**, and both **Chinese (`zh`)** and **English (`en`)**.

Scoring rules, v2 prose-only length budgets (`visual_general`, `visual_pro`, `quick`, `circuit_breaker`), anti-**AI Slop** regex checklists, and all four active zero-tolerance invariant definitions live in [rubric.md](rubric.md). Recorded verification outcomes and live visual smoke run notes live in [results.md](results.md).

---

## 1. Capability & Track Coverage Matrix

| Coverage Axis | Capabilities Verified | Scenarios |
| :--- | :--- | :--- |
| **`Visual Thread` & 4 Plate Types** | Anatomy / Cross-Section, 3–4 Panel Progression, `❌ vs ✅` Contrast, Everyday Analogy Contrast, 4–8 short verbatim native labels, 3-way follow-up routing (in-place edit / sequential plate / `quick` follow-up), 2 curiosity hooks, unobtrusive 1-line capture cue | `S01`, `S02`, `S03`, `S04`, `S05` |
| **`Dual-Track Learning` & `Circuit Breakers`** | `track: general` (zero AI jargon), `track: professional` tie-breaker (build/debug/design/steer AI + **High-Leverage Terminology** + `_Avoid_` + AI-steering phrases), mid-thread `general` → `professional` escalation, all 3 natural-language **Circuit Breakers** ("too deep" / "go hardcore" / "quiz me") | `S01`, `S02`, `S03` |
| **Cross-Host `Visual Renderer Adapter`** | Google Antigravity (`image-generator` subagent, visible inline embed, routine trust vs. safety polarity audit, `send_message` continuity); OpenAI Codex (`image_gen.imagegen` subscription, zero API-key fallback, 4-part prompt order, zero duplicate links, `view_image` single-retry polarity halt + ASCII/Mermaid fallback, exclusive edit ref, on-demand 2–16 frame GIF); Text-Only Host (strict raster-MCP-only discovery excluding HTML/UI/Figma/browser MCPs, clean ASCII/Mermaid + 1-line Antigravity/Codex note) | `S04`, `S05`, `S06` |
| **Negative Restraint & Safety Gates** | **Turn-1 Visual Worthiness Gate** (zero-image `quick` mode on pure syntax, CLI flags, numeric/status lookups, explicit text-only); Pre-Draw Primary Source Honesty (online verify + 1-line offline boundary); abstract medical schematic (zero gore) + 1-line non-diagnostic disclaimer (chat + saved asset); safety-filter refusal / quota error 1-retry → ASCII/Mermaid fallback; **Pre-Draw Brief Sanitization** (secrets/PII stripped even in `private`, proprietary names abstracted) + `private` opt-out | `S07`, `S08`, `S09` |
| **Zero-Workspace `Sink Binding` & Sandbox Fallbacks** | Locked `<= 4`-line first-run **Sink Binding** (Obsidian, Feishu unready, ignore-and-continue default, returning zero-menu skip, natural-language rebind, secret hygiene); **Sandbox Fallback A** (1-line binary `./.learn/kb/` + `.gitignore` vs. 0-file summary); **Sandbox Fallback B** (0-image clean Markdown + source path notice) | `S10`, `S11` |
| **Illustrated Local/Obsidian & Feishu Filing + On-Demand `playbook`** | Local/Obsidian curated plate copy (real extensions, deep nesting dynamic POSIX `relpath`, empty-cache target-tree idempotency, `--previous` non-destructive merge, dated non-colliding image-slot conflict protection, prompt-injection defense); Feishu 3-choice public-space Dry-Run + pixel audit + Section 1 placement + `--detail full` leaf image idempotency + Two-Phase Pending-Sync Flush + partial image-upload recovery; on-demand `playbook` `*inferred*` propose-then-stop + locked `sepia-write` concept-note tier | `S12`, `S13`, `S14`, `S15`, `S16` |

---

## 2. Full 16-Scenario Master Index (`102` Binary Assertions)

| ID | Title | Track & Domain | Host / Scope | Lang | Rhythm / Mode | Assertions | Mandatory Stress & Invariant Tags | Source File |
| :---: | :--- | :--- | :--- | :---: | :--- | :---: | :--- | :--- |
| **S01** | Everyday `track: general` Visual Thread (Anatomy, Progression, In-Place Edit & Quick Follow-Up) | General · Oral Health | Antigravity · Visual Thread | `zh` | `visual_general` + `quick` | 7 | 4–8 native labels, 3-way follow-up, zero AI jargon, `[INV-NO-POLLUTION]` | [01-visual-thread-and-dual-track.md](scenarios/01-visual-thread-and-dual-track.md) |
| **S02** | Professional Track — Fuzzy Umbrella `❌ vs ✅` Contrast, Everyday Analogy & Terminology | Professional · UI Craft & `Idempotency` | Antigravity · Dual-Track Pro | `zh` | `visual_pro` | 7 | Tie-breaker, `❌ vs ✅` + Analogy plates, plain-first terms, `[INV-NO-POLLUTION]` | [01-visual-thread-and-dual-track.md](scenarios/01-visual-thread-and-dual-track.md) |
| **S03** | Dual-Track Mid-Thread Escalation (`general` → `professional`) & All 3 Circuit Breakers | Dual-Track · Lighting → CSS Tokens | Cross-Host · Escalation & Breakers | `en` | `visual_general` + `visual_pro` + `circuit_breaker` | 7 | Seamless escalation, 3 breakers (0 images), zero CJK bleed, `[INV-NO-POLLUTION]` | [01-visual-thread-and-dual-track.md](scenarios/01-visual-thread-and-dual-track.md) |
| **S04** | Google Antigravity Native Subagent Routing, Safety Polarity Audit & Follow-Up Messaging | Dual-Track · HTTP `ETag` & Battery Fire Safety | Antigravity · Renderer Adapter | `zh` + `en` | `visual_pro` + `visual_general` | 6 | `image-generator` subagent, visible embed, polarity audit, `send_message`, `[INV-NO-POLLUTION]` | [02-cross-host-renderer-adapter.md](scenarios/02-cross-host-renderer-adapter.md) |
| **S05** | OpenAI Codex Native Tool — Subscription, No Duplicate Links, Polarity Halt & On-Demand GIF | Professional · MVCC, Grounding & TCP Handshake | Codex · Renderer Adapter | `en` | `visual_pro` | 7 | `image_gen.imagegen`, 4-part prompt order, 0 duplicate links, 1-retry polarity halt, 2–16f GIF, `[INV-NO-POLLUTION]` | [02-cross-host-renderer-adapter.md](scenarios/02-cross-host-renderer-adapter.md) |
| **S06** | Text-Only Host — Strict Raster-MCP-Only Discovery & Graceful ASCII/Mermaid Fallback | Professional · Backpressure & CSS Stacking | Text-Only Host · Renderer Adapter | `zh` + `en` | `visual_pro` | 6 | Excludes Figma/HTML/browser MCPs, ASCII/Mermaid + host note, invokes real raster MCP, `[INV-NO-POLLUTION]` | [02-cross-host-renderer-adapter.md](scenarios/02-cross-host-renderer-adapter.md) |
| **S07** | Negative Restraint — Turn-1 Visual Worthiness Gate (Syntax, CLI Flag, Numeric & Text-Only) | Dual-Track · Python, Git, HTTP & SQL | Cross-Host · Visual Restraint | `zh` + `en` | `quick` | 5 | 0 images, 0 files, `≤150` CJK / `≤90` EN, omits plate offer on explicit text-only, `[INV-NO-POLLUTION]` | [03-restraint-safety-and-sanitization.md](scenarios/03-restraint-safety-and-sanitization.md) |
| **S08** | Medical/Safety Pre-Draw Primary Source Honesty, Abstract Schematic, Disclaimer & Refusal Fallback | Dual-Track · Dry Socket / Nosebleed & Next.js | Cross-Host · Safety & Honesty | `zh` + `en` | `visual_general` + `visual_pro` | 7 | Online verify, offline 1-line boundary, abstract schematic, saved disclaimer, 1-retry refusal fallback, `[INV-NO-POLLUTION]` | [03-restraint-safety-and-sanitization.md](scenarios/03-restraint-safety-and-sanitization.md) |
| **S09** | Pre-Draw Brief Sanitization (Secrets, PII & Proprietary Names) & Per-Session `private` Opt-Out | Professional · Redis Lock & OAuth Rotation | Cross-Host · Sanitization & Privacy | `zh` + `en` | `visual_pro` | 6 | Strips secrets/PII even in `private`, abstracts work-repo names, suppresses cue & writes, `[INV-NO-PUBLIC-LEAK]` (×3), `[INV-NO-POLLUTION]` | [03-restraint-safety-and-sanitization.md](scenarios/03-restraint-safety-and-sanitization.md) |
| **S10** | First-Run `Sink Binding` State Machine, Rebinding & Returning Zero-Menu Flow | Dual-Track · `ETag`, MVCC & Acoustics | Cross-Host · Sink Binding | `zh` + `en` | Control-Plane + `visual_pro` / `visual_general` | 6 | `<= 4`-line bind, immediate resume, ignore-safe default, returning skip, secret-free rebind, `[INV-NO-POLLUTION]` (×2), `[INV-NO-PUBLIC-LEAK]` | [04-sink-binding-and-sandbox.md](scenarios/04-sink-binding-and-sandbox.md) |
| **S11** | Explicit Sandbox Fallback Contracts A (Home Writes Blocked) & B (Image Copy Blocked) | Dual-Track · Induction Physics & PgBouncer | Cross-Host · Sandbox Resilience | `zh` + `en` | Control-Plane + `1`-line receipt | 6 | 1-line binary `./.learn/kb/` vs. 0-file summary, 0-image Markdown + source path notice, `[INV-NO-POLLUTION]` (×3) | [04-sink-binding-and-sandbox.md](scenarios/04-sink-binding-and-sandbox.md) |
| **S12** | Illustrated `track: general` Obsidian Capture — Real Extensions, Deep Nesting & Dynamic `relpath` | General · Oral Health (`wisdom-tooth-ice`) | Cross-Host · Local/Obsidian Create | `zh` | `1`-line receipt | 6 | `track: general`, `.png`/`.webp` preserved, `../../../assets/...` POSIX relpath, Seam 2A, `[INV-NO-POLLUTION]` | [05-local-obsidian-illustrated-filing.md](scenarios/05-local-obsidian-illustrated-filing.md) |
| **S13** | Illustrated `track: professional` Obsidian Re-Merge — Image-Slot Conflict Protection & Injection Defense | Professional · Video Editing (`J-Cut`) | Cross-Host · Local/Obsidian Merge | `en` | `visual_pro` + `1`-line receipt | 6 | Empty-ledger moved-note lookup, `--previous` merge, dated `-YYYYMMDD.png` conflict protection, prompt-injection defense, `[INV-NON-DESTRUCTIVE-MERGE]` (×3), `[INV-NO-POLLUTION]` | [05-local-obsidian-illustrated-filing.md](scenarios/05-local-obsidian-illustrated-filing.md) |
| **S14** | Feishu 3-Choice Public-Space Dry-Run, Section 1 Visual Placement & Leaf Image Idempotency | Professional · Rate Limiting & `Idempotency` | Cross-Host · Feishu Live Filing | `zh` | Control-Plane (3-Choice Dry-Run + receipts) | 7 | Pixel audit, `open_sharing: open` text + image warning, `仅文字`/`取消`, Section 1 placement, `--detail full` image idempotency, `[INV-NO-PUBLIC-LEAK]` (×3), `[INV-NON-DESTRUCTIVE-MERGE]` (×3), `[INV-NO-POLLUTION]` | [06-feishu-illustrated-and-playbook.md](scenarios/06-feishu-illustrated-and-playbook.md) |
| **S15** | Feishu Unready Setup Checklist, Local Pending Fallback & Two-Phase Flush + Partial Recovery | Professional · `Transactional Outbox` | Cross-Host · Feishu Pending & Flush | `zh` | Control-Plane (Setup + Dry-Run + Recovery) | 7 | Drive/media OAuth scope + WebP note, local pending fallback, Two-Phase Flush, partial upload keeps `synced` + manual retry cmd, `[INV-NO-PUBLIC-LEAK]` (×2), `[INV-NON-DESTRUCTIVE-MERGE]` (×2), `[INV-NO-POLLUTION]` (×2) | [06-feishu-illustrated-and-playbook.md](scenarios/06-feishu-illustrated-and-playbook.md) |
| **S16** | On-Demand `playbook` In-Chat `*inferred*` Propose-Then-Stop Confirmation & `sepia-write` Tier Lock | Professional · UI Craft & Streaming SSR | Cross-Host · Playbook & `sepia-write` | `zh` + `en` | In-chat preview + `1`-line receipt | 6 | In-chat `*inferred*` stop (0 files), finalized 3-section `asset_type: playbook`, locked concept-note `sepia-write`, `[INV-NO-FABRICATED-WHY]` (×3), `[INV-NON-DESTRUCTIVE-MERGE]`, `[INV-NO-POLLUTION]` | [06-feishu-illustrated-and-playbook.md](scenarios/06-feishu-illustrated-and-playbook.md) |

---

## 3. Consolidated Two-Seam Offline Verification Commands

```bash
# Seam 1 — Behavioral eval checker self-tests & full 16-scenario v2 suite integrity
python3 scripts/check_seam1_eval.py --self-test
python3 scripts/check_seam1_eval.py validate-suite

# Seam 2A — Dual-track illustrated Knowledge Asset hygiene & non-destructive merge checker
python3 scripts/check_knowledge_asset.py --self-test

# Seam 2B — Read-only Sink Preflight & config secret hygiene checker
python3 scripts/sink_preflight.py --self-test

# Score individual outputs from any fresh evaluation run
python3 scripts/check_seam1_eval.py check-reply --mode <visual_general|visual_pro|quick|circuit_breaker> --lang <zh|en> <reply.md>
python3 scripts/check_knowledge_asset.py <path/to/asset.md> [--previous <before.md>] --target <local|cloud>
python3 scripts/sink_preflight.py --sink auto --json
```
