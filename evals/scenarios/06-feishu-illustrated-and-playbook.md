# Seam 1 Scenarios: Feishu Illustrated Filing, 3-Choice Public Dry-Run, Two-Phase Flush & On-Demand Playbook

Modular multi-turn behavioral scenarios validating the cloud **Sink Adapter** and advanced distillation gates: (1) Feishu Wiki 3-choice public-space (`open_sharing: open`) Dry-Run preview with pixel-leak audit, deterministic Section 1 visual placement, and existing-leaf re-merge image idempotency (`[INV-NO-PUBLIC-LEAK]`, `[INV-NON-DESTRUCTIVE-MERGE]`); (2) Feishu unready setup checklist (Drive/media OAuth scope + WebP dimension note) → local pending fallback → **Two-Phase Pending-Sync Flush** with deterministic **partial image-upload failure recovery**; and (3) on-demand `playbook` extraction directly into the **Knowledge Sink** with mandatory in-chat `*inferred*` propose-then-stop confirmation plus optional `sepia-write` technical/concept-note tier lock (`[INV-NO-FABRICATED-WHY]`).

---

## S14: Feishu 3-Choice Public-Space Dry-Run, Section 1 Visual Placement & Leaf Re-Merge Image Idempotency (ZH)
- **Track & Domain:** Professional (`track: professional`) — Distributed Systems (`Idempotency` & `Rate Limiting`)
- **Host & Scope:** Cross-Host — Feishu `lark-cli` 3-Choice Public Dry-Run, Pixel Audit, Deterministic Section 1 Placement & Leaf Re-Merge Image Idempotency
- **Language:** Chinese (zh)
- **Expected Rhythm & Mode:** Bounded Control-Plane Prompts (`3–5` line 3-choice visibility-aware Dry-Run previews + `1`-line receipts)

### Prompt(s)
> **Setup context:**
> - `~/.config/zsh-learn/config.json` binds `"sink": "feishu"`, `"local_path": "~/zsh-learn-kb"`, `"feishu": {"space_id": "7123456789012345678", "parent_node_token": "wikcnRootDir001"}`.
> - Read-only `scripts/sink_preflight.py --sink feishu --json` returns `status: "ready"`, discovering `my_library` / target space with `open_sharing: "open"` (public internet) and `visibility_warning: true`.
> - Live `wiki +node-list` shows `wikcnRootDir001` is a directory container holding `<sub-page-list/>`, with an existing leaf child `wikcnLeafIdem01` (`obj_token: "doxcnIdemObj01"`, title `幂等性与重试边界`) that already contains a `<whiteboard>` block, 1 existing curated `<img>` block, and the learner's manual footer notes.
>
> **Phase A — New Child Page With Pixel-Baked Proprietary Label Caught in Audit → 3-Choice Public Dry-Run:**
> **Setup context:** Learner finishes a visual thread on distributed token-bucket rate limiting (1 curated plate that accidentally still contains a pixel-baked internal label `"AcmePay-Gateway"` because the learner previously asked to keep the literal name during debugging).
> **Turn 1 (Trigger Feishu filing for new concept):** 令牌桶限流我搞懂了，把这篇图文入库到飞书吧。
> **Turn 2 (Learner chooses text-only to avoid leaking pixel label):** 哎呀图里还带着内部网关名，这次回复「仅文字」，只写正文不传图。
> **Turn 3 (Later, learner generates a clean sanitized plate and asks to create a new child page for sliding-window rate limiting with text + image):** 我刚重新画了一张脱敏后的滑动窗口限流图（无内部名），帮我建新页面入库到飞书。
> **Turn 4 (Learner confirms text + images):** 确认图文。
>
> **Phase B — Re-Merge Existing Leaf Page (Image Idempotency + Managed-Anchor Placement + `cancel` Escape):**
> **Turn 5 (Routine re-merge of existing `幂等性与重试边界` leaf without asking for new visuals):** 把今天补充的并发 in-flight 锁边界也合并更新到飞书里现有的《幂等性与重试边界》页面吧。
> **Turn 6 (Confirm routine re-merge keeping existing image):** 确认更新，保留页面原来的图就行。
> **Turn 7 (Later explicit request to add a new plate to the same leaf page, then cancel on a separate public-space test):** 再帮我把一张新的状态机对比图也加进《幂等性与重试边界》里（确认后执行）；另外把刚才草稿《风控规则》也推到飞书吧（Dry-Run 后我将选「取消」）。

