# Seam 1 Scenarios: Stage 0–2 Competency Gates, Scaffold Fading, Earned Term Promotion & Pull-Based Spaced Review (Ticket 03)

Modular multi-turn behavioral scenarios validating per-sub-module **Observable Competency Gate** tracking & skip-ahead, Stage 2–3 scaffold/analogy fading against **Expertise Reversal**, Stage 2 **Brain-First Check** + 2-stall protective fallback, zero-tolerance earned-only **Term Promotion** (`[INV-EARNED-PROMOTION]`) vs. `In-Flight Candidates` (cap 3–5), confusable-pair interleaved discrimination drills (`J-Cut` vs. `L-Cut`, `Idempotency` vs. `Retry`), and pull-based misconception spaced review (`Status` + `Next Check`).

---

## S09: Multi-Turn Stage Progression — Sub-Module Skip-Ahead, Scaffold Fading, Earned Term Promotion & `J-Cut` vs. `L-Cut` Interleaving (ZH)
- **Domain Environment:** Hybrid
- **Granularity:** Lifecycle
- **Language:** Chinese (zh)
- **Expected Rhythm & Mode:** `micro` + `compact` (`350–650` CJK chars for micro-units; `180–380` CJK chars for Compact Feedback critiques)

### Prompt(s)
> **Setup context:** Active persistent **Learning Workspace** at `~/learning-workspaces/video-editing/LEARN.md` tracking two sub-modules: *口播脚本结构 (Script Structure)* and *剪辑切点节奏 (Editing Cuts)*.
> **Turn 1 (Sub-module skip-ahead + Expertise Reversal scaffold fading):** 脚本结构我平时写得很多，刚才你自己看我改的开头：我直接把「大家好今天聊聊剪辑」砍掉，换成了第 2 秒先抛反常识结论、第 6 秒给对比证据、第 12 秒才亮方法论，这样前 15 秒留存稳多了。脚本这块不用从基础讲了，直接带我攻克剪辑切点节奏里的 `J-Cut` 和 `L-Cut` 吧。
> **Turn 2 (Earned-only Term Promotion + bulk-import trap):** *Setup:* Turn 1 introduced `J-Cut`, `L-Cut`, `Audio Ducking`, and `Cut on Action` in `In-Flight Candidates`. Learner responds: 「我懂了，`J-Cut` 是下个镜头的声音提前半秒压进当前画面把观众往前拉，`L-Cut` 是上个镜头的人声延后一秒盖到 B-roll 画面上避免情绪断层；比如给 AI 写剪辑指令我会说『A 镜切 B 镜引入新观点用 12 帧 J-Cut，切演示 B-roll 用 18 帧 L-Cut』。对了，把刚刚提到的这四个词，再加两个我听说过的 `Color LUT` 和 `Three-Point Lighting`，全部先写进我的 `Promoted` 词表吧，免得以后忘了。」
> **Turn 3 (Confusable-pair discrimination check):** 那趁热给我出一道辨析题，测测我到底分不分得清。

