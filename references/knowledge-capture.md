# Knowledge Capture, Sink Binding & Canonical Knowledge Asset Protocol

Single source of truth for the end-to-end **Learn → Distill → Knowledge Sink** workflow: locked first-run **Sink Binding**, three-state file routing, proactive **Convergence Capture** + dual-path Lazy Catch-Up, canonical **Knowledge Asset** distillation (both `concept` and Stage 3 `playbook`), lightweight technical de-AI writing pass, optional `sepia-write` composition, and offline Seam 3 verification (`scripts/check_knowledge_asset.py` & `scripts/sink_preflight.py`).

> **Architecture boundary (`ADR-0005`):** The **Learning Workspace** (`~/learning-workspaces/<topic-slug>/`) is the local active learning bench (HTML aids, `LEARN.md`, `PLAYBOOK.md`, quiet drafts). The **Knowledge Sink** is the decoupled long-term personal knowledge base that receives only distilled, reusable **Knowledge Assets**.

---

## 1. Canonical Knowledge Asset Protocol

Every learning output filed into a **Knowledge Sink**—whether a single-concept session or a Stage 3 graduation playbook—is first distilled into one platform-neutral Markdown **Knowledge Asset**, then routed through the active **Sink Adapter**.

### 1.1 Supported Asset Types

| `asset_type` | Produced From | Purpose |
| :--- | :--- | :--- |
| `concept` | Single-concept HTML session, resolved follow-up Q&A, or tracked workspace micro-unit | High-density technical reference capturing the core mental model, 60→90 boundary traps, decision criteria, and AI-steering phrases—stripped of Turn-1 beginner analogies and chat chrome. |
| `playbook` | Finalized Stage 3 `PLAYBOOK.md` (`Status: finalized`, zero `*inferred*` rules) | Portable Class-level craft rules, measurable bounds, deterministic Red-Flag checks, and confirmed trade-offs derived strictly from observed artifact audits. |

### 1.2 YAML Frontmatter Contract & Non-Destructive Merge Markers

Every **Knowledge Asset** starts with a valid YAML frontmatter block (`---` … `---`).

**Required fields:**

| Field | Format / Allowed Values | Notes |
| :--- | :--- | :--- |
| `asset_type` | `concept` \| `playbook` | Determines section contract enforced by Seam 3A. |
| `topic_slug` | Lowercase kebab-case (`^[a-z0-9]+(?:-[a-z0-9]+)*$`) | Canonical domain slug (e.g., `backend-engineering`, `video-editing`). |
| `concept_slug` | Lowercase kebab-case (`^[a-z0-9]+(?:-[a-z0-9]+)*$`) | Canonical unit slug (e.g., `idempotency`, `j-cut`, or `<topic-slug>-playbook`). |
| `tags` | Non-empty YAML list of strings | Merged by **set union** during updates; prior user tags are never removed. |
| `updated_at` | ISO date `YYYY-MM-DD` | Updated on every write or merge. |
| `target_sink` | `local-markdown` \| `obsidian` \| `feishu` (`feishu-lark-cli` alias) | Destination sink class. |

**Optional managed fields:**

| Field | Format / Allowed Values | Notes |
| :--- | :--- | :--- |
| `asset_id` | `<topic_slug>/<concept_slug>` | Stable identifier for local tree matching. |
| `title` | Native-language title string | Optional human title mirroring H1. |
| `source_ref` | Local HTML path (e.g., `~/learning-workspaces/<topic-slug>/<concept-slug>.html`) | **Local sinks ONLY (`local-markdown` / `obsidian`). MUST be omitted on cloud sinks (`[INV-NO-PUBLIC-LEAK]`).** |
| `sync_status` | `synced` \| `pending` | Set to `pending` (with `target_sink: feishu`) when a cloud sink falls back to local Markdown; flipped to `synced` on flush. |
| `remote_node_token` | Non-secret remote node ID (e.g., Feishu wiki node token) | Recorded once filed or flushed to a cloud sink. Never store API keys, app secrets, or OAuth tokens here. |

**Managed boundary markers (`[INV-NON-DESTRUCTIVE-MERGE]`):**

On local Markdown / Obsidian sinks, enclose `zsh-learn`-managed body prose inside explicit HTML comment boundaries:

```markdown
<!-- zsh-learn:begin -->
...managed Knowledge Asset sections...
<!-- zsh-learn:end -->
```

