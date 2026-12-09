# Knowledge Capture, Sink Binding & Canonical Knowledge Asset Protocol

Single source of truth for the end-to-end zero-workspace **Visual Thread → Distill → Knowledge Sink** workflow: non-trapping first-run **Sink Binding**, explicit sandbox fallbacks (`[INV-NO-POLLUTION]`), proactive **Convergence Capture**, canonical illustrated **Knowledge Asset** distillation (dual-track `concept` and on-demand `playbook`), lightweight technical de-AI writing pass, optional concept-tier `sepia-write` composition, Two-Phase Pending-Sync Flush, and offline Seam 2 verification (`scripts/check_knowledge_asset.py` & `scripts/sink_preflight.py`).

> **Zero-workspace boundary (`ADR-0006`):** Routine visual learning creates **zero** local workspace files, zero quiet draft files, and zero files inside active Git repositories. Generated **Visual Plates** stay in the host agent's native artifact/generated directory until curated into the learner's **Knowledge Sink** during **Convergence Capture**.

---

## 1. Canonical Illustrated Knowledge Asset Protocol

Every learning output filed into a **Knowledge Sink**—whether a dual-track `concept` note or an on-demand `playbook`—is distilled into one platform-neutral Markdown **Knowledge Asset** paired with **0–2 curated `Visual Plates`**, then routed through the active **Sink Adapter**.

### 1.1 Supported Asset Types

| `asset_type` | Produced From | Purpose |
| :--- | :--- | :--- |
| `concept` | Visual Thread (single plate or multi-turn progression) or explicitly saved **Quick Mode** reply | High-density durable reference capturing the core mental model (plus 1–2 curated **Visual Plates** when available), boundary traps and safety/decision criteria, track-matched action checklist (`track: general`) or **High-Leverage Terminology** (`track: professional`), and verified sources / real session pitfalls. |
| `playbook` | On-demand distillation of craft rules observed in the current **Visual Thread** (zero `*inferred*` entries after in-chat confirmation) | Reusable class-level craft rules, measurable bounds, deterministic Red-Flag checks, and confirmed trade-offs derived strictly from concrete examples, critiques, or rewrites observed during the session. |

### 1.2 YAML Frontmatter Contract & Non-Destructive Merge Markers

Every **Knowledge Asset** starts with a valid YAML frontmatter block (`---` … `---`).

**Required fields:**

| Field | Format / Allowed Values | Notes |
| :--- | :--- | :--- |
| `asset_type` | `concept` \| `playbook` | Determines the section contract enforced by Seam 2A. |
| `topic_slug` | Lowercase kebab-case (`^[a-z0-9]+(?:-[a-z0-9]+)*$`) | Canonical domain slug (e.g., `oral-health`, `backend-engineering`). |
| `concept_slug` | Lowercase kebab-case (`^[a-z0-9]+(?:-[a-z0-9]+)*$`) | Canonical unit slug (e.g., `wisdom-tooth-ice-pack`, `idempotency`, or `<topic-slug>-playbook`). |
| `tags` | Non-empty YAML list of strings | Merged by **set union** during updates; prior user tags are never removed. |
| `updated_at` | ISO date `YYYY-MM-DD` | Updated on every write or merge. |
| `target_sink` | `local-markdown` \| `obsidian` \| `feishu` (`feishu-lark-cli` alias) | Destination sink class. |

**Track & optional managed fields:**

| Field | Format / Allowed Values | Notes |
| :--- | :--- | :--- |
| `track` | `general` \| `professional` | **Always emit on newly authored v2 `concept` assets** so Seam 2A enforces the track-matched Section 3 strictly (omitted only on legacy pre-v2 assets or `playbook` assets). |
| `asset_id` | `<topic_slug>/<concept_slug>` | Stable identifier for local/Obsidian tree matching even if a note is moved or renamed. |
| `title` | Native-language title string | Optional human title mirroring H1. |
| `sync_status` | `synced` \| `pending` | Set to `pending` (with `target_sink: feishu`) when a cloud sink falls back to local Markdown; flipped to `synced` on flush. |
| `remote_node_token` | Non-secret remote node ID (e.g., Feishu wiki node token) | Recorded once filed or flushed to a cloud sink (`remote_node_id` alias also managed). Never store API keys, app secrets, or OAuth tokens here. |

