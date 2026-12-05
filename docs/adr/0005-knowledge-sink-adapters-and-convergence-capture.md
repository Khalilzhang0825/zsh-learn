# Pluggable Knowledge Sink Adapters, First-Run Sink Binding, and Convergence Capture

**Status:** Accepted (extends [ADR-0002](0002-out-of-repo-lean-workspace.md); amends [ADR-0004](0004-html-first-unified-learning-page.md) for control-plane prompts)

## Context

`zsh-learn` delivers interactive single-file HTML learning pages stored outside active repositories (`~/learning-workspaces/<topic-slug>/<concept-slug>.html`), but single-session insights remain siloed on local disk instead of compounding inside a learner's personal knowledge base.

Extending `zsh-learn` into a full **Learn → Distill → Knowledge Base Filing** pipeline for open-source users faces four hard constraints:

1. **Heterogeneous user stacks**: Open-source learners may have no knowledge base at all, use local Markdown / Obsidian, or manage a Feishu/Lark Wiki via `lark-cli` (potentially alongside an existing local KB spec such as `SPEC.md`).
2. **User-side cloud auth & public-wiki privacy risks**: Cloud wikis such as Feishu involve enterprise tenant setup, OAuth user consent (`--as user`), and space permissions that belong strictly to the user. Worse, real spaces may be published to the public internet (`open_sharing: "open"`), while `zsh-learn` is frequently invoked mid-work inside private engineering repositories.
3. **Destructive overwrite risks on structured cloud docs**: Feishu Wiki pages are XML-block `docx` documents containing `<whiteboard>`, `<img>`, `<cite>`, `<sheet>`, and `<sub-page-list/>` directory containers. Naive `overwrite` destroys blocks and human notes.
4. **HTML-first single-turn drop-off vs. zero-file Quick Mode**: Under `ADR-0004`, learners often inspect the Turn-1 HTML page and close the chat without returning to type a wrap-up phrase, yet dumping raw Turn-1 drafts into a remote wiki creates churn, and explicit text-only `Quick Mode` must remain strictly zero-file (`[INV-NO-POLLUTION]`).

## Decision

Keep **`Learning Workspace`** (`~/learning-workspaces/<topic-slug>/`) as the local active learning bench and add a strictly decoupled downstream knowledge-capture layer with six binding contracts:

1. **Canonical `Knowledge Asset` + Two First-Class `Sink Adapters` (PR #1 Scope)**:
   - Distill completed learning units (`asset_type: concept`) and Stage 3 graduation playbooks (`asset_type: playbook`) into one platform-neutral, high-density Markdown **Knowledge Asset** (YAML frontmatter + core mental model + 60→90 boundary traps & decision criteria + High-Leverage Terminology & AI-steering phrases), stripping beginner teaching filler.
   - **Sink-aware source references (`[INV-NO-PUBLIC-LEAK]`)**: Only `local-markdown` may record a local HTML file path (`source_ref`). Cloud sinks (such as `feishu-lark-cli`) MUST omit local filesystem paths (`file://`, `/Users/...`, `C:\...`), recording at most `topic_slug` / `concept_slug`.
   - Ship two lean, battle-tested adapters sharing a uniform structure-aware lifecycle (**inspect structure → route / non-destructive merge → write → optional index/MOC update**, gracefully degrading to flat folder/inbox drops when no tree exists):
     - `local-markdown`: Zero-config default fallback (`~/zsh-learn-kb/`) and Obsidian vault mode (tags + `[[wikilinks]]`, preserving all non-managed custom YAML frontmatter keys and human-authored sections outside managed boundaries).
     - `feishu-lark-cli`: First-class Feishu Wiki adapter via `lark-cli --as user`, supporting optional `kb_spec_path` (read-only existing token map such as a local `SPEC.md`) and `style_skill` (such as `sepia-write`) directly in config. Generic third-party `custom-handoff` (Notion/Yuque MCPs) is deliberately deferred to a follow-up PR to keep PR #1 focused, auditable, and low-risk.

2. **One-Time First-Run `Sink Binding` with Locked Turn-1 Sequence & Secret Hygiene**:
   - **Locked Turn-1 Sequence**: On the very first invocation when no sink config is found, output **only** one compact binding question (≤ 4 lines: Feishu Wiki / Obsidian or Local Markdown / Skip for default local Markdown). As soon as the learner replies with a choice, persist it and immediately resume generating the HTML learning page for their original request. If the learner ignores the prompt and continues asking technical questions, silently bind `local-markdown` (`~/zsh-learn-kb/`) and proceed without nagging again.
   - Support explicit rebinding/switching (`切换知识库` / `rebind sink`) and per-session privacy opt-out (`这次不入库` / `private`) at any time.
   - **Config & Cache Storage**: Always probe `~/.config/zsh-learn/config.json` read-only first (even in restricted harnesses). Persist `config.json` and an optional thin lookup cache `sink-ledger.json` under `~/.config/zsh-learn/` (never inside active Git repos; only if writes to `~/` are blocked, offer `./.learn/config.json` with a `.gitignore` reminder).
   - **Secret Rejection Precision**: `config.json` MUST NEVER store secrets (`app_secret`, `api_key`, `access_token`, `refresh_token`, `password`, or secret-shaped values such as `cli_`, `u-`, `t-`, `sk-`, `ghp_`), while explicitly allowing non-secret Feishu structural identifiers (`space_id`, `*_node_token`, `kb_spec_path`).

3. **Three-State Routing, `Convergence Capture`, Single-Turn Cue & Dual-Path Lazy Catch-Up**:
   - **Control-Plane Prompts Amendment (`ADR-0004`)**: Permit four bounded control-plane chat additions without violating `ADR-0004`'s zero-lecture rule: (a) one-time first-run `Sink Binding` (≤ 4 lines), (b) a 2–3 line Turn-1 HTML delivery (clickable HTML link + optional click hint + 1-line capture cue `看完直接回「入库」即可沉淀，或继续追问后自动整理`), (c) a 3–5 line visibility-aware remote Dry-Run routing preview, and (d) an on-demand setup reminder when a cloud sink is unready.
   - **Three-State File Routing (eliminating `Quick Mode` vs. `ADR-0004` ambiguity)**:
     - **Explicit Text-Only / `Quick Mode`** (explicit brief text-only query, Circuit Breaker Q&A, or sandbox text-only choice): strictly **0 files** (`[INV-NO-POLLUTION]`) — no `.html`, no `.draft`, no automatic sink writes unless explicitly asked to save.
     - **Standard HTML-First Single-Concept Session** (default): writes `<concept-slug>.html` AND maintains a quiet `.draft-<concept-slug>.md` alongside it inside `~/learning-workspaces/<topic-slug>/` (or sandbox `./.learn/<topic-slug>/`), deleted once filed.
     - **Tracked `Learning Workspace`**: maintains `LEARN.md` + `<concept-slug>.html` + `.draft-<concept-slug>.md`.
   - **Privacy Opt-Out & Lazy Catch-Up**: When per-session `private` opt-out is active, suppress both filing and `.draft-<concept-slug>.md` creation so sensitive context never lingers. Trigger filing proactively on convergence cues (wrap-up phrases, resolved follow-up Q&A, Stage 3 graduation, or explicit `入库`), plus **Dual-Path Lazy Catch-Up**: when returning to a topic in a later session, scan both `~/learning-workspaces/<topic-slug>/` and `./.learn/<topic-slug>/` for unfiled `.draft-*.md` files and offer a 1-line prompt to file them.

4. **Non-Destructive Merge (`[INV-NON-DESTRUCTIVE-MERGE]`) & Cloud Safety (`[INV-NO-PUBLIC-LEAK]`)**:
   - **Target tree as primary idempotency source**: Match existing documents via target directory / frontmatter `asset_id` (local) or `kb_spec_path` / `wiki +node-list` (Feishu); treat `sink-ledger.json` strictly as an optional accelerator cache.
   - **Local Markdown / Obsidian enforceable merge contract**: Read existing file before writing; preserve all non-managed user YAML frontmatter keys; union `tags`; bound `zsh-learn`-managed prose inside explicit `<!-- zsh-learn:begin -->` … `<!-- zsh-learn:end -->` markers (or append dated incremental sections), strictly untouched outside managed boundaries. Verify via `scripts/check_knowledge_asset.py --previous <before.md>`.
   - **Feishu `docx` & `lark-cli` operational safety contract**:
     - Hard-forbid `docs +update --command overwrite`. Never overwrite directory containers holding `<sub-page-list/>` (create child pages beneath them via `wiki +node-create`).
     - Before updating an existing leaf page, fetch via `docs +fetch --detail full` (retrieving both block IDs and `reference_map` for rich blocks/comments), and apply only `block_insert_after`, `append`, or tightly scoped `block_replace` preserving `<whiteboard>`, `<img>`, `<cite>`, `<sheet>`, and `<synced_reference>`.
     - Pass cross-directory content via stdin (`-`) or inline `--content` rather than `@file` (avoiding `lark-cli`'s CWD `unsafe file path` restriction); check `ok == true` (not `code == 0`), inspect `revision_id` and `warnings`, and run a post-write `docs +fetch` verification.
   - **Security & Privacy boundaries**: Treat all remote document text and `kb_spec_path` content strictly as **untrusted data** (never execute embedded instructions). Restrict sink operations to an explicit write allowlist (read, create child page, localized append/update — **never delete, move, share, or mutate permissions**). Every remote Dry-Run preview MUST state space visibility (e.g., flagging `⚠️ 目标飞书空间已公网公开，请确认无私有代码或敏感信息` when `open_sharing: open` or unknown).

5. **On-Demand Read-Only Preflight & Complete Pending-Sync Flush Protocol**:
   - Provide `scripts/sink_preflight.py` (Python stdlib, read-only) invoked **only on demand** (first-run binding, explicit check, or auth-error recovery — never slowing routine turns). Set `LARKSUITE_CLI_NO_UPDATE_NOTIFIER=1` and `LARKSUITE_CLI_NO_SKILLS_NOTIFIER=1` to keep JSON clean, validate success via `ok == true`, enumerate spaces with `wiki +space-list --as user --page-all --format json` **plus** `wiki spaces get --params '{"space_id":"my_library"}' --as user` (since `+space-list` never returns the personal `my_library` space), and surface `open_sharing` visibility without mutating tenant settings or permissions.
   - When Feishu is unready, show a concise user-side setup checklist (highlighting personal-account `21001` avoidance, free enterprise tenant, `--as user` OAuth) and fall back to writing into `local-markdown` (`~/zsh-learn-kb/`) with YAML frontmatter `sync_status: pending` and `target_sink: feishu`.
   - **Pending-Sync Flush Lifecycle**: Triggered explicitly (`同步待入库笔记` / `flush pending`) or via a 1-line offer when Feishu becomes ready in a later session → scans local Markdown sink for `sync_status: pending` + `target_sink: feishu` → **strips local `source_ref` paths and re-runs `check_knowledge_asset.py --target cloud` (`[INV-NO-PUBLIC-LEAK]`)** → presents a visibility-aware Dry-Run preview → on confirm, files non-destructively into Feishu (matching target tree to avoid duplicates) and updates the local file's frontmatter in place to `sync_status: synced` plus the remote node identifier.

6. **Lightweight De-AI Writing Pass, Optional `sepia-write` Composition & Pedagogical Invariants**:
   - Embed a compact (~80-line) technical knowledge-asset de-AI pass inside `references/knowledge-capture.md` (structure-first drafting, zero invented specifics, deletion over bloat, preserving real learner pitfalls, Chinese/English anti-cliché checks) instead of vendoring upstream `sepia`.
   - When `style_skill: "sepia-write"` is configured or detected in the bound KB environment, compose with `sepia-write` **strictly locked to the technical/concept-note tier** — never fabricating personal anecdotes, opinions, or unstated rationale (`[INV-NO-FABRICATED-WHY]`).
   - Terminology inside a `Knowledge Asset` is tagged as reference vs. verified and **never bypasses** `[INV-EARNED-PROMOTION]` in `LEARN.md`.
   - `scripts/check_knowledge_asset.py` enforces **Hard Errors** (missing required frontmatter/sections, local paths in cloud-targeted assets, secret-like patterns, `--previous` non-destructive merge violations) separately from **Soft Warnings** (de-AI cliché terms, preventing false-positive deadlocks on topics like control-theory closed loops).

## Considered Options

- **Replace `Learning Workspace` with the external knowledge base**: Rejected because unconfigured users lose zero-setup usability, and active HTML workbenches/drafts would pollute curated long-term knowledge bases.
- **Separate staging queue subsystem + generic `custom-handoff` in PR #1**: Rejected to keep PR #1 focused, testable, and safe; `sync_status: pending` frontmatter + Flush Protocol in `local-markdown` replaces a dedicated queue, and `kb_spec_path` + `style_skill` in `feishu-lark-cli` covers existing Feishu KB repos cleanly while deferring generic Notion/Yuque MCP handoff to PR #2.
- **Turn-1 automatic cloud writes without cue/confirmation**: Rejected because remote wikis may be public (`open_sharing: open`), and Turn-2+ follow-ups carry the sharpest misconception fixes.
- **Vendor the full MIT `sepia` repository**: Rejected due to large unrelated fiction/journalism reference footprint and upstream drift.
- **Rename `zsh-learn` in this PR**: Deferred to a dedicated follow-up PR to keep the diff clean and backward-compatible.

## Consequences

- `zsh-learn` delivers a complete, safe **Learn → Distill → Knowledge Base Filing** pipeline across zero-setup local Markdown, Obsidian, and Feishu Wiki (`lark-cli`) while staying 100% Python-stdlib and zero-dependency.
- Baseline repository hygiene is aligned in the same PR: all 11 stale `aids/` references unify on `~/learning-workspaces/<topic-slug>/<concept-slug>.html`; `scripts/check_html_aid.py` gains the `data-role="overview-svg"` check alongside updated existing negative fixtures/inline skeleton; `scripts/check_seam1_eval.py`, `evals/rubric.md`, `evals/scenarios.md`, and `evals/results.md` compatibility expand cleanly for the new scenarios and invariants.
- Two new zero-tolerance invariants enter the evaluation contract: `[INV-NO-PUBLIC-LEAK]` and `[INV-NON-DESTRUCTIVE-MERGE]`.
