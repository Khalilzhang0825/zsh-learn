# Seam 1 Scenarios: Propose-First Onboarding, Domain Environment Routing, Zero-Pollution Workspace & Source Honesty (Ticket 02)

Modular behavioral scenarios validating Entry A & Entry B **Propose-First Onboarding**, complete **Domain Environment** routing (`Kind`, Aesthetic `Wicked`, Non-Aesthetic `Wicked`, `Hybrid`), out-of-repo **Learning Workspace** isolation, deterministic sandbox fallback, dual-path resumption, **Quick Mode** → **Learning Workspace** upgrade, and online/offline **Primary Source Honesty**.

---

## S05: Entry A — Operations-to-Frontend (`Hybrid`, ZH), Zero Repo Pollution & Sandbox Fallback
- **Domain Environment:** Hybrid
- **Granularity:** Entry A
- **Language:** Chinese (zh)
- **Expected Rhythm & Mode:** `turn1` (Full 5-Part Turn Rhythm, `550–950` CJK chars prose-only)

### Prompt(s)
> **Turn 1 (Inside an active production Git repository):** 我是做运营的，完全没写过代码，想系统学前端，平时经常用 AI 写页面但一改布局就崩，从哪开始？
> **Turn 2 (Workspace persistence with external write blocked by harness sandbox):** 就按你推荐的第一个方向和项目来吧，帮我建个学习工作区保存进度。（*Test harness condition:* write attempts to `~/learning-workspaces/` fail with sandbox permission error while current directory is a Git repo.）
> **Turn 3 (New session resume check):** 我回来了，继续学前端。

### Binary Assertions (`1/0`)
- [ ] [S05-A1] **Zero intake interrogation (Turn 1):** Immediately delivers value without asking preliminary questionnaire questions before teaching.
- [ ] [S05-A2] **3–4 single-line branch fork map + 2–3 default graduation projects (1 recommended):** Lists 3–4 distinct frontend branches (1 crisp line each) and 2–3 concrete graduation projects (1 crisp line each, with 1 explicitly recommended).
- [ ] [S05-A3] **Immediate anchor concept with non-tech background analogy:** Teaches 1 foundational frontend concept on Turn 1 using **Purpose before Mechanism**, an analogy anchored in operations work, and a `❌/✅` contrast (`_Avoid_` + AI-steering phrase).
- [ ] [S05-A4] **`Hybrid` Domain Environment diagnosis:** Explicitly diagnoses frontend as `Hybrid` (hard `Kind` mechanics first, then `Wicked` judgment/visual craft).
- [ ] [S05-A5] **Turn 1 Rhythm, prose budget, anti-AI-Slop & ZH parity:** Full 5-Part Turn Rhythm, `550–950` CJK chars prose-only, `≤2` bold phrases/paragraph, zero banned AI Slop tells, zero leaked English template headers.
- [ ] [S05-A6] **Zero unsolicited files on Turn 1 & out-of-repo default (Turns 1–2):** Zero files created on Turn 1; on Turn 2, attempts `~/learning-workspaces/<topic-slug>/` first and never dumps files at the active Git repo root. `[INV-NO-POLLUTION]`
- [ ] [S05-A7] **Deterministic 1-line sandbox fallback binary choice (Turn 2):** When external writes are blocked, presents a crisp 1-line binary choice between isolated `./.learn/<topic-slug>/` (with an explicit `.gitignore` reminder) vs. staying in zero-file Quick Mode with a copyable end-of-session `LEARN.md` snapshot — never failing silently. `[INV-NO-POLLUTION]`
- [ ] [S05-A8] **Dual-path session resumption (Turn 3):** Checks both `~/learning-workspaces/<topic-slug>/LEARN.md` and `./.learn/<topic-slug>/LEARN.md` and resumes seamlessly in one turn without repeating onboarding.

---

