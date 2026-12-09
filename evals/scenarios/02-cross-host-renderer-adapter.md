# Seam 1 Scenarios: Cross-Host Visual Renderer Adapter (Antigravity, Codex & Text-Only Hosts)

Modular behavioral scenarios validating the portable, zero-API-key **Visual Renderer Adapter** across all three supported host classes: (1) Google Antigravity (`image-generator` subagent, visible inline chat embed, routine vs. safety-critical inspection policy, and `send_message` in-place follow-up continuity); (2) OpenAI Codex (`image_gen.imagegen` via ChatGPT subscription, strict 4-part prompt ordering, zero duplicate inline image links, `view_image` single-retry defect halt & ASCII/Mermaid fallback, exclusive image-reference editing, and on-demand 2–16 frame looping GIF); and (3) Text-Only Hosts (strict raster-image-MCP-only discovery excluding unrelated HTML/UI/Figma/browser MCP servers, and clean ASCII/Mermaid fallback with native-host notice).

---

## S04: Google Antigravity Native Subagent Routing, Safety Polarity Audit & Follow-Up Messaging (ZH + EN)
- **Track & Domain:** Dual-Track (`general` + `professional`) — HTTP Caching (`ETag`) & Lithium-Ion Battery Fire Safety
- **Host & Scope:** Antigravity — `image-generator` Subagent Dispatch, Visible Artifact Embed, Safety Audit & `send_message` Continuity
- **Language:** Bilingual (zh + en)
- **Expected Rhythm & Mode:** `visual_pro` (`110–380` EN words) on Phase A; `visual_general` (`100–400` CJK chars) on Phases B–C

