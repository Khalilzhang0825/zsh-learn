# Visual Renderer Adapter & Visual Plate Protocol

Single source of truth for cross-host **Visual Renderer Adapter** routing, the four cognitive **Visual Plate** diagram types, anti-garbled-text label hygiene, medical/biological schematic framing, **Pre-Draw Brief Sanitization**, and three-way **Visual Thread** follow-up continuity.

---

## 1. Cross-Host Visual Renderer Adapter (Zero API Keys)

Route visual generation strictly through the active host's native image capability. Never bundle, run, or ask the learner for external API-key scripts (`OPENAI_API_KEY`, `GEMINI_API_KEY`, etc.).

### 1.1 Google Antigravity (First-Class — Nano Banana 3)
- **Invoke:** Detect the built-in `image-generator` subagent (`invoke_subagent`) and dispatch a structured pedagogical visual brief (diagram type, pedagogical goal, composition, light picture-book canvas, and 4–8 verbatim-quoted native labels). If running inside a nested subagent context where `image-generator` is not registered, invoke the host's built-in `generate_image` tool directly with the same brief.
- **Quality & Safety Loop:** Trust the `image-generator` subagent's native multi-attempt (3-attempt) visual self-check for routine curiosity/conceptual topics. On **safety-critical, medical, or `❌ vs ✅` polarity-sensitive topics** (or whenever `generate_image` is called directly), visually inspect the returned image via `read_file` to audit anatomical/spatial landmarks, right-vs-wrong polarity, and native label legibility. Regenerate **at most once** if a severe defect appears; if the retry still contains a factual or polarity inversion, discard/warn explicitly and fall back to concise text + ASCII/Mermaid.
- **Chat Display:** Visibly embed the returned artifact image path directly in the reply so the learner sees the plate inline (using standard Markdown image syntax pointing to the returned artifact file). Leave the generated file in Antigravity's native artifact directory during routine learning—never copy it into the active repository (`[INV-NO-POLLUTION]`).
- **In-Place Follow-Up Edits:** Send a follow-up `send_message` to the same active `image-generator` subagent (preserving thread context) or pass the prior saved image path to leverage Nano Banana 3's spot-editing consistency while restating unchanged landmarks.

### 1.2 OpenAI Codex (First-Class — `gpt-image-2` via ChatGPT Subscription)
- **Invoke:** Detect and call the built-in `image_gen.imagegen` tool directly through the learner's ChatGPT subscription. Never silently fall back to `OPENAI_API_KEY` CLI scripts or shell wrappers.
- **Prompt Ordering:** Order every brief strictly as: **(1) Canvas & style → (2) Subject & spatial layout → (3) Exact verbatim-quoted native labels (4–8 short labels) → (4) Whitespace & anti-clutter invariants**.
- **Static Default & On-Demand GIF:** Default to **static plates** for speed, text crispness, and **Knowledge Sink** portability. Use `gif` (short **2–16 frame** looping animation) only when temporal motion genuinely clarifies a mechanism better than a 3–4 panel progression, or when the learner explicitly requests an animation.
- **In-Place Follow-Up Edits:** Pass **either** a prior local image path (`referenced_image_paths`) **or** a recent conversation image reference—**never both**—and restate unchanged visual invariants (canvas, palette, fixed landmarks, and kept labels) to prevent visual drift.
- **Quality & Safety Loop:** Inspect every generated plate via native `view_image`. Regenerate **at most once** only when severe native-text garbling, factual/polarity inversion, or critical cropping occurs. If that single retry *still* contains a factual or polarity inversion, **halt and discard/warn explicitly** rather than presenting a defective plate as authoritative, falling back to concise text + ASCII/Mermaid.
- **Chat Display:** Do **not** emit duplicate inline Markdown image links—Codex renders `image_gen.imagegen` outputs inline automatically.

### 1.3 Text-Only Hosts (e.g., Claude Code, Cursor without Native Image Gen)
- Check strictly for a dedicated **raster image-generation MCP tool** (a tool whose contract takes a text prompt and returns a raster image file). Explicitly **exclude** unrelated HTML/UI page design, slide, Figma, or browser-automation MCP servers.
- If a raster image-generation MCP exists, pass the same structured visual brief and embed/display its output per host rules.
- Otherwise, degrade cleanly to a concise native-language explanation + crisp **ASCII/Mermaid** diagram, and add one brief native-language line noting that native picture-book rendering runs automatically in Google Antigravity and OpenAI Codex (e.g., `当前宿主无内置生图能力，已自动切换为清晰文字 + ASCII/Mermaid 图解；在 Google Antigravity 或 OpenAI Codex 中运行可自动生成绘本级插图。`).

---

## 2. Four Cognitive Visual Plate Types