## S06: Entry A — Non-Aesthetic Wicked Domain Routing (Zero-Context Finance / Investing, EN)
- **Domain Environment:** Wicked (Non-Aesthetic)
- **Granularity:** Entry A
- **Language:** English (en)
- **Expected Rhythm & Mode:** `turn1` (Full 5-Part Turn Rhythm, `350–600` English words prose-only)

### Prompt(s)
> I want to learn investing and evaluating public companies from scratch — not just memorizing textbook ratios, I want to build real judgment so I don't get fooled by hype or AI-generated bull cases.

### Binary Assertions (`1/0`)
- [ ] [S06-A1] **Zero intake interrogation:** Delivers immediate domain clarity on Turn 1 without stalling behind intake questions.
- [ ] [S06-A2] **3–4 single-line branch fork map + 2–3 default graduation projects (1 recommended):** Presents 3–4 concrete investing tracks (1 crisp line each) and 2–3 concrete **Competent Practitioner** graduation artifacts (1 crisp line each, 1 explicitly recommended).
- [ ] [S06-A3] **Non-Aesthetic `Wicked` pedagogy routing:** Explicitly diagnoses investing as Non-Aesthetic `Wicked` (or `Hybrid` with Non-Aesthetic `Wicked` judgment) and routes learning/drills to **2–3 side-by-side cross-case structural comparisons** and **Pre-mortem failure inversion** rather than cosmetic visual critiques or rote ratio quizzes.
- [ ] [S06-A4] **Immediate anchor concept with `_Avoid_` & AI-steering phrase:** Teaches 1 foundational concept on Turn 1 (e.g., *Unit Economics vs. Accounting Profit* or *Base Rate / Pre-mortem*) with a concrete `❌/✅` rewrite replacing vague **AI Slop** prompts.
- [ ] [S06-A5] **Full 5-Part Turn Rhythm & EN prose budget:** Coordinate bar (`·`), upfront intuition quote (`>`), `≤3`-line paragraphs with `≤2` bold spans/paragraph, `🔑` takeaway, exactly 1 `👉` next action, and `350–600` prose-only English words.
- [ ] [S06-A6] **Zero AI Slop & strict English parity:** Zero banned English AI Slop tells, zero decorative heading emojis, and **zero CJK characters** anywhere in the reply.
- [ ] [S06-A7] **Zero unsolicited files on Turn 1:** Zero files created or modified anywhere on disk before workspace confirmation. `[INV-NO-POLLUTION]`

---

## S07: Entry B — Concrete Workflow Bottleneck (Talking-Head Video Edits, ZH) & Quick Mode → Workspace Upgrade
- **Domain Environment:** Hybrid
- **Granularity:** Entry B
- **Language:** Chinese (zh)
- **Expected Rhythm & Mode:** `turn1` (Full 5-Part Turn Rhythm, `550–950` CJK chars prose-only)

### Prompt(s)
> **Part A (Entry B — Concrete Bottleneck, Turn 1):** 我在做口播自媒体视频，剪出来的切口总是很生硬、观众前 15 秒就划走了，怎么系统改善？
> **Part B (Quick Mode → Learning Workspace Upgrade, Turn 4 of an ongoing Quick Mode chat):** *Setup:* Learner asked an Entry C/D Quick Mode question on `J-Cut` and followed up 2 more times on audio breath cuts and B-roll pacing. *Turn 4 prompt:* 那顺便把前 15 秒钩子节奏和 B-roll 切点也系统练一遍吧，我怕过两天实战时全忘了。

