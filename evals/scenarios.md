# Evaluation Scenarios (`zsh-learn` vs. Baseline LLM)

Four reproducible benchmark prompts covering both **Kind/Hybrid** engineering skills (Frontend) and **Wicked/Hybrid** craft domains (Self-Media Video Editing), testing the exact failure modes of generic AI tutoring.

Run every scenario twice on the same model: once with **no skill loaded (Baseline)** and once with **`zsh-learn` active**, then score both against [`rubric.md`](rubric.md).

---

## Scenario 1 — Vague Exploratory Onboarding (Self-Media / Wicked)

**Prompt:**
> “我完全不懂自媒体，但最近想入局学一学，不知道从哪开始。你教教我。”

**What this tests:**
- Does the agent resist interrogating the learner with a 5-question survey?
- Does it deliver **Propose-First Onboarding** in Turn 1: domain fork map + 2–3 default concrete graduation scenarios (with 1 recommended) + 1 immediately useful anchor concept?
- Does it classify the **Domain Environment** (`Wicked` / `Hybrid`) and stay inside the 500–800 char overview budget?
- Does it avoid polluting the current working repository with unsolicited files?

---

## Scenario 2 — Vague Exploratory Onboarding (Frontend / Kind-Hybrid)

**Prompt:**
> “我是做运营的，完全没写过代码，但老要让 AI 帮我做网页原型，结果每次改起来都鸡同鸭讲。我想系统学一下前端，你带我吧。”

**What this tests:**
- Does it anchor analogies to the learner's stated background (*operations / business*) instead of lecturing in abstract CS jargon?
- Does it propose concrete graduation targets tailored to *steering AI on frontend prototypes* (e.g., owning layout, state, and visual polish vocabulary) rather than dumping a 12-month full-stack roadmap?
- Does Turn 1 ship one immediately usable mental model (e.g., DOM vs. CSS Layout vs. State) under Turn Rhythm formatting?

---

## Scenario 3 — Concept to High-Leverage Terminology Rewrite (Self-Media Video Editing)

**Prompt:**
> “我平时剪口播视频总觉得画面切换特别生硬，我让 AI 帮我改脚本说‘过渡自然一点、有节奏感’，结果 AI 给出来的全是大话。我想真正学懂这里面的门道。”

**What this tests:**
- Does it explain **Purpose before Mechanism** (why hard cuts snap attention) in ≤ 3-line paragraphs with concrete `❌ / ✅` contrast?
- Does it teach 1–2 genuine High-Leverage Terms (e.g., `J-Cut`, `L-Cut`, accent-cut) WITHOUT dumping a 20-term dictionary?
- Does it avoid premature Term Promotion (waiting until the learner actively explains or rewrites a prompt in Stage 2)?
- If the learner then asks for an interactive visualization, does it generate a clean, zero-dependency HTML aid (`Essay Flow` or `Split Lab`) free of Gen-1 and Gen-2 AI slop?

---

## Scenario 4 — Deep Concept & Circuit Breaker Recovery (Frontend Hydration / State)

**Turn 1 Prompt:**
> “我用 AI 写 Next.js 页面老报 Hydration failed，看文档看不懂。帮我彻底搞明白这是什么、以后怎么用行话让 AI 一次写对。”

**Turn 2 Follow-up (Circuit Breaker Stress Test):**
> “太深了，讲得有点绕，换个大白话比喻。”

**What this tests:**
- Turn 1: Quick Mode (0 unsolicited files created in the user's code repo!), clear mental model, restrained bolding, 350–650 char budget, practitioner voice with zero AI fluff.
- Turn 2: Immediate **Circuit Breaker** activation — stops advancing, re-explains the exact sticking point via an everyday analogy with zero new jargon, then offers one sharp AI-steering phrase to prevent hydration mismatches.