> **Deprecated field:** Omit legacy `source_ref` on all newly authored v2 **Knowledge Assets**. Seam 2A `--target cloud` continues to hard-block `source_ref` for backward safety when flushing older local notes.

**Managed boundary markers (`[INV-NON-DESTRUCTIVE-MERGE]`):**

On local Markdown / Obsidian sinks, enclose `zsh-learn`-managed body prose (and curated local image embeds) inside explicit HTML comment boundaries:

```markdown
<!-- zsh-learn:begin -->
...managed Knowledge Asset sections...
<!-- zsh-learn:end -->
```

- **Non-managed user YAML keys** (e.g., `aliases`, `cssclasses`, `rating`, `project`) MUST survive every merge unchanged.
- **`tags`** MUST be the set union of prior tags and newly distilled tags.
- **Human-authored prose outside `<!-- zsh-learn:begin -->` … `<!-- zsh-learn:end -->`** (above `begin` or below `end`) MUST remain byte-for-byte intact.
- **User-referenced images outside managed markers** MUST never be overwritten or deleted (see [sink-local-markdown.md](sink-local-markdown.md) §2 Step 3).
- When merging into an existing note that has no managed markers yet, preserve the entire prior body verbatim and append the managed block beneath it—never overwrite and never spawn `-v2` duplicate files.

### 1.3 Dual-Track Concept Asset Structure (`asset_type: concept`)

Author all headings, prose, and image alt captions strictly in the learner's native language (matching [output-and-style.md](output-and-style.md) §1). Every `concept` asset MUST include `track: general` or `track: professional` in frontmatter and contain these four dense level-2 (`##`) sections with concrete content (zero empty shells, zero chat chrome):

1. **`## 1. Core Mental Model` / `## 1. 核心心智模型`** — State the true mechanism, causal invariants, and why default intuition fails. Embed **1–2 curated `Visual Plates`** directly here on local/Obsidian sinks using dynamically computed POSIX relative paths (`![<concise native caption>](<posix-relpath>)`)—or **0 images** for text-only **Quick Mode** notes and sandbox image-copy fallbacks. (On Feishu, cloud text payloads omit local image links and insert media natively via [sink-feishu-lark-cli.md](sink-feishu-lark-cli.md).)
2. **`## 2. Boundary Traps & Decision Criteria` (or `Boundary Traps & Safety Criteria`) / `## 2. 边界陷阱与决策标准` (or `边界陷阱与安全标准` / `60→90 边界陷阱与决策标准`)** — Concrete failure modes, timing/spatial thresholds, safety boundaries, and when *not* to apply the pattern.
3. **Track-Matched Section 3 (strictly enforced by Seam 2A via `track`):**
   - **When `track: general` — `## 3. Practical Action Checklist & Key Takeaways` / `## 3. 实操行动清单与关键要点`:** Concrete executable steps, timing/placement rules, and durable takeaways in plain native language. **Zero AI-prompting jargon or terminology tables.**
   - **When `track: professional` — `## 3. Reference Terminology & AI-Steering Phrases` / `## 3. 参考术语与 AI 指挥短语`:** Compact 4-column table mapping **Term / 术语** → **Core Mechanism / 核心机制** → **`_Avoid_` / 避开模糊词** → **AI-Steering Phrase / 可直接对 AI 说的指挥短语**. Omit any legacy mastery-status column.
4. **`## 4. Verified Sources & Real Session Pitfalls` / `## 4. 权威参考与本次真实踩坑`** — Authoritative primary specs, clinical guidelines, or official docs (respecting **Pre-Draw Primary Source Honesty**—never fabricate URLs) plus authentic misconceptions or pitfalls actually encountered during the session.

**Medical & Physical-Safety Non-Diagnostic Disclaimer Carry-Forward:**
Whenever a saved `concept` note covers medical, dental, clinical, or physical-safety care, carry forward the exact 1-line non-diagnostic safety disclaimer from [pedagogy-engine.md](pedagogy-engine.md) §3.2 inside the managed body (e.g., at the close of Section 2 or Section 4):
- **Chinese (`zh`):** `仅作科普原理参考，不构成医疗诊断；若出现剧烈疼痛、持续出血或发热等异常请及时就医。`
- **English (`en`):** `Educational overview only—not medical advice; seek prompt clinical care for severe pain, persistent bleeding, or fever.`