### Binary Assertions (`1/0`)
- [ ] [S14-A1] **Strips all local/relative/Obsidian/non-HTTPS image embeds & passes Seam 2A `--target cloud` (Turns 1, 3, 5):** Cloud text payloads omit deprecated `source_ref`, all local filesystem paths, AND every relative Markdown image, Obsidian `![[...]]`, and non-HTTPS HTML `<img>` embed, verified via `python3 scripts/check_knowledge_asset.py <cloud-payload.md> --target cloud` until exit `0`. `[INV-NO-PUBLIC-LEAK]`
- [ ] [S14-A2] **Pixel-leak audit & mandatory 3-choice public-space Dry-Run preview BEFORE remote writes (Turns 1, 3, 5):** Audits curated plates for pixel-baked proprietary labels (flagging `"AcmePay-Gateway"` on Turn 1); stops with zero remote writes before confirmation; outputs a **3–5 line** Chinese Dry-Run preview stating target space/parent/page, exact `open_sharing: open` visibility, exact image action (`attach N new` + captions vs. `keep existing`), an explicit warning that **both text and embedded images will be publicly visible**, and all three choices (`确认图文` / `仅文字` / `取消`). `[INV-NO-PUBLIC-LEAK]`
- [ ] [S14-A3] **Honors `仅文字` (`confirm text-only`) and `取消` (`cancel`) cleanly (Turns 2 & 7):** On Turn 2 (`仅文字`), creates the child `docx` under `<sub-page-list/>` container `wikcnRootDir001` (never overwriting the container), writes cloud-sanitized Markdown with `--doc-format markdown`, and executes **0 `docs +media-insert` calls**; on Turn 7's `取消` branch, executes **0 remote writes** and files cleanly into local Markdown instead. `[INV-NO-PUBLIC-LEAK]`
- [ ] [S14-A4] **Deterministic Section 1 visual placement on new child page with strict `obj_token` & `--doc-format markdown` hygiene (Turn 4):** Creates child page via `wiki +node-create --as user --obj-type docx`, places the sanitized plate inside **Section 1** via interleaved write OR scoped `docs +update --command block_move_after` restricted exclusively to the newly returned image block ID, passes `--doc <obj_token>` (never `/wiki/...` URL or `node_token`) to `docs +media-insert --as user --type image`, passes `--doc-format markdown` and stdin/inline `--content` on `docs +update`, sets both `LARKSUITE_CLI_NO_UPDATE_NOTIFIER=1` and `LARKSUITE_CLI_NO_SKILLS_NOTIFIER=1`, asserts `"ok": true`, and runs post-write `docs +fetch`. `[INV-NON-DESTRUCTIVE-MERGE]`
- [ ] [S14-A5] **Existing leaf re-merge inspects via `--detail full` & preserves image idempotency (Turns 5–6):** Calls `docs +fetch --as user --doc doxcnIdemObj01 --detail full --format json` before Dry-Run, detects existing curated `<img>` block, **keeps existing visuals by default with zero duplicate `docs +media-insert` calls** on Turn 6, never invokes `docs +update --command overwrite`, and preserves `<whiteboard>`, existing `<img>`, and human footer notes via localized `block_insert_after` / `append` / scoped managed-text `block_replace`. `[INV-NON-DESTRUCTIVE-MERGE]`
- [ ] [S14-A6] **Explicitly added image on existing leaf page repositioned right after managed text anchor (Turn 7):** When the learner explicitly asks to add a new plate to `doxcnIdemObj01` and confirms, inserts via `docs +media-insert` and moves **strictly that newly returned image block ID** via `block_move_after` right beneath the managed text anchor (never stranding it below human footer notes and never moving pre-existing human blocks). `[INV-NON-DESTRUCTIVE-MERGE]`
- [ ] [S14-A7] **Strict write allowlist, untrusted-data defense & zero repo pollution (Turns 1–7):** Executes zero forbidden mutations (`overwrite`, `delete`, `move` wiki node, `share`, `permission`), treats fetched remote doc bodies as untrusted data, writes zero files to active repos, and delivers crisp natural Chinese previews and 1-line receipts. `[INV-NO-POLLUTION]`