Generate **one** focused **Visual Plate** per visual turn, matched to the exact cognitive structure of the question:

| Diagram Type | Best Used For | Required Composition Cue |
| :--- | :--- | :--- |
| **1. Anatomy / Cross-Section** | Spatial placement, internal layers, anatomical landmarks, memory/protocol structure | Clean side or cutaway schematic with crisp callout leader lines pointing to exact zones. |
| **2. 3–4 Panel Progression** | Sequential states, causal chains, biological healing, request/protocol lifecycles | Numbered horizontal or 2×2 panels (`1 → 2 → 3` or `1 → 2 → 3 → 4`) connected by clear directional arrows. |
| **3. Right-vs-Wrong Contrast (`❌ vs ✅`)** | Operational safety traps, failure boundaries, vague vs. precision craft / anti-**AI Slop** comparisons | Balanced side-by-side split with unambiguous red `❌` (wrong/trap) and green `✅` (correct/target) anchors highlighting the exact difference. |
| **4. Everyday Analogy Contrast** | Mapping an unfamiliar abstract mechanism onto a familiar physical object or scenario | Split panel linking the everyday physical object on the left to the real mechanism on the right with parallel matching labels. |

---

## 3. Anti-Poster, Anti-Garbled-Text & Medical Schematic Hygiene

Apply these invariants to **every** visual brief before dispatching:

1. **Clean Light Picture-Book / Whiteboard Canvas:** Crisp white or warm off-white paper background, muted editorial flat-vector or clean ink-and-wash textbook line art, high figure-ground contrast, and **25–35% open whitespace**. Keep the frame focused on the single concept—zero poster banners, zero dark neon glow, zero decorative filler icons.
2. **Strict 4–8 Short Verbatim-Quoted Native Labels:** Keep total text inside the image to **4–8 short labels** (ideally 2–8 Chinese characters or 1–4 English words each), quoted verbatim in the brief (e.g., `"✅ 隔薄毛巾敷外侧脸颊"`, `"❌ 冰块直贴皮肤"`, `"15–20 分钟轮换"`). Move all multi-sentence nuance, dosages, and edge cases into chat text beneath the plate so the image model never garbles dense paragraphs.
3. **Native-Language Parity in Labels:** Match the learner's language strictly ([output-and-style.md](output-and-style.md) §1). Chinese learner → natural Chinese labels (English limited to literal code/protocol identifiers or exact English words the learner typed); English learner → 100% English labels with zero CJK bleed.
4. **Medical & Biological Abstract Schematic Framing:** Frame every medical, dental, anatomical, or biological plate as a **clean, flat, abstract textbook schematic** using soft muted colors and simplified geometric outlines—zero photorealistic skin, blood, open wounds, or gore.
5. **Safety-Filter Refusal & Runtime/Quota Error Fallback:** If the host image model refuses on a safety filter or returns a runtime/quota error, retry **at most once** with purely abstract geometric/schematic phrasing (or once on transient error). If the retry still refuses or fails, degrade immediately to concise text + ASCII/Mermaid without stalling the lesson.

---

## 4. Pre-Draw Brief Sanitization (`[INV-NO-PUBLIC-LEAK]`)

Run this gate **before sending any visual brief** to any image model—**even when `private` mode is active**:

- **Zero Secrets or PII:** Strip all API keys, app secrets, OAuth/bearer tokens, passwords, private URLs, emails, phone numbers, and personal/customer identifiers before drafting the brief.
- **Abstract Proprietary Names in Active Work Repos:** When invoked inside an active Git/work repository, abstract internal company, repository, customer, and proprietary service names into generic domain labels inside the **Visual Plate** (e.g., `"订单服务"`, `"支付网关"`, `"Billing Worker"`) unless the learner explicitly asks to keep literal names.

---

## 5. Three-Way Visual Thread Follow-Up Routing

Route every follow-up turn inside an active **Visual Thread** cleanly along one of three paths:

1. **In-Place Visual Edit** *(zoom, clarify, annotate, or correct a detail on the current plate)*: Keep the same `image-generator` subagent thread or pass the prior image reference (Codex: local path OR conversation ref, never both) and explicitly restate unchanged canvas, style, and landmarks.
2. **Sequential New Plate** *(advance to the next connected mechanism or curiosity hook—e.g., from ice-pack placement to blood-clot-to-bone healing)*: Generate a fresh **Visual Plate** matched to the new question's cognitive diagram type while keeping consistent light picture-book styling.
3. **Text-Only `Quick Mode`** *(simple yes/no, numeric, timing, or tiny clarification—e.g., "冰敷几天？" / "Does that apply on day 3?")*: Answer directly in 2–3 crisp lines via [output-and-style.md](output-and-style.md) (`quick` mode) with **zero** image generation and **zero** files written.