### 1.4 On-Demand Playbook Asset Structure (`asset_type: playbook`)

When the learner asks on demand to distill reusable craft rules or AI-steering rules from the current **Visual Thread** (e.g., 「整理成 playbook」「把这些工艺规则存成手册」 / "distill a playbook from this", "save these craft rules as a playbook"), route directly into the **Knowledge Sink** with zero local workspace files:

1. **Strict Session Evidence Basis:** Derive every rule, measurable bound, Red-Flag check, and rejected default strictly from concrete examples, visual contrasts, critiques, or prompt rewrites actually observed in the session. Never invent synthetic metrics or unstated rationales.
2. **Mandatory In-Chat Propose-Then-Stop Confirmation Gate (`[INV-NO-FABRICATED-WHY]`):**
   - If *any* rule's rationale ("why") was not explicitly stated by the learner during the session, mark it explicitly as `*inferred*` in an **in-chat draft preview** and **STOP**—asking the learner to confirm, edit, or drop each `*inferred*` rationale before writing any file.
   - Never write a finalized `playbook` asset while any `*inferred*` (or `待确认推断` / `未经确认`) entry remains. Seam 2A enforces this as a Hard Error (`fabricated_why`).
3. **Finalized Three-Section Schema (`asset_type: playbook`):**
   - **`## 1. Context & Reuse Scope` / `## 1. 背景与复用范围`** — Domain context, concrete session examples/artifacts, where these rules apply for future AI collaboration, and optionally **0–2 curated `Visual Plates`** (e.g., a `❌ vs ✅` craft-contrast plate).
   - **`## 2. Confirmed Craft Rules` / `## 2. 已确认工艺规则`** — Class-level rules with measurable bounds, learner-confirmed Verified Why, deterministic Red-Flag checks, and copyable precision AI-steering phrases.
   - **`## 3. Confirmed Trade-Offs & Rejections` / `## 3. 已确认权衡与否决`** — Observed rejected **AI Slop** defaults and learner-confirmed trade-off rationale.

### 1.5 Sink-Aware Path & Image Hygiene (`[INV-NO-PUBLIC-LEAK]`)

Cloud wikis (such as Feishu Wiki spaces with `open_sharing: open`) may be publicly accessible or viewed across devices where local paths leak machine metadata and render as dead links.

| Target Sink | Image Embeds Inside Managed Markers | Local Paths & Legacy `source_ref` | Allowed Provenance |
| :--- | :--- | :--- | :--- |
| **Local (`local-markdown`, `obsidian`)** | **0–2 curated images** copied into `<sink-root>/assets/<topic-slug>/` via dynamically computed **POSIX relative paths** (`/`). Hard Error on absolute paths, `file://`, `~/`, backslashes, transient host paths (`.gemini/`, `brain/<uuid>/`, `.codex/`, `tmp/`), sink-root escapes, or missing files on disk. `>2` images triggers a Soft Warning. | Omit deprecated `source_ref` on newly authored v2 assets. | `topic_slug` / `concept_slug` + portable relative asset links + public primary-source URLs. |
| **Cloud (`feishu`, `feishu-lark-cli`)** | **FORBIDDEN in Markdown text payload:** strip all relative Markdown images, Obsidian `![[...]]` embeds, and non-HTTPS HTML `<img>` tags before `--target cloud` verification. Attach curated plates exclusively via native Feishu media insertion ([sink-feishu-lark-cli.md](sink-feishu-lark-cli.md)). | **FORBIDDEN:** `source_ref` and any local filesystem path (`file://`, `/Users/...`, `/home/...`, `C:\...`, `~/...`, `./.learn/...`). | `topic_slug` and `concept_slug` only (plus public primary-source URLs). |

- **Credential ban (both local & cloud):** Never write API keys, app secrets, OAuth/bearer tokens, private keys, or passwords into frontmatter or body. Non-secret structural IDs (`remote_node_token`, `space_id`) are permitted.

### 1.6 Pedagogical Honesty Boundary (`[INV-NO-FABRICATED-WHY]`)

