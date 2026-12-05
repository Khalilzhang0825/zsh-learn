# Knowledge Capture & Canonical Knowledge Asset Protocol

Single source of truth for distilling completed `zsh-learn` learning units and Stage 3 graduation playbooks into platform-neutral **Knowledge Assets**, applying the lightweight technical de-AI writing pass, and verifying output offline via Seam 3A (`scripts/check_knowledge_asset.py`).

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

A finalized Stage 3 `PLAYBOOK.md` flows through the exact same **Sink Adapter** pipeline as `concept` assets. Wrap its finalized body in the canonical YAML frontmatter (`asset_type: playbook`) and preserve its confirmed sections:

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