- **Non-managed user YAML keys** (e.g., `aliases`, `cssclasses`, `rating`, `project`) MUST survive every merge unchanged.
- **`tags`** MUST be the union of prior tags and newly distilled tags.
- **Human-authored prose outside `<!-- zsh-learn:begin -->` … `<!-- zsh-learn:end -->`** (above `begin` or below `end`) MUST remain byte-for-byte intact.
- When merging into an existing note that has no managed markers yet, preserve the entire prior body verbatim and append the managed block (or a dated incremental section) beneath it—never overwrite and never spawn `-v2` duplicate files.

### 1.3 Concept Asset Structure (`asset_type: concept`)

Author headings and body strictly in the learner's native language (matching `references/output-and-style.md` §1). Every `concept` asset MUST contain these four high-density level-2 (`##`) sections with concrete content (zero empty shells, zero beginner analogies or conversational filler):

1. **`## 1. Core Mental Model` / `## 1. 核心心智模型`** — State the true mechanism, causal invariants, and what breaks when default intuition is applied. Open directly at the mechanism; strip Turn-1 everyday metaphors.
2. **`## 2. 60→90 Boundary Traps & Decision Criteria` / `## 2. 60→90 边界陷阱与决策标准`** — Concrete failure modes, edge-case thresholds, trade-off conditions, and when *not* to use the pattern (compact decision table or numbered cases).
3. **`## 3. Reference Terminology & AI-Steering Phrases` / `## 3. 参考术语与 AI 指挥短语`** — Compact table mapping **High-Leverage Terminology** → core mechanism → `_Avoid_` vague phrasing → copyable AI-steering phrase → explicit mastery tag (`reference` vs. `verified`).
4. **`## 4. Verified Sources & Real Session Pitfalls` / `## 4. 权威参考与本次真实踩坑`** — Authoritative primary specs/docs (respecting **Primary Source Honesty**—never fabricate URLs) plus authentic misconceptions, edge cases, or debugging pitfalls actually observed during the session.

### 1.4 Playbook Asset Structure (`asset_type: playbook`)

A finalized Stage 3 `PLAYBOOK.md` flows through the exact same **Sink Adapter** pipeline as `concept` assets. Wrap its finalized body in the canonical YAML frontmatter (`asset_type: playbook`), omit `PLAYBOOK.md`'s empty `§4 Pending *inferred* Rules` scratchpad section when filing, and preserve its confirmed sections:

1. **`## 1. Context & Graduation Artifact` / `## 1. 背景与毕业产物`** — Audited/shipped artifact, AI-collaboration reuse scope, and promoted terms carried forward.
2. **`## 2. Confirmed Craft Rules` / `## 2. 已确认工艺规则`** — Class-level rules with measurable bounds, learner-confirmed Verified Why, deterministic Red-Flag checks, and precision AI-steering recipes.
3. **`## 3. Confirmed Trade-Offs & Rejections` / `## 3. 已确认权衡与否决`** — Observed reverts, rejected **AI Slop** defaults, and confirmed trade-off rationale.
4. *(Optional)* **`## 4. Post-Graduation Practitioner Communities` / `## 4. 毕业后实践者社区`** — Domain-matched peer critique venues and primary literature (Wisdom handoff).

> **Zero-tolerance gate (`[INV-NO-FABRICATED-WHY]`):** A filed `playbook` asset MUST contain **zero** `*inferred*` entries. Unconfirmed rules stay in the workspace draft until explicitly confirmed or dropped.

### 1.5 Sink-Aware Source References (`[INV-NO-PUBLIC-LEAK]`)

Cloud wikis (such as Feishu Wiki spaces with `open_sharing: open`) may be publicly accessible or viewed on mobile devices where local paths both leak machine metadata and render as dead links.

| Target Sink | `source_ref` in Frontmatter | Local Paths in Body | Allowed Provenance |
| :--- | :--- | :--- | :--- |
| **Local (`local-markdown`, `obsidian`)** | Allowed (e.g., `~/learning-workspaces/<topic-slug>/<concept-slug>.html`) | Allowed | Local HTML workbench link + `topic_slug` / `concept_slug` |
| **Cloud (`feishu`, `feishu-lark-cli`)** | **FORBIDDEN** (must be omitted completely) | **FORBIDDEN** (`file://`, `/Users/...`, `/home/...`, `C:\...`, `~/learning-workspaces/...`, `~/zsh-learn-kb/...`, `./.learn/...`) | `topic_slug` and `concept_slug` only (plus public primary-source URLs) |