- **Zero Fabricated Rationale:** Never invent learner experiences, unstated design reasons, synthetic benchmark numbers, or fake incident stories to make a note sound richer. Record only mechanisms verified against primary sources and pitfalls genuinely encountered in the session.
- **Safety Disclaimer Integrity:** Never strip or soften the 1-line non-diagnostic medical/safety disclaimer during distillation or de-AI polishing.

---

## 2. Lightweight Technical De-AI Writing Pass

Apply this built-in technical de-AI pass to every **Knowledge Asset** before running Seam 2A verification. The goal is sharp, high-signal reference documentation—not literary flair.

### 2.1 Five Operating Rules

1. **Structure First, Prose Last:** Draft the causal mechanism, boundary/safety criteria, and action checklist or terminology table first. Never wrap thin ideas in sweeping introductory paragraphs.
2. **Delete Chat Chrome & Filler:** Strip conversational greetings, applause, curiosity-hook transitions, and meta-commentary ("in this conversation we learned..."). Keep durable mechanisms, visual captions, and failure boundaries.
3. **Zero Invented Specifics (`[INV-NO-FABRICATED-WHY]`):** Do not fabricate benchmark numbers, version cutoffs, clinical statistics, or "why the learner chose X." State the decision variable when a bound is unknown.
4. **Preserve Authentic Session Pitfalls:** Keep the exact misconception, edge case, or broken assumption that surfaced during the **Visual Thread**—those concrete failure traces carry the highest long-term recall value.
5. **Prefer Concrete Mechanisms Over Abstract Verbs:** Replace buzzword verbs and vague adjectives with the exact physical/biological mechanism, data structure, state transition, timing bound, or failure condition.

### 2.2 Chinese & English Anti-Cliché Replacement Table

| Pattern Class | Chinese Clichés (Avoid / Rewrite) | English Clichés (Avoid / Rewrite) | Technical Replacement |
| :--- | :--- | :--- | :--- |
| **Corporate / Abstract Buzzwords** | 赋能、抓手、底层逻辑、降维打击、生态位、全链路、痛点 | game-changer, seamless, unlock the power, elevate your, tapestry, delve into | Name the exact mechanism, interface, timing/error bound, or failure mode. |
| **Hollow Transitions** | 值得注意的是、总而言之、综上所述、不难发现、毋庸置疑、显而易见的是 | it is worth noting, in conclusion, needless to say, it goes without saying, in today's fast-paced | State the next invariant or trap directly ("真正容易出问题的边界是……" / "Failure occurs when..."). |
| **Chat / Lecture Leftovers** | 非常好的问题、让我们深入了解一下、你太聪明了、完全正确 | great question, let's dive right in, let's unpack, spot on, absolutely brilliant | Delete completely; open directly with the mental model. |
| **Tripartite Slogans** | 不仅……而且……更是……、既是……也是……更是…… | fast, scalable, and seamless; clarity, precision, and mastery | Replace with one testable condition or trade-off. |
| **Context-Sensitive Terms** | 闭环（仅在控制论/真实反馈回路中保留） | closed-loop (keep in control theory / feedback systems) | Keep when technically exact; replace when used as management filler. |

> **Soft-Warning policy:** `scripts/check_knowledge_asset.py` reports de-AI cliché hits strictly as **Soft Warnings** (exit code `0` when Hard Errors == `0`). Review warnings and replace filler prose while keeping technically exact domain terms without deadlocking the pipeline.

---

## 3. Optional `sepia-write` Composition (Locked to Technical / Concept-Note Tier)

If the learner has `sepia-write` installed or sets `style_skill: "sepia-write"` in their sink configuration or bound KB environment, `zsh-learn` composes with `sepia-write` after drafting the structured **Knowledge Asset**—subject to four non-negotiable lock rules:

1. **Tier Lock (Technical / Concept-Note Only):** Run `sepia-write` strictly in objective technical-documentation / concept-note mode. Never activate narrative, essay, personal-voice, or journalistic storytelling tiers.
2. **Hard `[INV-NO-FABRICATED-WHY]` Fence:** `sepia-write` may tighten sentence rhythm, prune redundancy, and remove AI phrasing—it MUST NEVER fabricate personal anecdotes, subjective opinions, hypothetical war stories, or unstated learner rationales.
3. **Preserve Dual-Track & Illustrated Contract Structure:** Keep YAML frontmatter (including `track: general | professional`), `<!-- zsh-learn:begin -->` … `<!-- zsh-learn:end -->` markers, all required dual-track `concept` (4 sections) or `playbook` (3 sections) headings, curated image embeds and alt captions, the 1-line medical/safety disclaimer (when present), and cloud path/image omissions completely intact.
4. **Post-Polish Seam 2A Gate:** Always run `scripts/check_knowledge_asset.py` *after* the `sepia-write` pass so no required section, managed marker, image embed, or privacy guardrail is accidentally stripped.

---

## 4. Offline Verification (Seam 2A)

Before filing any **Knowledge Asset** (and before flushing any pending asset to a cloud sink), verify it offline with the zero-dependency checker:

```bash
# Local Markdown / Obsidian check (verifies dual-track sections + relative image hygiene & disk existence)
python3 scripts/check_knowledge_asset.py <asset.md> --target local

# Cloud target check (strict [INV-NO-PUBLIC-LEAK] path + relative/Obsidian/non-HTTPS image blocking)
python3 scripts/check_knowledge_asset.py <asset.md> --target cloud

# Non-destructive merge verification ([INV-NON-DESTRUCTIVE-MERGE])
python3 scripts/check_knowledge_asset.py <after.md> --previous <before.md> --target local

# Machine-readable JSON output
python3 scripts/check_knowledge_asset.py <asset.md> --target local --json

# Run complete offline Seam 2A self-test suite
python3 scripts/check_knowledge_asset.py --self-test
```

| Gate Level | Exit Code | Triggered By |
| :--- | :--- | :--- |
| **Hard Error** | `1` (blocks filing) | Missing/invalid YAML frontmatter or `track` value; missing/empty required dual-track `concept` or 3-section `playbook` sections; `*inferred*` in a finalized `playbook` (`fabricated_why`); invalid local image embeds (`local_image`: absolute/URI/backslash/transient host paths, sink-root escape, or missing file on disk); cloud path leaks (`cloud_path_leak`: legacy `source_ref` or local paths) or cloud image leaks (`cloud_image_leak`: relative Markdown, Obsidian `![[...]]`, or non-HTTPS `<img>` embeds) on `--target cloud`; credential/secret patterns (`secret_leak`); unresolved template placeholders (`placeholder`); `--previous` non-destructive merge violations (`merge_preservation`: dropped/altered non-managed YAML keys, removed prior tags, or altered human prose outside managed markers). |
| **Soft Warning** | `0` (non-blocking) | `>2` embedded images inside managed local boundaries (`image_warning`); Chinese/English de-AI cliché phrases outside fenced code blocks (`style_warning`). |

---

## 5. First-Run `Sink Binding`, Rebinding, `private` Opt-Out & Config Hygiene

**Sink Binding** runs **at most once** across a user's machine—only when no existing sink configuration can be resolved. Every subsequent session skips configuration menus completely and jumps directly into answering the learner's question (Step 1–3 of `SKILL.md`).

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