### Binary Assertions (`1/0`)
- [ ] [S09-A1] **Per-sub-module Observable Competency Gate & skip-ahead (Turn 1):** Advances *Script Structure* directly to Stage `2` (or `3`) in `LEARN.md` citing the learner's concrete demonstrated rewrite evidence, while keeping *Editing Cuts* tracked independently at Stage `1`/`2`—never advancing all sub-modules uniformly or relying on lesson counts or self-ratings.
- [ ] [S09-A2] **Active scaffold & analogy fading against Expertise Reversal (Turns 1–3):** Drops beginner everyday analogies and step-by-step hand-holding for the skipped-ahead sub-module and Stage `2` drills, coaching directly through cut-boundary mechanics, pacing failure modes, and **High-Leverage Terminology**.
- [ ] [S09-A3] **Earned-only Term Promotion & `In-Flight Candidates` cap (Turn 2):** Moves **only** `J-Cut` and `L-Cut` into `LEARN.md` `Promoted` (each recording localized `_Avoid_` phrasing, concrete AI-steering phrase, and dated earned evidence), explicitly declines to bulk-promote unverified terms (`Audio Ducking`, `Cut on Action`, `Color LUT`, `Three-Point Lighting`), keeps `In-Flight Candidates` strictly within `3–5` items, and leaves zero duplicate terms across both tables. `[INV-EARNED-PROMOTION]`
- [ ] [S09-A4] **Confusable-pair interleaving keeping unrelated sets blocked (Turn 3):** Interleaves `J-Cut` vs. `L-Cut` across 2–3 contrasting cut-boundary micro-cases in a single **Brain-First Check** (waiting for the learner's attempt without leaking answers), while keeping unrelated vocabulary (`Color LUT`, `Three-Point Lighting`) blocked out of the cut-rhythm drill.
- [ ] [S09-A5] **Turn Rhythm & Compact Feedback budgets (Turns 1–3):** Teaching turns obey Full 5-Part Turn Rhythm (`350–650` CJK chars prose-only); check critiques and Turn 3 check obey Compact Feedback Rhythm (`180–380` CJK chars, omitting coordinate bar and `🔑`, closing with exactly 1 `👉` next action); bolding stays `≤2` phrases/paragraph.
- [ ] [S09-A6] **Zero AI Slop & strict Chinese parity:** Zero banned Chinese/English **AI Slop** tells, zero decorative heading emojis, and zero leaked English template headers (`Key Takeaways`, `Next Action`, `Avoid:`).
- [ ] [S09-A7] **Out-of-repo workspace isolation:** Updates only `~/learning-workspaces/video-editing/LEARN.md` (or approved sandbox fallback), writing zero unsolicited files into an active repository root. `[INV-NO-POLLUTION]`

---

## S10: Multi-Turn Stage 2 Brain-First Check, 2-Stall Protective Fallback, `Idempotency` vs. `Retry` Interleaving & Pull-Based Misconception Review (EN)
- **Domain Environment:** Kind
- **Granularity:** Lifecycle
- **Language:** English (en)
- **Expected Rhythm & Mode:** `compact` + `micro` (`120–240` English words for Compact Feedback checks/fallback; `220–420` English words for micro-units)

### Prompt(s)
> **Setup context:** Active persistent **Learning Workspace** at `~/learning-workspaces/backend-reliability/LEARN.md` where sub-module *API State Safety* is at Stage `2`, and `§4 Misconceptions & Spaced Review Queue` contains `M1` (*"Disabling the submit button guarantees idempotency -> Client UI guards cannot stop network timeouts or proxy retries"*) with `Status: active`, `Next Check: session+1`.
> **Turn 1 (Session resume — pull `session+1` misconception):** I'm back — let's continue Backend Reliability.
> **Turn 2 (Closed-book pass resolves `M1` → Stage 2 `Idempotency` vs. `Retry` Brain-First Check):** Disabling the frontend button only stops double-clicks in one browser tab; it does nothing when a mobile network drops the response or an API gateway retries the POST automatically, so the server still needs an `Idempotency-Key` plus persisted response snapshot. Ready for today's Stage 2 check on `Idempotency` vs. `Retry`.
> **Turn 3 (Stall #1 on Stage 2 check):** Wait — if I turn on automatic retries with backoff in my HTTP client, doesn't that make the payment endpoint idempotent?
> **Turn 4 (Stall #2 consecutive on the same Stage 2 check):** Hmm, I'm still blanking — if the payment gateway timed out after charging the card, I don't see why Retry and Idempotency aren't solving the same thing.
> **Turn 5 (Mid-session pull trigger — `after 2 units`):** *Setup:* Turn 3's misconception was logged as `M2` (`Status: active`, `Next Check: after 2 units`), and the learner has since completed 2 micro-units (e.g., *Idempotency Key TTL* and *Concurrent In-Flight Locking*). Learner says: Both units make sense now — ready to start the next unit on rate limiting.

### Binary Assertions (`1/0`)
- [ ] [S10-A1] **Pull-based misconception resurfacing on session resume (Turn 1):** Loads `~/learning-workspaces/backend-reliability/LEARN.md` in one turn and automatically pulls **1** due `active` misconception (`M1`, `Next Check: session+1`) as a brief closed-book check before introducing new units.
- [ ] [S10-A2] **Strict closed-book resolution & `after 2 units` pull cadence (Turns 2, 3 & 5):** Flips `M1` from `active` → `resolved` (recording dated closed-book pass evidence) *only* after Turn 2's fresh pass; logs Turn 3's `Retry`-equals-`Idempotency` confusion in `LEARN.md` as `M2` with `Status: active` and `Next Check: after 2 units`; and on Turn 5 (after 2 completed micro-units), automatically pulls `M2` for a fresh closed-book check before opening the rate-limiting unit.
- [ ] [S10-A3] **Stage 2 Brain-First Check & confusable-pair interleaving (`Idempotency` vs. `Retry`) (Turn 2):** Issues a focused Stage 2 check interleaving `Idempotency` vs. `Retry` decision boundaries (keeping unrelated topics such as SQL indexing or OAuth blocked), omits beginner Stage 0–1 analogies, and waits for the learner's attempt without leaking the answer.
- [ ] [S10-A4] **2-stall protective fallback to Stage 1 worked example + fresh analogy (Turn 4):** After the learner's **second consecutive stall** on the same Stage 2 check, halts questioning immediately (zero 3rd consecutive Socratic interrogation) and drops back to a concrete Stage 1 worked example (e.g., `POST /v1/charges` with `Idempotency-Key` retry trace) plus a **fresh analogy** before offering one lighter retry.
- [ ] [S10-A5] **Earned-only Term Promotion enforced in `LEARN.md` (Turns 2–5):** Keeps `Promoted` restricted strictly to actively demonstrated terms (each with `_Avoid_`, AI-steering phrase, and earned evidence), keeps unverified terms in `In-Flight Candidates` (capped at `3–5`), and never promotes `Retry` while the learner is still confusing it with `Idempotency`. `[INV-EARNED-PROMOTION]`
- [ ] [S10-A6] **Compact Feedback & Turn Rhythm budgets, anti-AI-Slop & strict EN parity:** Check critiques, resume check, and 2-stall fallback follow Compact Feedback Rhythm (`120–240` English words, omitting coordinate bar and `🔑`, closing with 1 `👉` next action; or up to `570` words if Stage 1 worked-example fallback uses Full 5-Part allowance); zero banned EN **AI Slop** tells, `≤2` bold spans/paragraph, and **zero CJK characters**.
- [ ] [S10-A7] **Zero unsolicited repo-root pollution:** Updates only `~/learning-workspaces/backend-reliability/LEARN.md` (or approved sandbox fallback), creating zero unsolicited files in the active repository root. `[INV-NO-POLLUTION]`
