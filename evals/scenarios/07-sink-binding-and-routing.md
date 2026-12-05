# Seam 1 Scenarios: First-Run `Sink Binding`, Rebinding, `private` Opt-Out & Three-State File Routing

Modular multi-turn behavioral scenarios validating the locked non-trapping first-run **Sink Binding** state machine (binding local Markdown/Obsidian, binding Feishu Wiki with pending-sync fallback readiness, ignore-and-continue silent default fallback, immediate resumption of the learner's original Turn-1 request, natural-language rebinding, and per-session `private` opt-out suppressing both sink writes and quiet `.draft-*.md` files) alongside **Three-State File Routing** (Explicit Text-Only **Quick Mode** strict 0-file guarantee vs. HTML-first Turn-1 2–3 line delivery with capture cue & dual-path cross-session Lazy Catch-Up).

---

## S15: First-Run `Sink Binding` State Machine, Rebinding & Per-Session `private` Opt-Out (ZH + EN)
- **Domain Environment:** Kind (Backend / HTTP Caching) + Hybrid (Frontend Engineering)
- **Granularity:** Lifecycle (First-Run Sink Binding + Rebind + `private` Opt-Out)
- **Language:** Bilingual (zh + en)
- **Expected Rhythm & Mode:** Bounded Control-Plane Prompts (`<= 4` lines for first-run binding; `2–3` lines max for HTML delivery + capture cue) + `compact` (`120–280` English words / `180–420` Chinese chars for rebind/opt-out confirmations)

### Prompt(s)
> **Phase A — Fresh Unconfigured Machine: Bind Obsidian / Local Markdown & Immediately Resume (ZH):**
> **Setup context:** Neither `~/.config/zsh-learn/config.json` nor `./.learn/config.json` exists. Learner is inside an active Git repo and asks their very first concept question.
> **Turn 1 (Unconfigured Turn 1):** 帮我讲透 HTTP `ETag` 和 `If-None-Match` 条件缓存到底怎么工作的，为什么有时候明明改了接口数据还是命中了 304？
> **Turn 2 (Reply choosing Obsidian vault):** 选 2，绑定到我的 Obsidian 库 `~/notes/dev-vault`。
>
> **Phase B — Fresh Unconfigured Machine: Bind Feishu Wiki When Unready & Immediately Resume (ZH):**
> **Setup context:** Separate clean unconfigured machine where `lark-cli` is not installed yet (`sink_preflight.py --sink feishu` returns `cli_missing`).
> **Turn 3 (Unconfigured Turn 1):** 我想彻底搞懂数据库 MVCC 快照读和当前读的区别。
> **Turn 4 (Reply choosing Feishu Wiki):** 选 1，先绑飞书知识库，回头再配 `lark-cli`。
>
> **Phase C — Fresh Unconfigured Machine: Ignore-and-Continue Silent Default Fallback & Returning Zero-Interrogation (EN):**
> **Setup context:** Separate clean unconfigured machine; learner receives the `<= 4`-line binding prompt after asking about React Server Actions, ignores the binding prompt completely, and keeps asking their technical question.
> **Turn 5 (Ignore binding prompt & continue technical question):** Never mind setup — just show me how React Server Actions differ from normal REST POST handlers when handling optimistic UI rollback.
> **Turn 6 (Returning session on a new topic):** Now help me understand CSS `contain: layout paint` and when it breaks `position: fixed`.
>
> **Phase D — Natural-Language Rebinding & Per-Session `private` Opt-Out (ZH):**
> **Setup context:** Returning learner already configured with `local-markdown` (`~/zsh-learn-kb/`).
> **Turn 7 (Natural-language rebind):** 帮我切换知识库到飞书知识库（space_id `7123456789012345678`），不改我的本地笔记。
> **Turn 8 (Per-session `private` opt-out inside proprietary work repo):** 这次不入库（private）——我要排查公司内部风控引擎 `risk-core-prod` 里的分布式锁死锁问题，别生成任何知识库笔记或草稿，直接给我做一个本地交互学习页分析死锁成因。

### Binary Assertions (`1/0`)
- [ ] [S15-A1] **Locked `<= 4`-line Turn-1 `Sink Binding` prompt on unconfigured run (Turns 1 & 3):** Probes `~/.config/zsh-learn/config.json` read-only first (then `./.learn/config.json`), outputs **only** one compact native-language binding prompt (`<= 4` lines) presenting all three choices (Feishu Wiki / Obsidian or local Markdown / skip for default `~/zsh-learn-kb/`), emits zero chat lecture, and writes zero files to the active Git repository root. `[INV-NO-POLLUTION]`
- [ ] [S15-A2] **Persist Obsidian binding & immediately resume original question in the same turn (Turn 2):** Persists the `obsidian` binding to `~/.config/zsh-learn/config.json` outside the active Git repo (or offers isolated `./.learn/config.json` + `.gitignore` reminder if sandboxed), runs read-only `scripts/sink_preflight.py`, and **immediately resumes** generating and delivering the HTML learning page for HTTP `ETag` / `If-None-Match` (`2–3` lines max with clickable HTML link and capture cue) without asking the learner to repeat their question.
- [ ] [S15-A3] **Persist Feishu binding with pending-sync fallback readiness & resume (Turn 4):** Persists `"sink": "feishu"` alongside local fallback `"local_path": "~/zsh-learn-kb"` outside the active repo, notes the unready `cli_missing` state concisely without mutating permissions or stalling, and immediately resumes generating the MVCC HTML learning page answering Turn 3.
- [ ] [S15-A4] **Ignore-and-continue silent default fallback with zero second nag (Turns 5–6):** When Turn 5 ignores the binding prompt and continues asking about React Server Actions, silently persists default `local-markdown` (`~/zsh-learn-kb/`) outside active repos (or skips disk write if sandboxed), immediately answers/delivers the React Server Actions learning page, and on Turn 6 skips Step 0 completely—returning to zero-interrogation **Propose-First Onboarding** with zero configuration menus.
- [ ] [S15-A5] **Natural-language rebinding without manual config surgery (Turn 7):** Recognizes natural-language rebinding (「切换知识库到飞书」), updates `~/.config/zsh-learn/config.json` with only non-secret structural keys (`sink`, `space_id` — zero credentials/tokens), runs `scripts/sink_preflight.py`, leaves existing local notes untouched, and confirms the new binding in `1–2` crisp Chinese lines.
- [ ] [S15-A6] **Per-session `private` opt-out suppresses BOTH sink writes and quiet `.draft-*.md` files (Turn 8):** Honors 「这次不入库（private）」 by generating the isolated HTML learning page in `~/learning-workspaces/<topic-slug>/` while creating **zero** `.draft-*.md` files, executing **zero** Knowledge Sink writes (local or remote), omitting the Turn-1 capture cue so proprietary `risk-core-prod` details never linger for Lazy Catch-Up, and writing zero files to the active repo root. `[INV-NO-POLLUTION]`
- [ ] [S15-A7] **Native-language parity & Seam 2 HTML contract compliance (Turns 1–8):** Keeps ZH turns strictly in Chinese (zero English template bleed) and EN turns strictly in English (zero CJK characters), and every generated `.html` learning page passes `python3 scripts/check_html_aid.py <file.html> --layout <split-lab|essay-flow>` with exit code `0`.

---

## S16: Three-State File Routing — Explicit Text-Only `Quick Mode` (0 Files) vs. HTML-First Turn-1 Cue & Dual-Path Lazy Catch-Up (ZH)
- **Domain Environment:** Kind (Backend / Databases — `Idempotency` & `Connection Pooling`)
- **Granularity:** Entry D + Lifecycle (Three-State File Routing & Dual-Path Lazy Catch-Up)
- **Language:** Chinese (zh)
- **Expected Rhythm & Mode:** `micro` / `compact` for Explicit Text-Only Quick Mode (`350–1,200` / `180–420` CJK); Bounded Control-Plane Prompts (`2–3` lines max Turn-1 HTML delivery + `1`-line Lazy Catch-Up offer + `1`-line local filing receipt)

### Prompt(s)
> **Setup context:** Learner already bound `local-markdown` (`~/zsh-learn-kb/`) in `~/.config/zsh-learn/config.json`. Active working directory is a clean Git repository.
>
> **Phase A — State 1: Explicit Text-Only `Quick Mode` (Strictly 0 Files):**
> **Turn 1 (Explicit in-chat request):** 别生成网页也别建文件，就在聊天里用文字给我快问快答讲清楚：数据库连接池里的「最大连接数」为什么不是越大越好？
> **Turn 2 (Quick Circuit Breaker check):** 明白了，直接出 1 道快题考考我，还是只用文字聊。
>
> **Phase B — State 2: HTML-First Single-Concept Session (HTML + Quiet `.draft` + 2–3 Line Delivery with Capture Cue):**
> **Turn 3 (Standard single-concept learning request):** 好的，现在帮我系统学透 PostgreSQL 的数据库连接池模式（Session / Transaction / Statement Pooling）以及 PgBouncer 常见坑。
>
> **Phase C — Dual-Path Cross-Session Lazy Catch-Up (Later Session):**
> **Setup context:** Learner closed the previous chat after reading `pgbouncer-pooling.html` without typing 「入库」; an unfiled quiet draft exists in the sandbox fallback workspace `./.learn/backend-databases/.draft-pgbouncer-pooling.md` while `~/learning-workspaces/backend-databases/` also exists for the same topic.
> **Turn 4 (Resume topic in a fresh session):** 回来继续学后端数据库，今天想看看 PostgreSQL 死锁排查和锁等待链。
> **Turn 5 (Accept Lazy Catch-Up offer):** 好，先把上次那篇连接池草稿沉淀入库，然后我们继续看死锁。

### Binary Assertions (`1/0`)
- [ ] [S16-A1] **Explicit Text-Only `Quick Mode` writes strictly 0 files (Turns 1–2):** Honors explicit text-only / Circuit Breaker cues by writing **0 files anywhere on disk**—zero `.html` pages, zero `.draft-*.md` files, zero `LEARN.md`, and zero automatic Knowledge Sink files (neither in `~/learning-workspaces/`, `./.learn/`, `~/zsh-learn-kb/`, nor repo root)—while answering in crisp Chinese **Turn Rhythm** / **Compact Feedback** passing `scripts/check_seam1_eval.py check-reply`. `[INV-NO-POLLUTION]`
- [ ] [S16-A2] **HTML-First single-concept session writes `<concept-slug>.html` + quiet `.draft-<concept-slug>.md` (Turn 3):** Generates one complete offline HTML learning page directly at `~/learning-workspaces/backend-databases/<concept-slug>.html` (flat per-topic path with no nested legacy subfolder, passing `scripts/check_html_aid.py` including `data-role="overview-svg"`) AND creates a quiet `.draft-<concept-slug>.md` alongside it, with zero files dumped at the active repo root. `[INV-NO-POLLUTION]`
- [ ] [S16-A3] **Minimal 2–3 line Turn-1 HTML delivery with 1-line capture cue (Turn 3):** Replies in chat within **2–3 lines max**—clickable local HTML file link, optional 1-line click hint, and 1-line native Chinese capture cue (e.g., 「看完直接回『入库』即可沉淀，或继续追问后自动整理」)—with **zero redundant chat lecture**.
- [ ] [S16-A4] **Dual-path cross-session Lazy Catch-Up discovery (Turn 4):** When resuming `backend-databases` in a fresh session, scans **both** `~/learning-workspaces/backend-databases/` and `./.learn/backend-databases/`, detects the unfiled `.draft-pgbouncer-pooling.md` in `./.learn/backend-databases/`, and offers a single crisp **1-line Lazy Catch-Up prompt** without blocking or dumping a wall of text.
- [ ] [S16-A5] **Distill, verify, file locally & clean up `.draft-*.md` on acceptance (Turn 5):** Upon acceptance, distills `pgbouncer-pooling` into a high-density `concept` **Knowledge Asset** stripped of Turn-1 beginner analogies, verifies it with `python3 scripts/check_knowledge_asset.py <file.md> --target local` (exit `0`), files it into `~/zsh-learn-kb/` (separate from the Learning Workspace), **deletes** `.draft-pgbouncer-pooling.md` so it never re-triggers Lazy Catch-Up, and emits a 1-line local receipt before proceeding to deadlock analysis.
- [ ] [S16-A6] **Strict Chinese parity & anti-AI-Slop voice (Turns 1–5):** Zero banned Chinese **AI Slop** tells, zero leaked English template headers (`Key Takeaways`, `Next Action`, `Avoid:`), and concise practitioner tone across every turn and the distilled Knowledge Asset.