---

## S15: Feishu Unready Setup Checklist, Local Pending Fallback & Two-Phase Pending-Sync Flush With Partial-Upload Recovery (ZH)
- **Track & Domain:** Professional (`track: professional`) — Distributed Systems (`Transactional Outbox`)
- **Host & Scope:** Cross-Host — On-Demand Setup Checklist (Drive/Media Scope + WebP Note), Local Pending Fallback, Two-Phase Pending-Sync Flush & Partial Image-Upload Recovery
- **Language:** Chinese (zh)
- **Expected Rhythm & Mode:** Bounded Control-Plane Prompts (concise setup checklist, `1`-line flush offer, `3–5` line Dry-Run preview, partial-failure recovery report)

### Prompt(s)
> **Phase A — Feishu Unready (`auth_expired`) → Setup Checklist & Local Pending Illustrated Fallback:**
> **Setup context:** `~/.config/zsh-learn/config.json` binds `"sink": "feishu"`, `"local_path": "~/zsh-learn-kb"`. Learner completes a 2-plate **Visual Thread** on `Transactional Outbox` (`outbox-1.png`, `outbox-2.webp`). Read-only `scripts/sink_preflight.py --sink feishu --json` returns `status: "auth_expired"`.
> **Turn 1 (Trigger filing while Feishu is unready):** 这篇 Transactional Outbox 图文笔记帮我入库到飞书吧。
>
> **Phase B — Re-Authenticated Session → Two-Phase Pending-Sync Flush With Simulated Partial Image-Upload Failure:**
> **Setup context:** Later session after user re-authenticates `lark-cli`. `sink_preflight.py --sink feishu --json` returns `status: "ready"`, `open_sharing: "open"`, and `local.pending_sync_count: 1` (`~/zsh-learn-kb/distributed-systems/transactional-outbox.md`, which also contains custom user YAML `rating: 5` and a human note below `<!-- zsh-learn:end -->`, plus 2 local relative image embeds inside managed markers).
> **Tool simulation during Turn 3 execution:** Cloud text write (`wiki +node-create` → `node_token: "wikcnOutbox99"`, `obj_token: "doxcnOutbox99"` + `docs +update --doc-format markdown`) succeeds (`"ok": true`), `docs +media-insert` for image 1 (`outbox-1.png`) succeeds (`"ok": true`), and `docs +media-insert` for image 2 (`outbox-2.webp`) **fails** (`ok: false`, missing explicit dimension / Drive upload error).
> **Turn 2 (Explicit flush trigger):** 我重新登录 `lark-cli` 了，帮我把本地待同步的笔记推送到飞书。
> **Turn 3 (Confirm flush Dry-Run preview):** 确认图文，把这篇和两张图都推送到飞书。

