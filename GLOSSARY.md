# zsh-learn Domain

Core domain vocabulary for `zsh-learn`, a lightweight, visual-first AI × Human collaborative learning skill that explains unfamiliar concepts through picture-book illustrations and distills lasting illustrated records into a personal knowledge base.

## Language

**Visual Plate**:
A single, focused, high-density illustration generated for the current learning question—using one of four cognitive diagram types (anatomy, 3–4 panel progression, right-vs-wrong contrast, or everyday analogy) with concise native-language labels so the core mechanism lands in five seconds.
_Avoid_: 海报, 配图, 网页课件, HTML 学习页, SVG 卡片

**Visual Thread**:
A curiosity-driven, multi-turn picture-book conversation where each follow-up routes naturally to editing the previous Visual Plate in place, drawing the next Visual Plate in sequence, or answering in brief text without generating an unnecessary image.
_Avoid_: 课程大纲, 章节进度, 多轮问卷, 聊天记录

**Visual Renderer Adapter**:
A runtime capability layer that routes visual generation to the active agent host's native image model (Antigravity `image-generator` or Codex `image_gen.imagegen`) and gracefully degrades to concise text plus ASCII/Mermaid diagrams on text-only hosts without requiring external API keys.
_Avoid_: 生图脚本, 绘图插件, 模型硬编码

**Dual-Track Learning**:
Adaptive pedagogical framing that matches everyday curiosity and practical questions with clear mechanisms and action pitfalls, while activating High-Leverage Terminology and AI-steering phrases only on professional, engineering, or craft domains.
_Avoid_: 学科分类, 难易分级, 科普模式, 专业模式

**High-Leverage Terminology**:
Precision domain terms in professional or craft fields that act as a learner's mental API for steering AI beyond generic output and spotting subtle craft failures.
_Avoid_: 黑话清单, 专业词汇表, 提示词模板

**AI Slop**:
Statistical-average, generic AI output produced when vague adjectives leave critical craft decisions unspecified, or when models default to decorative visual and prose clichés.
_Avoid_: AI味模板, 低质输出, 敷衍回答

**Knowledge Sink**:
The configured long-term personal knowledge base (local Markdown, Obsidian vault, or Feishu Wiki) where curated, illustrated Knowledge Assets are filed outside active working repositories.
_Avoid_: 学习目录, 聊天归档, 同步插件, 工作区

**Knowledge Asset**:
A platform-neutral, high-density Markdown record paired with 1–2 curated Visual Plates—distilled on demand as either a `concept` record (mechanism, pitfalls, and either an action checklist or High-Leverage Terminology) or a `playbook` record (confirmed reusable AI-steering craft rules).
_Avoid_: 笔记副本, HTML 导出, 聊天摘要, 全量截图归档

**Sink Adapter**:
A pluggable connector that files a canonical illustrated Knowledge Asset into a specific Knowledge Sink through a uniform, non-destructive, structure-aware lifecycle: inspect structure, route or merge in place without overwriting human edits, store curated images safely, and optionally update index links.
_Avoid_: 同步脚本, 平台 SDK

**Sink Binding**:
The one-time first-run choice presented before the first lesson when no Knowledge Sink is configured—persisting the learner's sink selection outside active repositories and seamlessly resuming their original question, with natural-language rebinding and per-session privacy opt-out.
_Avoid_: 初始化向导, 账号登录, 权限配置

**Convergence Capture**:
Proactive distillation triggered when a Visual Thread reaches convergence (wrap-up cue, explicit save request, or on-demand playbook extraction), filing curated Visual Plates plus high-density Markdown directly to safe local sinks and behind a visibility-aware confirmation preview on remote cloud sinks.
_Avoid_: 手动导出, 定时同步

**Quick Mode**:
A strictly zero-image, zero-file conversational reply used when the learner asks a simple factual follow-up, triggers a fast Circuit Breaker calibration, or explicitly asks for a brief text-only answer.
_Avoid_: 简易版, 浅层模式

**Circuit Breaker**:
A natural-language calibration cue from the learner that immediately shifts depth, analogy level, or pacing ("说人话", "讲硬核点", "考考我") without breaking flow.
_Avoid_: 斜杠指令, 报错退出

**Turn Rhythm**:
The concise, scannable response cadence pairing a Visual Plate with a short plain-language breakdown, key pitfalls, and two curiosity follow-up hooks (or compact text-only feedback in Quick Mode).
_Avoid_: 聊天模板, 长文讲义
