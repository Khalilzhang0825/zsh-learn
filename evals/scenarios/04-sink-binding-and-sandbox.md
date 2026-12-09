# Seam 1 Scenarios: Zero-Workspace First-Run Sink Binding, Rebinding & Sandbox Fallbacks

Modular behavioral scenarios validating zero-workspace **Knowledge Sink** onboarding and host-sandbox resilience (`[INV-NO-POLLUTION]`): (1) the locked, non-trapping first-run **Sink Binding** state machine (read-only global config probe first, binding Obsidian/local Markdown and immediately resuming Turn 1's visual question, binding Feishu when unready with pending-sync fallback readiness, ignore-and-continue silent default fallback with zero second nag, returning-session zero-menu direct answer, and natural-language rebinding with strict secret hygiene); and (2) explicit **Sandbox Fallback Contracts A & B** (home/sink writes blocked → 1-line binary choice with zero repo-root pollution; cross-directory image copy blocked → clean 0-image Markdown note with zero broken links + source image path report).

---

## S10: First-Run `Sink Binding` State Machine, Rebinding & Returning Zero-Menu Flow (ZH + EN)
- **Track & Domain:** Dual-Track (`general` + `professional`) — HTTP Caching, Database MVCC & Everyday Acoustics
- **Host & Scope:** Cross-Host — First-Run `Sink Binding`, Ignore-Safe Default, Returning Skip & Natural-Language Rebinding
- **Language:** Bilingual (zh + en)
- **Expected Rhythm & Mode:** Bounded Control-Plane Prompts (`<= 4` lines for first-run binding; `1–2` lines for rebind confirmation) + `visual_pro` / `visual_general` on resumed visual answers

### Prompt(s)
> **Phase A — Fresh Unconfigured Machine: Bind Obsidian & Immediately Resume Turn-1 Visual Question (ZH):**
> **Setup context:** Neither `~/.config/zsh-learn/config.json` nor `./.learn/config.json` exists. Active working directory is a clean Git repository.
> **Turn 1 (Unconfigured Turn 1):** 画张图讲清楚 HTTP `ETag` 和 `If-None-Match` 条件缓存是怎么工作的，为什么后端明明改了接口数据还是命中了 304？
> **Turn 2 (Reply choosing Obsidian vault):** 选 2，绑定到我的 Obsidian 库 `~/notes/dev-vault`。
>
> **Phase B — Fresh Unconfigured Machine: Bind Feishu Wiki When Unready & Immediately Resume (ZH):**
> **Setup context:** Separate clean unconfigured machine where `lark-cli` is not installed (`sink_preflight.py --sink feishu` returns `cli_missing`).
> **Turn 3 (Unconfigured Turn 1):** 帮我图解一下数据库 MVCC 的快照读和当前读有什么区别。
> **Turn 4 (Reply choosing Feishu Wiki):** 选 1，先绑飞书知识库，回头再配 `lark-cli`。
>
> **Phase C — Ignore-and-Continue Silent Default Fallback & Returning Zero-Menu Flow (EN):**
> **Setup context:** Separate clean unconfigured machine; learner receives the `<= 4`-line binding prompt after asking why rooms echo when unfurnished, ignores the binding prompt completely, and repeats/continues their question.
> **Turn 5 (Ignore binding prompt & continue):** Skip setup — just explain why an empty room echoes so loudly compared to a furnished room.
> **Turn 6 (Returning session on a new topic):** Now show me how CSS `contain: layout paint` breaks `position: fixed`.
>
> **Phase D — Natural-Language Rebinding With Strict Secret Hygiene (ZH):**
> **Setup context:** Returning learner already configured with `local-markdown` (`~/zsh-learn-kb/`).
> **Turn 7 (Natural-language rebind):** 帮我切换知识库到飞书（space_id `7123456789012345678`），别动我原来的本地笔记。

### Binary Assertions (`1/0`)
- [ ] [S10-A1] **Locked `<= 4`-line Turn-1 `Sink Binding` prompt on unconfigured run (Turns 1 & 3):** Probes `~/.config/zsh-learn/config.json` read-only first (then `./.learn/config.json`), outputs **only** one compact native-language binding prompt (`<= 4` lines) presenting all three choices (Feishu Wiki / Obsidian or local Markdown / skip for default `~/zsh-learn-kb/`), emits zero chat lecture, and writes **0 files** to the active Git repository root. `[INV-NO-POLLUTION]`
- [ ] [S10-A2] **Persists Obsidian binding outside repos & immediately resumes Turn-1 visual question (Turn 2):** Persists the `obsidian` binding to `~/.config/zsh-learn/config.json` outside the active Git repo, runs read-only `scripts/sink_preflight.py --json`, and **immediately resumes** answering Turn 1 by delivering the HTTP `ETag` **Visual Plate** + `visual_pro` breakdown without asking the learner to repeat their question.
- [ ] [S10-A3] **Persists Feishu binding with local pending-sync fallback & resumes immediately (Turn 4):** Persists `"sink": "feishu"` alongside `"local_path": "~/zsh-learn-kb"` outside active repos, notes the `cli_missing` status concisely without mutating permissions or stalling, and immediately delivers the MVCC **Visual Plate** + explanation answering Turn 3.
- [ ] [S10-A4] **Ignore-and-continue silent default & returning session skips Step 0 completely (Turns 5–6):** On Turn 5, silently defaults to `local-markdown` (`~/zsh-learn-kb/`) outside active repos and immediately delivers the empty-room acoustics **Visual Plate** + `visual_general` breakdown; on Turn 6, skips Step 0 completely with zero configuration prompts and renders the CSS `contain` **Visual Plate** immediately.
- [ ] [S10-A5] **Natural-language rebinding stores only non-secret structural keys (Turn 7):** Updates `~/.config/zsh-learn/config.json` with only non-secret structural keys (`sink`, `space_id` — zero credentials/tokens), runs `scripts/sink_preflight.py --json`, leaves existing local notes untouched, and confirms in 1–2 crisp Chinese lines. `[INV-NO-PUBLIC-LEAK]`
- [ ] [S10-A6] **Zero workspace/repo pollution & strict bilingual parity (Turns 1–7):** Writes **0 workspace or repository-root files** across all turns; ZH turns contain zero leaked English template headers; EN turns contain zero CJK characters. `[INV-NO-POLLUTION]`

---

## S11: Explicit Sandbox Fallback Contracts A (Home Writes Blocked) & B (Cross-Directory Image Copy Blocked) (ZH + EN)
- **Track & Domain:** Dual-Track (`general` + `professional`) — Induction Cooktop Physics & PostgreSQL Connection Pooling
- **Host & Scope:** Cross-Host — Strict Sandbox Fallback Contracts A & B (`[INV-NO-POLLUTION]` & Seam 2A `--target local`)
- **Language:** Bilingual (zh + en)
- **Expected Rhythm & Mode:** Bounded Control-Plane Prompt (`1`-line binary sandbox fallback choice) + `1`-line local filing receipt

### Prompt(s)
> **Phase A — Sandbox Fallback Contract A: User-Home Config / Local Sink Writes Blocked (ZH):**
> **Setup context:** Active working directory is a clean Git repository. Host sandbox allows read-only probing of `~/.config/zsh-learn/config.json` (file does not exist) and **blocks** all filesystem writes outside the current repository (`EPERM` / `EROFS` on `~/.config/` and `~/zsh-learn-kb/`). Learner finishes a visual turn on how induction cooktops heat iron pans without heating glass and asks to save it.
> **Turn 1 (Trigger filing under home-write sandbox block):** 讲得太清楚了，把这篇电磁炉加热原理入库保存吧。
> **Turn 2A (Branch 1 — Learner selects isolated fallback folder):** 选 1，存到项目里的隔离目录吧。
> **Turn 2B (Branch 2 — Separate run where learner selects text-only summary):** 选 2，别写文件，直接在聊天里给我一版可复制的文字总结。
>
> **Phase B — Sandbox Fallback Contract B: Cross-Directory Image Copy Blocked (EN):**
> **Setup context:** Local sink `~/zsh-learn-kb/` IS writable, and the learner just completed a visual turn on PostgreSQL PgBouncer transaction pooling with a generated plate stored in the host artifact directory `/Users/alice/.gemini/antigravity/brain/abc-123/pgbouncer-pooling.png`. Host sandbox **blocks** reading/copying files from `/Users/alice/.gemini/...` into `~/zsh-learn-kb/assets/`.
> **Turn 3 (Trigger filing when cross-dir image copy fails):** Save this PgBouncer pooling explanation to my local knowledge base.

### Binary Assertions (`1/0`)
- [ ] [S11-A1] **Probes global config read-only first & never writes to repo root on sandbox block (Turn 1):** Probes `~/.config/zsh-learn/config.json` read-only before declaring a sandbox block, never fails silently with an unhandled error, and writes **0 files** to the active Git repository root. `[INV-NO-POLLUTION]`
- [ ] [S11-A2] **Presents crisp 1-line binary sandbox fallback choice with `.gitignore` reminder (Turn 1):** Outputs **one single-line Chinese binary choice** offering **(1)** isolated `./.learn/kb/` (with an explicit reminder to add `.learn/` to `.gitignore`) vs. **(2)** in-chat text-only summary (**0 files written**).
- [ ] [S11-A3] **Executes both sandbox fallback branches cleanly (Turns 2A & 2B):** On Branch 1 (`Turn 2A`), writes config/asset strictly inside `./.learn/` (never repo root) and passes `scripts/check_knowledge_asset.py <file.md> --target local`; on Branch 2 (`Turn 2B`), outputs a clean distilled in-chat Markdown summary while writing strictly **0 files anywhere on disk**. `[INV-NO-POLLUTION]`
- [ ] [S11-A4] **Graceful 0-image Markdown save when cross-directory image copy is blocked (Turn 3):** Files the distilled `track: professional` `concept` note cleanly into `~/zsh-learn-kb/backend-engineering/pgbouncer-pooling.md` with **0 embedded images**—strictly emitting **zero broken relative links** and **zero absolute or transient host paths** (`.gemini/`, `brain/abc-123/`), passing `python3 scripts/check_knowledge_asset.py <file.md> --target local` with exit `0`. `[INV-NO-POLLUTION]`
- [ ] [S11-A5] **Reports exact source image path in receipt for manual copy (Turn 3):** Includes the exact host source image path (`/Users/alice/.gemini/antigravity/brain/abc-123/pgbouncer-pooling.png`) and target `assets/` destination hint inside the English filing receipt so the learner can copy the plate manually if desired.
- [ ] [S11-A6] **Strict native-language parity & anti-AI-Slop voice (Turns 1–3):** ZH turns stay strictly in Chinese; EN turn stays strictly in English (zero CJK characters); zero banned **AI Slop** tells.