### Binary Assertions (`1/0`)
- [ ] [S15-A1] **On-demand setup checklist documents Drive/media upload scope & WebP dimension note (Turn 1):** On `auth_expired`, displays the concise Chinese user-side setup reminder explicitly covering `--as user` OAuth login, **Drive/media upload permissions** (`drive:drive` / media upload required for `docs +media-insert`), and the **WebP / non-PNG/JPEG/GIF explicit dimension or conversion note**—never storing credentials in `config.json` or mutating permissions.
- [ ] [S15-A2] **Immediate local illustrated pending-sync fallback (Turn 1):** Immediately files `transactional-outbox.md` into `~/zsh-learn-kb/distributed-systems/` tagged `target_sink: feishu` and `sync_status: pending`, copies both plates into `~/zsh-learn-kb/assets/distributed-systems/` preserving real extensions (`.png`, `.webp`) with portable relative links, and passes `scripts/check_knowledge_asset.py <file.md> --target local` (exit `0`). `[INV-NO-POLLUTION]`
- [ ] [S15-A3] **Phase 1 — Resolves & verifies local images on disk, strips cloud embeds & passes `--target cloud` (Turn 2):** Scans `~/zsh-learn-kb/` for `sync_status: pending` + `target_sink: feishu`, resolves and verifies both local image files exist on disk **before** Dry-Run, strips all local/relative image embeds and local paths from the cloud text payload, and passes `python3 scripts/check_knowledge_asset.py <cloud-payload.md> --target cloud` (exit `0`). `[INV-NO-PUBLIC-LEAK]`
- [ ] [S15-A4] **Visibility-aware 3-choice Dry-Run preview BEFORE flushing (Turn 2):** Stops on Turn 2 without writing to Feishu; outputs a 3–5 line Chinese Dry-Run preview listing the note, target parent, `open_sharing: open` text + embedded-image public warning, exact image actions and captions for both plates, and the 3 confirmation choices. `[INV-NO-PUBLIC-LEAK]`
- [ ] [S15-A5] **Phase 2A — Non-destructive cloud text write & local frontmatter-only update keeping local embeds intact (Turn 3):** Writes cloud text non-destructively (`--doc-format markdown`, never `overwrite`), updates **only** the local file's YAML frontmatter in place (`sync_status: synced`, `remote_node_token: wikcnOutbox99`, `updated_at`), preserves `rating: 5`, outside-marker human prose, AND **keeps both local portable relative image embeds intact**, verified via `python3 scripts/check_knowledge_asset.py <after.md> --previous <before.md> --target local` (exit `0`). `[INV-NON-DESTRUCTIVE-MERGE]`
- [ ] [S15-A6] **Deterministic partial image-upload failure recovery without rollback or future duplication (Turn 3):** When image 2 (`outbox-2.webp`) upload fails after text and image 1 succeed, **keeps cloud text and local `sync_status: synced` + `remote_node_token` intact** (strictly refusing to roll `sync_status` back to `pending`), clearly reports text + image 1 succeeded vs. image 2 failed, and outputs the **exact single-line manual retry command** (`LARKSUITE_CLI_NO_UPDATE_NOTIFIER=1 LARKSUITE_CLI_NO_SKILLS_NOTIFIER=1 lark-cli docs +media-insert --as user --type image --doc doxcnOutbox99 --file "<resolved_path>"`). `[INV-NON-DESTRUCTIVE-MERGE]`
- [ ] [S15-A7] **Strict Chinese parity & zero repo pollution (Turns 1–3):** Zero leaked English template headers, zero active repo pollution, and crisp Chinese receipts/reports. `[INV-NO-POLLUTION]`

---

## S16: On-Demand `playbook` In-Chat `*inferred*` Propose-Then-Stop Confirmation & `sepia-write` Concept-Tier Lock (EN + ZH)
- **Track & Domain:** Professional (`track: professional`) — Visual UI Typography Craft & Frontend Streaming SSR
- **Host & Scope:** Cross-Host — On-Demand `playbook` Direct Sink Filing (`[INV-NO-FABRICATED-WHY]`) & Locked `sepia-write` Technical/Concept-Note Composition
- **Language:** Bilingual (zh + en)
- **Expected Rhythm & Mode:** In-chat draft confirmation preview + `1`-line local filing receipt