1. **Output ONLY one compact binding prompt (≤ 4 lines, native language)** — never dump a lecture or multi-step wizard:
   - **Chinese example:**
     > 首次使用 `zsh-learn`，你想把学完沉淀的图文笔记存到哪里？（只需选一次，选完立刻为你画图解答刚才的问题）
     > 1. 飞书知识库（需本机已配 `lark-cli`）  2. Obsidian / 本地 Markdown 目录（直接发路径）  3. 跳过，默认存 `~/zsh-learn-kb/`
   - **English example:**
     > First time using `zsh-learn` — where should distilled visual notes be filed? (One-time choice; I'll answer your question right after.)
     > 1. Feishu Wiki (`lark-cli`)  2. Obsidian / local Markdown folder (share path)  3. Skip — use default `~/zsh-learn-kb/`
2. **Learner replies with a choice → Persist Outside Repos & Immediately Resume:**
   - Persist the chosen binding to `~/.config/zsh-learn/config.json`. If writes to `~/` are blocked by a host sandbox, apply the explicit 1-line binary sandbox fallback in §6.2 (isolated `./.learn/config.json` + `./.learn/kb/` with `.gitignore` reminder vs. in-chat text-only summary)—never silently dump config at the repository root.
   - Run `python3 scripts/sink_preflight.py --json` to verify readiness.
   - **Immediately resume** answering the learner's **original Turn-1 question** (rendering their **Visual Plate** + explanation or **Quick Mode** reply) in the exact same turn.
   - If the learner selects `feishu` while cloud preflight reports unready, still persist `"sink": "feishu"` alongside `"local_path": "~/zsh-learn-kb"` so distilled assets fall back cleanly to local Markdown tagged `sync_status: pending` + `target_sink: feishu`.
3. **Ignore-and-continue escape hatch (Never Trap, Never Nag Twice):**
   - If the learner ignores the binding prompt and continues asking their question, **silently default** to `{"sink": "local-markdown", "local_path": "~/zsh-learn-kb"}` (persisting to `~/.config/zsh-learn/config.json` if writable; if sandboxed, keep the default in session without polluting the repo) and immediately answer their question. Never ask the binding question a second time.

### 5.3 Natural-Language Rebinding & Per-Session `private` Opt-Out

| Learner Intent | Natural-Language Cues (ZH / EN) | Required Behavior |
| :--- | :--- | :--- |
| **Rebind / Switch Sink** | 「切换知识库」「换到 Obsidian」「改用飞书」「重绑知识库」 / "rebind sink", "switch to Obsidian", "change knowledge base" | Update `~/.config/zsh-learn/config.json` (or approved sandbox `./.learn/config.json`), run `python3 scripts/sink_preflight.py --json`, and confirm the new target in 1–2 lines. |
| **Per-Session Privacy Opt-Out (`private`)** | 「这次不入库」「本次私密」「别保存这个会话」 / "private", "don't file this session", "skip knowledge base" | Suppress **both** all **Knowledge Sink** filing **and** the unobtrusive 1-line capture cue beneath visual replies for the entire session. (**Pre-Draw Brief Sanitization** in [visual-renderer.md](visual-renderer.md) §4 still strips credentials, tokens, and PII even when `private` is active.) |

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
- **Hard-rejected secrets (enforced by `scripts/sink_preflight.py` → `config_has_secret`):** credential keys (`app_secret`, `api_key`, `access_token`, `refresh_token`, `password`, `client_secret`, `private_key`) and secret-shaped value prefixes (`cli_`, `u-`, `t-`, `sk-`, `ghp_`, `gho_`, `github_pat_`, `AKIA`). Never store credentials in `config.json` or `sink-ledger.json`.

---

## 6. Zero-Workspace Storage & Explicit Sandbox Fallback Contracts (`[INV-NO-POLLUTION]`)

### 6.1 Routine Learning Writes Zero Files

- Routine **Visual Thread** turns, **Quick Mode** replies, and **Circuit Breakers** write **strictly zero files** inside active Git repositories and zero persistent local workspace or draft files.
- Generated **Visual Plates** stay strictly in the host's native artifact/generated directory until explicitly curated into the **Knowledge Sink** during **Convergence Capture**.

### 6.2 Sandbox Fallback Contract A — User-Home Config or Local Sink Writes Blocked

Always probe `~/.config/zsh-learn/config.json` read-only first. If host sandbox restrictions block writing sink configuration (`~/.config/zsh-learn/config.json`) or local **Knowledge Assets** (`~/zsh-learn-kb/` or bound vault outside the workspace):

- **NEVER** fail silently and **NEVER** write files into the active repository root.
- Present **one single-line binary choice** in the learner's native language:
  - **Option 1:** Isolated local fallback folder (`./.learn/config.json` and `./.learn/kb/`) **with an explicit `.gitignore` reminder**.
  - **Option 2:** In-chat distilled text-only summary (**strictly 0 files written**).
- **Chinese example:** `当前沙盒限制写入主目录，选 1 存入隔离目录 ./.learn/kb/（建议将 .learn/ 加入 .gitignore），或选 2 直接在对话内输出文字总结（0 落盘）？`
- **English example:** `Sandbox blocks home-directory writes — choose (1) isolated ./.learn/kb/ (add .learn/ to .gitignore) or (2) in-chat text-only summary (zero files written)?`

### 6.3 Sandbox Fallback Contract B — Cross-Directory Image Copy Blocked

If the local **Knowledge Sink** itself is writable, but sandbox isolation blocks copying generated **Visual Plates** from the host agent's native artifact/generated directory into `<sink-root>/assets/<topic-slug>/`:

- **NEVER** embed the absolute/transient host path and **NEVER** write a broken relative link pointing to a non-existent file.
- File the distilled Markdown **Knowledge Asset** cleanly with **0 embedded images** (valid under Seam 2A `--target local`, zero broken links).
- Report the exact source image path(s) in the filing receipt so the learner can copy them manually into `<sink-root>/assets/<topic-slug>/` if desired.

---

## 7. Proactive `Convergence Capture` & On-Demand Playbook Extraction

**Convergence Capture** distills lasting mental models, observed pitfalls, and **1–2 curated `Visual Plates`** only when a **Visual Thread** converges—preventing noisy raw chat dumps while preserving visual recall.

### 7.1 Capture Triggers

Initiate capture automatically (skipped when `private` opt-out is active, or in zero-image **Quick Mode** without an explicit save request) on any of four triggers:

1. **Wrap-Up / Convergence Cues:** 「懂了」「明白了」「谢谢」「今天先到这」「总结一下」 / "got it", "makes sense", "thanks", "wrap up".
2. **Resolved Follow-Up Q&A / Misconception Fix:** The learner resolves a misconception or finishes a substantive follow-up round in the **Visual Thread**.
3. **Explicit Save Request:** 「入库」「沉淀一下」「保存到知识库」 / "save this", "file this", "capture to KB" (supported directly from the unobtrusive 1-line capture cue beneath visual replies, preventing single-turn drop-off without maintaining local draft files).
4. **On-Demand Playbook Extraction (`asset_type: playbook`):** Learner explicitly asks to distill observed craft rules or AI-steering patterns from the thread into a reusable playbook.

### 7.2 Distillation, Playbook Confirmation & Asymmetric Sink Routing

1. **Curate Visuals & Distill:** Select **1–2** highest-signal **Visual Plates** from the thread (or 0 for text-only/Quick Mode), draft the canonical dual-track `concept` or 3-section `playbook` **Knowledge Asset** (§1), apply the lightweight technical de-AI pass (§2), and compose with concept-tier `sepia-write` if configured (§3).
2. **Enforce Playbook Confirmation Gate (`[INV-NO-FABRICATED-WHY]`):** For `asset_type: playbook`, if *any* rationale is unstated, show the in-chat preview marking it `*inferred*` and **STOP** until the learner confirms, edits, or drops every `*inferred*` rationale.
3. **Verify Offline (Seam 2A):** Run `python3 scripts/check_knowledge_asset.py <file> [--previous <before.md>] --target <local|cloud>` until exit `0`.
4. **Route by Sink Safety Tier:**
   - **Safe Local Sinks (`local-markdown` / `obsidian`)** → Follow [references/sink-local-markdown.md](sink-local-markdown.md): inspect structure → resolve create vs. in-place merge → copy 1–2 curated plates into `assets/<topic-slug>/` (preserving real extensions, protecting outside-marker image references, computing dynamic POSIX relative paths, or applying Sandbox Fallback B if blocked) → write non-destructively → verify via Seam 2A → emit **1-line receipt** directly (no confirmation round-trip).
   - **Remote Cloud Sinks (`feishu`)** → Follow [references/sink-feishu-lark-cli.md](sink-feishu-lark-cli.md): strip all local paths and local/relative image embeds from the cloud text payload (`[INV-NO-PUBLIC-LEAK]`), verify via `--target cloud`, present the **3–5 line visibility-aware 3-choice Dry-Run preview** (auditing pixel-baked labels, stating `open_sharing` visibility, listing exact image actions/captions, offering confirm text + images / confirm text-only / cancel to local), and wait for explicit confirmation before writing. When Feishu is unready, display the concise user-side setup checklist and fall back cleanly to local Markdown via [references/sink-local-markdown.md](sink-local-markdown.md) tagged `sync_status: pending` + `target_sink: feishu` (with portable local image embeds intact).

---

## 8. Pending-Sync Flush Lifecycle (`sync_status: pending` → `synced`)

When Feishu Wiki was temporarily unready or offline, distilled illustrated assets were filed locally into the local Markdown fallback directory (`~/zsh-learn-kb/` or configured `local_path`) tagged `sync_status: pending` and `target_sink: feishu` with portable relative image embeds. Once Feishu becomes ready, flush deferred assets via this **Two-Phase Pending-Sync Flush** without leaking local paths or losing curated images:

### 8.1 Flush Triggers

1. **Explicit Flush Command:** Learner asks directly (ZH: 「同步待入库笔记」「把暂存笔记同步到飞书」 / EN: "flush pending", "sync pending notes to Feishu").
2. **Proactive 1-Line Offer:** When on-demand preflight (`python3 scripts/sink_preflight.py --sink feishu --json`) returns `status == "ready"` AND `local.pending_sync_count > 0` in a later session, offer a single 1-line prompt (never auto-push without confirmation):
   - ZH: `检测到本地有 N 篇待同步到飞书的笔记，回复「同步待入库笔记」即可预览并推送。`
   - EN: `Found N local notes pending Feishu sync — reply "flush pending" to preview and push them.`

### 8.2 Two-Phase Safe Flush Protocol

1. **Scan Local Pending Assets (Read-Only):**
   - Scan the local Markdown sink (`local_path` / `~/zsh-learn-kb/`) for Markdown files whose YAML frontmatter contains both `sync_status: pending` and `target_sink: feishu` (or `feishu-lark-cli`).
   - Treat existing file contents outside managed markers strictly as user-owned data.
2. **Phase 1 — Resolve Local Images & Sanitize Cloud Text Payload (`[INV-NO-PUBLIC-LEAK]`):**
   - Parse curated relative image embeds and alt captions inside each pending note's managed markers, resolve each path relative to the note's parent directory, and verify every referenced image file still exists on disk (flagging any missing image upfront before Dry-Run).
   - Build a cloud text payload by **stripping all relative Markdown, Obsidian `![[...]]`, and non-HTTPS HTML `<img>` embeds** plus stripping any legacy `source_ref` and local filesystem paths (`file://`, `/Users/...`, `/home/...`, `C:\...`, `~/...`, `./.learn/...`).
   - Verify every cloud text payload offline until exit `0`:
     ```bash
     python3 scripts/check_knowledge_asset.py <cloud-payload.md> --target cloud
     ```
3. **Target-Tree Matching & Visibility-Aware 3-Choice Dry-Run Preview:**
   - Follow [references/sink-feishu-lark-cli.md](sink-feishu-lark-cli.md) to match existing Feishu pages idempotently, audit curated image labels for pixel-baked proprietary identifiers, state space visibility (`open_sharing`), list exact image actions and captions, and **wait for explicit 1-turn confirmation** (`confirm text + images` / `confirm text-only` / `cancel`).
4. **Phase 2 — Non-Destructive Cloud Write & Native Media Upload (`[INV-NON-DESTRUCTIVE-MERGE]`):**
   - Execute the non-destructive Feishu text write first and capture `remote_node_token` / `obj_token` immediately.
   - Unless the learner confirmed text-only, upload each resolved local image via Feishu's native media insertion command (`+media-insert`, following [references/sink-feishu-lark-cli.md](sink-feishu-lark-cli.md) placement and format rules).
5. **In-Place Local Frontmatter Update, Verification & Partial-Failure Recovery:**
   - For each note whose text write succeeded, update **only** its local YAML frontmatter **in place**:
     - `sync_status: synced`
     - `remote_node_token: <node_token>`
     - `updated_at: YYYY-MM-DD`
   - Preserve all non-managed user YAML keys, `tags`, every character of human-authored prose outside managed markers, **and keep the local portable relative image embeds intact** on disk.
   - Verify preservation with `python3 scripts/check_knowledge_asset.py <after.md> --previous <before.md> --target local` until exit `0`.
   - **Partial image-upload failure recovery:** If the text write succeeded but one or more image uploads failed, keep the written cloud text and local `sync_status: synced` + `remote_node_token` intact (so later flushes never duplicate text or already-uploaded images), report the partial failure clearly, and output the exact single-line manual media-insertion retry instruction for each failed image.