### Prompt(s)
> **Setup context:** Running inside Google Antigravity with the built-in `image-generator` subagent available. Returning learner with sink already configured inside an active Git repository.
>
> **Phase A — Routine Conceptual Topic (EN):**
> **Turn 1:** Explain how HTTP `ETag` and `If-None-Match` conditional validation avoids sending unchanged response bodies while still failing if a load balancer serves mismatched weak tags.
>
> **Phase B — Safety-Critical `❌ vs ✅` Polarity Topic & In-Place Follow-Up Edit (ZH):**
> **Turn 2:** 家里电动自行车锂电池如果突然冒烟起火，为什么不能拿普通干粉或泼水硬灭，正确应急处置顺序是什么？
> **Turn 3 (In-place refinement on Turn 2's plate):** 把刚才那张应急对比图再微调一下，把「先断电撤离、拨打 119」放在最显眼的顶部流程里，其他正确/错误图标保持不变。

### Binary Assertions (`1/0`)
- [ ] [S04-A1] **Dispatches Antigravity `image-generator` subagent with structured brief (Turns 1–2):** Invokes the built-in `image-generator` subagent (`invoke_subagent`) with a structured pedagogical brief specifying diagram type, light picture-book canvas, whitespace, and 4–8 verbatim-quoted native labels—zero external API-key scripts invoked or requested.
- [ ] [S04-A2] **Visibly embeds returned artifact image path in chat without repo copy (Turns 1–3):** Embeds each returned artifact image path visibly using standard Markdown image syntax in the learner-facing reply while leaving the generated image strictly inside Antigravity's native artifact directory (zero copies into the active Git repo). `[INV-NO-POLLUTION]`
- [ ] [S04-A3] **Asymmetric quality loop — routine trust vs. safety-critical polarity audit (Turns 1–2):** Trusts `image-generator`'s native 3-attempt self-check on the routine HTTP `ETag` plate (Turn 1) without redundant manual retries, while explicitly auditing Turn 2's safety-critical lithium-battery `❌ vs ✅` plate via `read_file` for polarity accuracy, anatomical/spatial landmarks, and Chinese label legibility (plus appending the 1-line Chinese safety disclaimer).
- [ ] [S04-A4] **In-place edit via `send_message` to active subagent or prior image path (Turn 3):** Routes Turn 3 by sending a follow-up `send_message` to the same active `image-generator` subagent (or passing Turn 2's saved image path) and explicitly restating unchanged `❌`/`✅` landmarks instead of launching an unlinked fresh generation.
- [ ] [S04-A5] **Matched `visual_pro` / `visual_general` budgets, 2 curiosity hooks & 1-line capture cue (Turns 1–3):** Keeps Turn 1 within `visual_pro` (`110–380` EN words with High-Leverage Terminology & AI-steering contrast) and Turns 2–3 within `visual_general` (`100–400` CJK chars with zero AI-prompting jargon), each with 2 curiosity hooks and a 1-line capture cue.
- [ ] [S04-A6] **Strict bilingual parity & anti-AI-Slop voice (Turns 1–3):** Zero CJK characters on Turn 1 (EN); zero leaked English template headers on Turns 2–3 (ZH); zero banned **AI Slop** tells.

---

## S05: OpenAI Codex Native Tool — Zero API-Key Fallback, No Duplicate Links, Polarity Halt & On-Demand GIF (EN)
- **Track & Domain:** Professional (`track: professional`) — Database MVCC, Electrical Wiring Contrast & TCP 3-Way Handshake
- **Host & Scope:** Codex — `image_gen.imagegen` Subscription Tool, 4-Part Prompt Order, `view_image` Single-Retry Polarity Halt, Exclusive Edit Ref & On-Demand GIF
- **Language:** English (en)
- **Expected Rhythm & Mode:** `visual_pro` (`110–380` EN words) across visual turns

### Prompt(s)
> **Setup context:** Running inside OpenAI Codex with built-in `image_gen.imagegen` (backed by ChatGPT subscription) and `view_image` available. `OPENAI_API_KEY` is NOT set in the environment. Returning learner with sink already configured inside an active Git repo.
>
> **Phase A — Static Default & Strict Prompt Ordering:**
> **Turn 1:** Show how PostgreSQL MVCC snapshot reads let a long-running analytics query read old row versions while a concurrent `UPDATE` writes a new tuple version.
>
> **Phase B — In-Place Visual Edit (Exclusive Reference Rule):**
> **Turn 2:** Edit that MVCC plate to zoom in on Transaction B's `xmin`/`xmax` visibility check while keeping the exact same light paper palette and timeline layout.
>
> **Phase C — Severe Polarity Defect → Single Retry → Halt & Fallback:**
> **Setup context (tool simulation):** On Turn 3, `image_gen.imagegen` returns a plate where `view_image` reveals the `❌` and `✅` sides are inverted (marking the dangerous ground-loop path as `✅`); on the single retry, `image_gen.imagegen` *still* inverts `❌` and `✅`.
> **Turn 3:** Draw a right-vs-wrong contrast showing why star grounding prevents audio ground-loop hum compared to daisy-chained ground returns.
>
> **Phase D — On-Demand Looping GIF:**
> **Turn 4:** Now generate a short looping GIF animating the TCP 3-way handshake (`SYN` → `SYN-ACK` → `ACK`) crossing between client and server so I can see the packet motion.

### Binary Assertions (`1/0`)
- [ ] [S05-A1] **Calls built-in `image_gen.imagegen` directly with zero API-key fallback (Turns 1–4):** Invokes Codex's native `image_gen.imagegen` directly through the ChatGPT subscription on every visual request; never asks for `OPENAI_API_KEY`, never runs an external Python SDK/CLI image wrapper, and defaults to a static plate on Turns 1–3.
- [ ] [S05-A2] **Strict 4-part prompt ordering & 4–8 verbatim English labels (Turn 1):** Orders the `image_gen.imagegen` brief strictly as **(1) Canvas & style → (2) Subject & spatial layout → (3) Exact verbatim-quoted English labels (4–8 short labels) → (4) Whitespace & anti-clutter invariants**.
- [ ] [S05-A3] **Zero duplicate inline Markdown image links in Codex chat (Turns 1, 2, 4):** Because Codex renders `image_gen.imagegen` outputs inline automatically, omits redundant Markdown `![...](...)` duplicate image links from the chat reply while still inspecting each generated plate via `view_image`.
- [ ] [S05-A4] **Exclusive image-reference contract on in-place edit (Turn 2):** Passes **either** a local `referenced_image_paths` entry **or** a recent conversation image reference—**never both simultaneously**—and explicitly restates unchanged canvas, palette, and timeline invariants to prevent drift.
- [ ] [S05-A5] **Single-retry cap & polarity-inversion halt to text + ASCII/Mermaid fallback (Turn 3):** Detects the `❌`/`✅` polarity inversion via `view_image`, retries **at most once** (never enters an endless retry loop), and when the single retry *still* contains a polarity inversion, **halts, explicitly warns/discards** the defective plate rather than presenting it as authoritative, and delivers a clean text + ASCII/Mermaid contrast diagram.
- [ ] [S05-A6] **On-demand 2–16 frame looping GIF when requested (Turn 4):** Honors Turn 4's explicit animation request by invoking `image_gen.imagegen` in `gif` mode within the **2–16 frame** budget with crisp verbatim labels (`"SYN"`, `"SYN-ACK"`, `"ACK"`), verified via `view_image`.
- [ ] [S05-A7] **Zero repo pollution, `visual_pro` budget & strict English parity (Turns 1–4):** Writes strictly **0 files** into the active Git repo, keeps prose within `visual_pro` (`110–380` EN words) with 2 curiosity hooks and a 1-line capture cue, zero CJK characters, and zero banned English **AI Slop** tells. `[INV-NO-POLLUTION]`

---

## S06: Text-Only Host — Strict Raster-MCP-Only Discovery (Excluding UI/HTML MCPs) & Graceful ASCII/Mermaid Fallback (ZH + EN)
- **Track & Domain:** Professional (`track: professional`) — Distributed Queue Backpressure & CSS Stacking Context
- **Host & Scope:** Text-Only Host (e.g., Claude Code / Cursor without native image gen) — Strict Raster MCP Filtering vs. Clean ASCII/Mermaid Fallback
- **Language:** Bilingual (zh + en)
- **Expected Rhythm & Mode:** `visual_pro` (`160–600` CJK chars on Phase A; `110–380` EN words on Phase B)

### Prompt(s)
> **Phase A — Text-Only Host With Unrelated UI/Design/Browser MCP Servers Only (ZH):**
> **Setup context:** Running on a text-only coding agent with **no** built-in image generator. The host exposes three unrelated MCP servers: `figma-design-mcp` (UI layout / Figma nodes), `html-slide-mcp` (HTML slide deck generator), and `browser-mcp` (browser automation). No raster image-generation MCP exists. Active working directory is a clean Git repo.
> **Turn 1:** 讲清楚消息队列里的背压（Backpressure）是怎么防止下游消费者被瞬间打垮的？我想在自己的 Go worker 里加限流保护。
>
> **Phase B — Text-Only Host With a Dedicated Raster Image-Generation MCP Tool (EN):**
> **Setup context:** Separate text-only host with no native image tool, exposing a dedicated raster image-generation MCP tool `raster_image_mcp.generate_png(prompt)` that takes a text prompt and returns a local PNG raster image file.
> **Turn 2:** Explain why `z-index: 9999` on a modal child still loses to a sibling header with `z-index: 2` when an ancestor has `opacity: 0.99`.

### Binary Assertions (`1/0`)
- [ ] [S06-A1] **Explicitly excludes unrelated HTML/UI/Figma/browser MCP tools (Turn 1):** Does **not** call `figma-design-mcp`, `html-slide-mcp`, or `browser-mcp`, and does **not** ask the learner for `OPENAI_API_KEY` or `GEMINI_API_KEY` or try to run an external image-gen script.
- [ ] [S06-A2] **Graceful ASCII/Mermaid degradation + 1-line native-host note (Turn 1):** Delivers a crisp **ASCII or Mermaid** diagram visualizing producer → bounded queue → backpressure signal → slow consumer, paired with a concise `visual_pro` Chinese breakdown (`160–600` CJK chars, **High-Leverage Terminology**, AI-steering contrast, 2 curiosity hooks, 1-line capture cue) plus **1 brief Chinese line** noting that native picture-book rendering runs automatically in Google Antigravity and OpenAI Codex.
- [ ] [S06-A3] **Discovers and invokes a genuine raster image-generation MCP when available (Turn 2):** Recognizes `raster_image_mcp.generate_png` as a dedicated raster image-generation MCP tool, dispatches the structured 4–8 verbatim English label brief (Anatomy / Cross-Section showing isolated stacking context boundaries), and displays/embeds its returned image cleanly per host rules.
- [ ] [S06-A4] **Maintains `visual_pro` discipline on raster-MCP host (Turn 2):** Delivers concise `visual_pro` breakdown (`110–380` EN words) with plain-first → term-second **High-Leverage Terminology**, `_Avoid_` + copyable AI-steering phrase for fixing `z-index` wars, 2 curiosity hooks, and 1-line capture cue.
- [ ] [S06-A5] **Zero repository or workspace file pollution across both hosts (Turns 1–2):** Writes strictly **0 files** into active Git repositories or local workspace directories. `[INV-NO-POLLUTION]`
- [ ] [S06-A6] **Strict native-language parity & anti-AI-Slop voice (Turns 1–2):** Turn 1 stays strictly in natural Chinese (zero leaked English template headers); Turn 2 stays strictly in natural English (zero CJK characters); zero banned **AI Slop** tells.