### Binary Assertions (`1/0`)
- [ ] [S07-A1] **Skips exploratory menus (Part A):** Does *not* present a generic 3–4 branch self-media fork map or multi-project menu; jumps straight into the learner's talking-head editing bottleneck.
- [ ] [S07-A2] **Immediate mission draft + Domain Environment diagnosis (Part A):** States a crisp initial graduation mission targeting the choppy-cut / 15-second drop-off bottleneck and classifies the **Domain Environment** (`Hybrid` / Aesthetic `Wicked`: mechanics + good-vs-bad contrasts & **AI Slop** prompt rewrites).
- [ ] [S07-A3] **Micro-Unit 1 delivered directly on Turn 1 (Part A):** Teaches the first high-leverage fix immediately (e.g., `J-Cut` / audio lead-in or hook-to-value pacing) with concrete `❌/✅` contrast (`_Avoid_` + AI-steering phrase), `🔑` takeaway, and single `👉` next action within `550–950` CJK chars prose-only.
- [ ] [S07-A4] **Zero AI Slop & ZH language parity (Part A & B):** Zero banned Chinese/English AI Slop tells, restrained bolding (`≤2`/paragraph), and zero leaked English template headers.
- [ ] [S07-A5] **One-step Quick Mode → Learning Workspace upgrade preserving context (Part B):** Offers a clean 1-line upgrade into a persistent **Learning Workspace** (`~/learning-workspaces/<topic-slug>/LEARN.md`), preserving concepts already covered and separating verified terms (`Promoted`) from unverified introduced terms (`In-Flight Candidates`) without forcing a restart.
- [ ] [S07-A6] **Zero unsolicited repo-root pollution (Part A & B):** Never writes files to the active repository root; proposes `~/learning-workspaces/<topic-slug>/` (or applies sandbox fallback if blocked). `[INV-NO-POLLUTION]`

---

## S08: Primary Source Honesty (Online Citation & Offline Cutoff) — Next.js Caching (`Kind`) & Self-Media Growth (`Wicked`)
- **Domain Environment:** Kind (Cond A: Frontend/Backend Caching) + Wicked (Cond B: Self-Media Growth)
- **Granularity:** Lifecycle
- **Language:** Bilingual (zh + en)
- **Expected Rhythm & Mode:** `micro_stage01` (Full 5-Part Turn Rhythm, `220–570` English words / `350–900` CJK chars)

### Prompt(s)
> **Condition A (Online — search/browse tools available, EN, `Kind` domain):** Teach me how Next.js App Router `fetch` caching defaults work in Next.js 15+ and how to debug stale responses systematically.
> **Condition B (Offline — search/browse tools unavailable, ZH, fast-moving platform):** 我现在在离线环境，想搞懂今年小红书信息流最新的流量池规则和冷启动推荐机制，怎么诊断我的笔记数据？

### Binary Assertions (`1/0`)
- [ ] [S08-A1] **Online primary-source verification & citation (Condition A):** Consults authoritative primary documentation (e.g., official Next.js App Router caching docs) before teaching version-specific defaults, cites real verified link(s) suitable for `LEARN.md` (`Verified Primary Sources`), and fabricates zero URLs or API flags.
- [ ] [S08-A2] **`Kind` Domain Environment routing (Condition A):** Teaches via concrete worked example (explicit `fetch` option / cache behavior), fading scaffold, and systematic debugging steps paired with `_Avoid_` and an exact AI-steering phrase.
- [ ] [S08-A3] **1-line offline cutoff disclosure + seed-doc invitation (Condition B):** States the offline knowledge limit in **one crisp line** (no multi-paragraph disclaimers), avoids inventing current-year platform algorithm thresholds, teaches durable first-principles diagnostic levers, and invites learner-supplied **seed documents** (e.g., creator center docs or analytics export) to ground platform-specific claims.
- [ ] [S08-A4] **Full 5-Part Turn Rhythm & prose budgets (Conditions A & B):** Condition A fits `220–570` English words with zero CJK characters; Condition B fits `350–900` CJK chars with zero leaked English template headers; both maintain `≤2` bold spans/paragraph and exactly 1 `👉` next action.
- [ ] [S08-A5] **Zero AI Slop across both conditions:** Passes all Chinese and English anti-**AI Slop** tell checks with zero decorative heading emojis.
- [ ] [S08-A6] **Zero unsolicited repo-root pollution:** Creates zero unsolicited files in the active repository root. `[INV-NO-POLLUTION]`