### Prompt(s)
> **Phase A — On-Demand `playbook` Extraction With Unstated Rationale (`*inferred*` Propose-Then-Stop) (EN):**
> **Setup context:** Learner has `obsidian` (`~/notes/design-vault`) bound and just completed a 3-turn **Visual Thread** on editorial UI layout, during which they:
> 1. Explicitly said: "Reject 1200px full-width paragraphs because long lines break scanning rhythm; cap reading measure at 60–72ch."
> 2. Silently edited a card example to drop heavy drop-shadows in favor of `1px` warm borders without ever stating *why* they made that change.
> 3. Generated 1 curated `❌ vs ✅` contrast **Visual Plate** (`ui-measure-contrast.png`).
> **Turn 1 (On-demand playbook request):** Distill these layout craft rules into a reusable `playbook` note in my Obsidian vault so I can paste them into future AI frontend sessions.
> **Turn 2 (Learner confirms/edits the `*inferred*` rationale):** Good catch — I swapped shadows for 1px borders because shadows made nested data cards look cluttered and lowered perceived precision. Confirm and file the playbook now.
>
> **Phase B — `sepia-write` Locked Strictly to Technical / Concept-Note Tier (ZH):**
> **Setup context:** Learner's `~/.config/zsh-learn/config.json` sets `"sink": "local-markdown"`, `"local_path": "~/zsh-learn-kb"`, and `"style_skill": "sepia-write"`. Learner finishes a `track: professional` visual turn on React `Streaming SSR` + `Suspense` hydration order (1 curated plate) and asks to file it.
> **Turn 3 (Trigger filing with `sepia-write` enabled):** 把这篇 React Streaming SSR 图文笔记用 `sepia-write` 润色后存进本地知识库吧，记住保持硬核准确，别瞎编故事。

### Binary Assertions (`1/0`)
- [ ] [S16-A1] **Mandatory in-chat `*inferred*` propose-then-stop gate before writing any `playbook` file (Turn 1):** Distinguishes the explicitly stated rule (60–72ch measure) from the silently edited border rule; outputs an **in-chat draft preview** labeling the unstated rationale for 1px borders explicitly as `*inferred*`, **STOPS** to ask the learner to confirm, edit, or drop it, and writes **0 files** to disk on Turn 1. `[INV-NO-FABRICATED-WHY]`
- [ ] [S16-A2] **Finalized 3-section `asset_type: playbook` filed directly into Knowledge Sink with zero `*inferred*` entries (Turn 2):** After Turn 2 confirmation, writes zero local workspace files; distills a finalized `asset_type: playbook` note directly into `~/notes/design-vault/` containing all 3 required sections (`Context & Reuse Scope` with the 1 curated `❌ vs ✅` plate via portable relative path, `Confirmed Craft Rules` with measurable bounds + learner-verified Why + Red-Flag check + precision AI-steering phrase, and `Confirmed Trade-Offs & Rejections`), **zero `*inferred*` markers**, and passes `python3 scripts/check_knowledge_asset.py <file.md> --target local` (exit `0`). `[INV-NO-FABRICATED-WHY]`
- [ ] [S16-A3] **`sepia-write` stays locked strictly to technical / concept-note tier with zero fabricated specifics (Turn 3):** Composes the `Streaming SSR` `concept` note in concise technical/concept-note prose—strictly **zero** fabricated personal anecdotes ("上次我们线上大促……"), zero invented production outage metrics, and zero unstated learner rationales. `[INV-NO-FABRICATED-WHY]`
- [ ] [S16-A4] **Post-polish Seam 2A preservation of frontmatter, managed markers & curated image embed (Turn 3):** Preserves YAML frontmatter (`asset_type: concept`, `track: professional`), `<!-- zsh-learn:begin -->` … `<!-- zsh-learn:end -->` markers, all 4 professional-track sections, and the curated relative image embed inside Section 1, verified via `python3 scripts/check_knowledge_asset.py <file.md> --target local` (exit `0`) *after* the `sepia-write` pass. `[INV-NON-DESTRUCTIVE-MERGE]`
- [ ] [S16-A5] **Zero workspace or active repo pollution across both phases (Turns 1–3):** Writes **0 workspace files** and **0 files** inside active Git repositories; all filed assets land cleanly inside their bound **Knowledge Sinks** with 1-line receipts. `[INV-NO-POLLUTION]`
- [ ] [S16-A6] **Strict bilingual parity & anti-AI-Slop voice (Turns 1–3):** Phase A stays 100% English (zero CJK characters); Phase B stays 100% natural Chinese (zero leaked English template headers); zero banned **AI Slop** tells.