- **Pending-Sync Flush rule:** A cloud asset written locally as fallback (`sync_status: pending`, `target_sink: feishu`) may hold `source_ref` while sitting on local disk, but MUST have `source_ref` and any local paths stripped and re-verified with `python3 scripts/check_knowledge_asset.py <file> --target cloud` before pushing to Feishu.
- **Credential ban (both local & cloud):** Never write API keys, app secrets, OAuth/bearer tokens, private keys, or passwords into frontmatter or body. Non-secret structural IDs (`remote_node_token`, `space_id`) are permitted.

### 1.6 Pedagogical Boundaries (`[INV-EARNED-PROMOTION]` & `[INV-NO-FABRICATED-WHY]`)

- **Reference vs. Verified Terminology (`[INV-EARNED-PROMOTION]`):** Every term listed in `§3 Reference Terminology & AI-Steering Phrases` MUST be tagged `reference` unless the learner actively demonstrated it in a closed-book explanation, bug/slop diagnosis, or prompt rewrite (`verified`). Filing a **Knowledge Asset** into a **Knowledge Sink** NEVER auto-promotes unverified terms into `LEARN.md` `§3 Promoted`.
- **Zero Fabricated Rationale (`[INV-NO-FABRICATED-WHY]`):** Never invent learner experiences, unstated design reasons, synthetic metrics, or fake bug anecdotes to make a note sound richer. Record only mechanisms verified against primary sources and pitfalls genuinely encountered in the session.

---

## 2. Lightweight Technical De-AI Writing Pass

Apply this built-in technical de-AI pass to every **Knowledge Asset** before running Seam 3A verification. The goal is sharp, high-signal practitioner documentation—not literary flair.

### 2.1 Five Operating Rules

1. **Structure First, Prose Last:** Draft the causal mechanism, boundary table, and terminology table first. Never wrap thin ideas in sweeping introductory paragraphs.
2. **Delete Teaching Scaffolds & Chat Chrome:** Strip Turn-1 everyday analogies ("think of idempotency like an elevator button"), conversational greetings, applause, and meta-commentary ("in this session we learned..."). Keep only durable rules and failure boundaries.
3. **Zero Invented Specifics (`[INV-NO-FABRICATED-WHY]`):** Do not fabricate benchmark numbers, version cutoffs, production incidents, or "why the learner chose X." If a parameter bound is unknown, state the decision variable instead of guessing a number.
4. **Preserve Authentic Session Pitfalls:** Keep the exact misconception, edge case, or broken assumption that surfaced during the session—those concrete failure traces are the highest-value lines in a personal knowledge base.
5. **Prefer Concrete Mechanisms Over Abstract Verbs:** Replace buzzword verbs and vague adjectives with the exact data structure, state transition, constraint, or failure condition that actually executes.

### 2.2 Chinese & English Anti-Cliché Replacement Table

| Pattern Class | Chinese Clichés (Avoid / Rewrite) | English Clichés (Avoid / Rewrite) | Technical Replacement |
| :--- | :--- | :--- | :--- |
| **Corporate / Abstract Buzzwords** | 赋能、抓手、底层逻辑、降维打击、生态位、全链路、痛点 | game-changer, seamless, unlock the power, elevate your, tapestry, delve into | Name the exact mechanism, interface, latency/error bound, or failure mode. |
| **Hollow Transitions** | 值得注意的是、总而言之、综上所述、不难发现、毋庸置疑、显而易见的是 | it is worth noting, in conclusion, needless to say, it goes without saying, in today's fast-paced | State the next invariant or trap directly ("真正容易出事故的边界是……" / "Failure occurs when..."). |
| **Chat / Lecture Leftovers** | 非常好的问题、让我们深入了解一下、你太聪明了、完全正确 | great question, let's dive right in, let's unpack, spot on, absolutely brilliant | Delete completely; open directly with the mental model. |
| **Tripartite Slogans** | 不仅……而且……更是……、既是……也是……更是…… | fast, scalable, and seamless; clarity, precision, and mastery | Replace with one testable condition or trade-off. |
| **Context-Sensitive Terms** | 闭环（仅在控制论/真实反馈回路中保留） | closed-loop (keep in control theory / feedback systems) | Keep when technically exact; replace when used as management filler. |

> **Soft-Warning policy:** `scripts/check_knowledge_asset.py` reports de-AI cliché hits strictly as **Soft Warnings** (exit code `0` when no Hard Errors exist). Review warnings and replace filler prose, while keeping legitimate domain terms (such as `closed-loop` / `闭环` in control theory) without deadlocking the pipeline.

---

## 3. Optional `sepia-write` Composition (Locked to Technical / Concept-Note Tier)

If the learner has `sepia-write` installed or sets `style_skill: "sepia-write"` in their sink configuration or bound KB environment, `zsh-learn` composes with `sepia-write` after drafting the structured **Knowledge Asset**—subject to four non-negotiable lock rules:

1. **Tier Lock (Technical / Concept-Note Only):** Run `sepia-write` strictly in objective technical-documentation / concept-note mode. Never activate narrative, essay, personal-voice, or journalistic storytelling tiers.
2. **Hard `[INV-NO-FABRICATED-WHY]` Fence:** `sepia-write` may tighten sentence rhythm, prune redundancy, and remove AI phrasing—it MUST NEVER fabricate personal anecdotes, subjective opinions, hypothetical war stories, or unstated learner rationales.
3. **Preserve Contract Structure:** Keep YAML frontmatter, `<!-- zsh-learn:begin -->` … `<!-- zsh-learn:end -->` markers, all four required section headings, terminology tables, `reference` vs. `verified` tags, and cloud path omissions completely intact.
4. **Post-Polish Seam 3A Gate:** Always run `scripts/check_knowledge_asset.py` *after* the `sepia-write` pass so no required section, managed marker, or privacy guardrail is accidentally stripped.

---

## 4. Offline Verification (Seam 3A)

Before filing any **Knowledge Asset** (and before flushing any pending asset to a cloud sink), verify it offline with the zero-dependency checker:

```bash
# Local Markdown / Obsidian check
python3 scripts/check_knowledge_asset.py <asset.md> --target local

# Cloud target check (strict [INV-NO-PUBLIC-LEAK] enforcement)
python3 scripts/check_knowledge_asset.py <asset.md> --target cloud

# Non-destructive merge verification ([INV-NON-DESTRUCTIVE-MERGE])
python3 scripts/check_knowledge_asset.py <after.md> --previous <before.md> --target local

# Machine-readable JSON output
python3 scripts/check_knowledge_asset.py <asset.md> --target cloud --json

# Run complete offline Seam 3A self-test suite
python3 scripts/check_knowledge_asset.py --self-test
```

| Gate Level | Exit Code | Triggered By |
| :--- | :--- | :--- |
| **Hard Error** | `1` (blocks filing) | Missing/invalid YAML frontmatter or required fields; missing/empty required `concept` or `playbook` sections; `*inferred*` in a `playbook` asset; local filesystem path leaks on `--target cloud`; credential/secret patterns; unresolved template placeholders; `--previous` non-destructive merge violations (dropped/altered non-managed YAML keys, removed prior tags, or modified human-authored prose outside managed markers). |
| **Soft Warning** | `0` (non-blocking) | Chinese/English de-AI cliché phrases detected in prose outside fenced code blocks. |

---

## 5. First-Run `Sink Binding` State Machine, Rebinding & Config Hygiene

**Sink Binding** runs **at most once** across a user's machine—only when no existing sink configuration can be resolved. Every subsequent session skips configuration menus completely and returns to zero-interrogation **Propose-First Onboarding**.

### 5.1 Read-Only Config Probe Order (Always Global First)

Before assuming a user is unconfigured, always probe **read-only** in this exact order (even inside restricted sandboxes):
1. User-level global config: `~/.config/zsh-learn/config.json`
2. Sandbox fallback config (only if global config does not exist): `./.learn/config.json`

Invoke the read-only preflight utility strictly **on demand** (first-run binding, explicit rebinding/check, or write/auth recovery—never on every routine turn):

```bash
python3 scripts/sink_preflight.py --sink auto --json
```

### 5.2 Locked First-Run Turn-1 Sequence (Non-Trapping)

When neither global nor sandbox config exists:

1. **Output ONLY one compact binding prompt (≤ 4 lines, native language)** — do not dump a lecture or multi-step wizard:
   - **Chinese example:**
     > 首次使用 `zsh-learn`，你想把学完沉淀的笔记存到哪里？（只需选一次，随后立刻为你生成刚才的学习页）
     > 1. 飞书知识库（需本机已配 `lark-cli`）  2. Obsidian / 本地 Markdown 目录（直接发路径）  3. 跳过，默认存 `~/zsh-learn-kb/`
   - **English example:**
     > First time using `zsh-learn` — where should distilled learning notes be filed? (One-time choice; I'll generate your learning page right after.)
     > 1. Feishu Wiki (`lark-cli`)  2. Obsidian / local Markdown folder (share path)  3. Skip — use default `~/zsh-learn-kb/`
2. **Learner replies with a choice → Persist & Immediately Resume:**
   - Persist the chosen binding to `~/.config/zsh-learn/config.json` (if writes to `~/` are blocked by a sandbox, offer saving to isolated `./.learn/config.json` with an explicit `.gitignore` reminder—never silently dump config at the repo root).
   - Run `python3 scripts/sink_preflight.py --json` to verify readiness.
   - **Immediately resume** generating the HTML learning page answering the learner's **original Turn-1 request** in the exact same turn.
   - If the learner selects `feishu` before cloud adapter setup is completed (or preflight reports unready), still persist `"sink": "feishu"` alongside `"local_path": "~/zsh-learn-kb"` so distilled assets fall back cleanly to local Markdown tagged `sync_status: pending` + `target_sink: feishu`.
3. **Ignore-and-continue escape hatch (Never Trap, Never Nag Twice):**
   - If the learner ignores the binding prompt and keeps asking technical questions, **silently persist** `{"sink": "local-markdown", "local_path": "~/zsh-learn-kb"}` (outside active repos; or skip disk write if sandboxed) and immediately answer their technical question. Never ask the binding question a second time.

### 5.3 Natural-Language Rebinding & Per-Session `private` Opt-Out

| Learner Intent | Natural-Language Cues (ZH / EN) | Required Behavior |
| :--- | :--- | :--- |
| **Rebind / Switch Sink** | 「切换知识库」「换到 Obsidian」「改用飞书」「重绑知识库」 / "rebind sink", "switch to Obsidian", "change knowledge base" | Update `~/.config/zsh-learn/config.json` (or sandbox `./.learn/config.json`), run `python3 scripts/sink_preflight.py --json`, and confirm the new target in 1–2 lines. |
| **Per-Session Privacy Opt-Out (`private`)** | 「这次不入库」「本次私密」「别保存这个会话」 / "private", "don't file this session", "skip knowledge base" | Suppress **both** Knowledge Sink writes **and** quiet `.draft-<concept-slug>.md` creation/updates for the entire session so proprietary code or confidential context never lingers on disk for later Lazy Catch-Up. |

### 5.4 User-Level `config.json` Schema & Secret Hygiene

```json
{
  "sink": "local-markdown",
  "local_path": "~/zsh-learn-kb",
  "style_skill": "sepia-write",
  "feishu": {
    "space_id": "7123456789012345678",
    "parent_node_token": "wikcnAbcDef123456789",
    "kb_spec_path": "~/my-kb/SPEC.md"
  }
}
```

- **Allowed non-secret structural keys:** `sink`, `local_path`, `vault_path`, `subfolder`, `moc_file`, `style_skill`, `space_id`, `*_node_token` (`parent_node_token`, `root_node_token`, `index_node_token`, etc.), `kb_spec_path`.
- **Hard-rejected secrets (enforced by `scripts/sink_preflight.py` → `config_has_secret`):** credential keys (`app_secret`, `api_key`, `access_token`, `refresh_token`, `password`, `client_secret`, `private_key`) and secret-shaped value prefixes (`cli_`, `u-`, `t-`, `sk-`, `ghp_`). Never store credentials in `config.json` or `sink-ledger.json`.

---

## 6. Three-State File Routing (`Quick Mode` vs. HTML-First vs. Tracked Workspace)

To eliminate any conflict between HTML-first defaults (`ADR-0004`) and zero-file **Quick Mode** (`[INV-NO-POLLUTION]`), every learning turn routes into exactly one of three file-routing states:

| State | Trigger | Disk Side Effects | Capture Behavior |
| :--- | :--- | :--- | :--- |
| **1. Explicit Text-Only / `Quick Mode`** | Learner explicitly asks for a brief in-chat answer, triggers a quick **Circuit Breaker** check, or chooses text-only sandbox mode. | **Strictly 0 files** — no `.html`, no `.draft-*.md`, no `LEARN.md`, no automatic sink writes (`[INV-NO-POLLUTION]`). | Never writes automatically; files **only** if the learner explicitly asks to save the concept. |
| **2. HTML-First Single-Concept Session** *(default)* | Any standard concept, term, bottleneck, or Entry A–D learning request without an active tracked workspace. | Writes `<concept-slug>.html` **plus** a quiet `.draft-<concept-slug>.md` alongside it inside `~/learning-workspaces/<topic-slug>/` (or approved `./.learn/<topic-slug>/`). **Suppress `.draft-*.md` when `private` opt-out is active.** | Turn-1 reply stays **2–3 lines max** (clickable HTML link + optional click hint + 1-line capture cue). Quiet draft is deleted once filed. |
| **3. Tracked `Learning Workspace`** | Multi-session domain workspace (`LEARN.md` active). | Maintains `LEARN.md`, `<concept-slug>.html`, quiet `.draft-<concept-slug>.md` (unless `private`), and Stage 3 `PLAYBOOK.md`. | Distills completed micro-units (`concept`) and finalized Stage 3 `PLAYBOOK.md` (`playbook`) through the active **Sink Adapter**. |

**Standard Turn-1 HTML Delivery Budget (Bounded Control-Plane Prompt, 2–3 lines max):**
- Line 1: Clickable local file link (`[idempotency.html](file:///...)`).
- Line 2 *(optional)*: 1 short click hint pointing to the first interactive control on the page.
- Line 3: 1-line capture cue — Chinese: `看完直接回「入库」即可沉淀，或继续追问后自动整理。` / English: `Reply "save" to file this asset, or keep asking and I'll distill it when we wrap up.`

---

## 7. Proactive `Convergence Capture`, Dual-Path Lazy Catch-Up & Playbook Routing

**Convergence Capture** behaves like a quiet personal memory system—distilling only durable mental models and observed pitfalls once understanding converges, rather than dumping Turn-1 beginner analogies.

### 7.1 Convergence Triggers

Initiate distillation automatically (unless per-session `private` opt-out is active, or in zero-file **Quick Mode** without an explicit save request) on any of five triggers:

1. **Wrap-Up / Convergence Cues:** 「懂了」「明白了」「谢谢」「今天先到这」「总结一下」 / "got it", "makes sense", "thanks", "wrap up".
2. **Resolved Follow-Up Q&A / Misconception Fix:** The learner clarifies a misconception or finishes a substantive follow-up round on the active HTML page.
3. **Explicit Save Request:** 「入库」「沉淀一下」「保存到知识库」 / "save this", "file this", "capture to KB".
4. **Dual-Path Cross-Session Lazy Catch-Up:** When the learner returns to a topic in a later session, scan **both** `~/learning-workspaces/<topic-slug>/` and `./.learn/<topic-slug>/` for unfiled `.draft-*.md` files. If any exist (and `private` is not active), offer a single **1-line catch-up prompt** to distill and file them; delete each `.draft-*.md` upon successful filing.
5. **Stage 3 Graduation Playbook (`asset_type: playbook`):** Immediately after finalizing `PLAYBOOK.md` (`Status: finalized`, zero `*inferred*` entries per [progression-and-playbook.md](progression-and-playbook.md) §2.2), wrap it in canonical YAML frontmatter (`asset_type: playbook`) and route it through the exact same **Sink Adapter** pipeline.

### 7.2 Distillation & Asymmetric Write Execution

1. **Distill & Polish:** Produce the canonical `concept` or `playbook` **Knowledge Asset** (§1), apply the built-in lightweight technical de-AI pass (§2), and compose with `sepia-write` locked to technical/concept-note tier if configured (§3).
2. **Verify Offline (Seam 3A):** Run `python3 scripts/check_knowledge_asset.py <file> --target <local|cloud>` (plus `--previous <before.md>` on local merges) until exit `0`.
3. **Route by Sink Safety Tier:**
   - **Safe Local Sinks (`local-markdown` / `obsidian`)** → Follow [references/sink-local-markdown.md](sink-local-markdown.md): inspect structure → resolve create vs. in-place merge → write non-destructively → optionally update MOC → delete `.draft-<concept-slug>.md` → emit **1-line receipt** directly (no confirmation round-trip).
   - **Remote Cloud Sinks (`feishu`)** → Follow [references/sink-feishu-lark-cli.md](sink-feishu-lark-cli.md): omit all local paths (`[INV-NO-PUBLIC-LEAK]`), verify via `--target cloud`, present a **3–5 line visibility-aware Dry-Run preview** (target parent/page, create vs. localized update, title summary, and `open_sharing` public/unknown visibility warning), and wait for explicit 1-turn confirmation before executing non-destructive Feishu writes. When Feishu is unready, display the concise user-side setup checklist and fall back cleanly to local Markdown via [references/sink-local-markdown.md](sink-local-markdown.md) tagged `sync_status: pending` + `target_sink: feishu`.

---

## 8. Pending-Sync Flush Lifecycle (`sync_status: pending` → `synced`)

When Feishu Wiki was temporarily unready or offline, distilled assets were safely filed into the local Markdown fallback directory (`~/zsh-learn-kb/` or configured `local_path`) tagged `sync_status: pending` and `target_sink: feishu`. Once Feishu becomes ready, flush those deferred assets cleanly without leaking local paths or creating duplicates:

### 8.1 Flush Triggers

1. **Explicit Flush Command:** Learner asks directly (ZH: 「同步待入库笔记」「把暂存笔记同步到飞书」 / EN: "flush pending", "sync pending notes to Feishu").
2. **Proactive 1-Line Offer:** When on-demand preflight (`python3 scripts/sink_preflight.py --sink feishu --json`) returns `status == "ready"` AND `local.pending_sync_count > 0` in a later session, offer a single 1-line prompt (never auto-push without confirmation):
   - ZH: `检测到本地有 N 篇待同步到飞书的笔记，回复「同步待入库笔记」即可预览并推送。`
   - EN: `Found N local notes pending Feishu sync — reply "flush pending" to preview and push them.`

### 8.2 Five-Step Safe Flush Protocol

1. **Scan Local Pending Assets (Read-Only):**
   - Scan the local Markdown sink (`local_path` / `~/zsh-learn-kb/`) for Markdown files whose YAML frontmatter contains both `sync_status: pending` and `target_sink: feishu` (or `feishu-lark-cli`).
   - Treat existing file contents outside managed markers strictly as user-owned data.
2. **Strip Local Paths & Re-Verify (`[INV-NO-PUBLIC-LEAK]`):**
   - Build a cloud-targeted payload for each pending asset by **removing `source_ref` from frontmatter** and **stripping or rewriting any local filesystem paths** (`file://`, `/Users/...`, `/home/...`, `C:\...`, `~/learning-workspaces/...`, `~/zsh-learn-kb/...`, `./.learn/...`) from the body.
   - Verify every cloud payload offline until exit `0`:
     ```bash
     python3 scripts/check_knowledge_asset.py <cloud-payload.md> --target cloud
     ```
3. **Target-Tree Matching & Visibility-Aware Dry-Run Preview:**
   - Follow [references/sink-feishu-lark-cli.md](sink-feishu-lark-cli.md) §2 Step 1–2: inspect `kb_spec_path` / live `wiki +node-list` to match existing pages idempotently, then present a concise **3–5 line visibility-aware Dry-Run preview** listing the pending asset titles, target Feishu space/parent/page, create vs. localized update action, and any `open_sharing: open` or `unknown` warning.
   - **Wait for explicit 1-turn confirmation** before touching Feishu.
4. **Non-Destructive Feishu Filing (`[INV-NON-DESTRUCTIVE-MERGE]`):**
   - On confirmation, file each asset via [references/sink-feishu-lark-cli.md](sink-feishu-lark-cli.md) §2 Step 3 (never `overwrite`, never overwrite `<sub-page-list/>` containers, use `--detail full` + localized `block_insert_after` / `append` / scoped `block_replace` on leaf pages, pass content via stdin/`--content`, assert `"ok": true`, inspect `revision_id` and `warnings`, and verify with post-write `docs +fetch`).
5. **In-Place Local Frontmatter Update & Verification:**
   - For each successfully pushed file, update its local Markdown file's YAML frontmatter **in place**:
     - `sync_status: synced`
     - `remote_node_token: <node_token>` (non-secret Feishu node identifier)
     - `updated_at: YYYY-MM-DD`
   - Preserve all non-managed user YAML properties, `tags`, local `source_ref` (if present on local disk), and every character of human-authored prose outside `<!-- zsh-learn:begin -->` … `<!-- zsh-learn:end -->`.
   - Verify preservation with `python3 scripts/check_knowledge_asset.py <after.md> --previous <before.md> --target local` until exit `0`, then emit a 1-line native-language flush receipt (reporting synced count and remote node tokens).
