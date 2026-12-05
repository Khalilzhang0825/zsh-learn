# zsh-learn Domain

Core domain vocabulary for `zsh-learn`, an open-source AI × Human collaborative learning skill that guides a complete novice to professional competence in an unfamiliar domain.

## Language

**Competent Practitioner**:
The target graduation bar for a learner: able to explain core mental models, wield domain High-Leverage Terminology to steer AI beyond default output, and independently judge and deliver a real domain artifact.
_Avoid_: 精通 (Mastery), 行业专家, 科普入门

**Domain Environment**:
The feedback structure of the target domain — Kind (stable rules, fast unambiguous feedback), Wicked (shifting rules, taste and judgment, delayed feedback), or Hybrid — which determines how teaching and verification drills are routed.
_Avoid_: 学科分类, 行业标签

**Learning Workspace**:
An isolated local directory (defaulting outside the user's active project repository under `~/learning-workspaces/<topic-slug>/`) for a single domain a learner is studying, containing interactive single-file HTML learning pages (`<concept-slug>.html`), a single `LEARN.md` console, and on-demand `PLAYBOOK.md`.
_Avoid_: 笔记本, 知识库, 聊天记录, 仓库内学习文件夹

**Knowledge Sink**:
The configured long-term destination (an external knowledge base such as Feishu Wiki or Obsidian, or a local Markdown fallback directory physically separate from the Learning Workspace) where reusable knowledge distilled from learning sessions is filed and organized.
_Avoid_: 学习目录, 聊天归档, 同步插件

**Knowledge Asset**:
A platform-neutral, high-density Markdown record distilled from a completed learning unit or Stage 3 graduation (core mental model, boundary traps, decision criteria, High-Leverage Terminology, AI-steering phrases, and an optional local source reference that is omitted on cloud sinks) designed for long-term human lookup and AI context reuse.
_Avoid_: 笔记副本, HTML 导出, 聊天摘要

**Sink Adapter**:
A pluggable connector that files a canonical Knowledge Asset into a specific Knowledge Sink through a uniform, non-destructive, structure-aware lifecycle: inspect structure, route or merge in place without overwriting human edits, write safely, and optionally update index links.
_Avoid_: 同步脚本, 平台 SDK

**Sink Binding**:
The one-time first-run choice (presented before the first lesson when no Knowledge Sink is configured, then seamlessly resuming the learner's original request—or silently defaulting to local Markdown if ignored) that persists the learner's sink selection outside active project repositories, with on-demand rebinding and per-session privacy opt-out.
_Avoid_: 初始化向导, 账号登录, 权限配置

**Convergence Capture**:
Proactive, memory-system-style distillation initiated when a learning session reaches convergence (wrap-up cue, resolved follow-up Q&A, graduation, explicit save request, or cross-session lazy catch-up of unfiled drafts), executing directly on safe local sinks and behind a visibility-aware confirmation preview on remote sinks, while keeping Explicit Text-Only Quick Mode zero-write unless explicitly requested.
_Avoid_: 手动导出, 定时同步

**Quick Mode**:
A zero-file, text-only conversational flow used when a learner explicitly asks for a brief in-chat answer, triggers a quick Circuit Breaker check, or chooses text-only sandbox mode—writing zero HTML pages, zero drafts, and zero automatic Knowledge Sink files unless explicitly asked to save.
_Avoid_: 简易版, 浅层模式

**High-Leverage Terminology**:
Precision domain concepts internalized through demonstrated use that act as a learner's mental API for commanding AI and spotting generic output.
_Avoid_: 黑话清单, 专业词汇表, 提示词模板

**AI Slop**:
Statistical-average, generic AI output produced when vague adjectives leave critical craft decisions unspecified, or when models default to overused visual and prose clichés.
_Avoid_: AI味模板, 低质输出, 敷衍回答

**Interactive Teaching Aid**:
A zero-dependency, single-file offline HTML learning page (opening with an inline Overview SVG followed by plain-language foundation, hands-on interactive workbench, practitioner boundary traps, and native terminology table) routed to either Essay Flow or Split Lab based on cognitive shape.
_Avoid_: 网页课件, Bento 卡片, PPT

**Essay Flow**:
The single-column narrative Interactive Teaching Aid layout (660px measure, wide-screen floating margin sidenotes, inline playable simulations) used when step-by-step explanation and mental-model prose carry the primary load.
_Avoid_: 长文页面, 博客模板

**Split Lab**:
The sticky two-pane Interactive Teaching Aid layout (42% clickable guide on the left, 58% persistent interactive workbench on the right) used when hands-on parameter play, side-by-side comparison, or multi-concept lookup carries the primary load.
_Avoid_: 仪表盘, 后台分栏

**Propose-First Onboarding**:
A zero-interrogation cold start where the teacher delivers a domain map, default practice scenarios, and one immediate anchor concept on the first turn instead of asking a questionnaire — with a single one-time exception on the very first run when no Knowledge Sink is bound yet, asking once whether to connect a personal knowledge base or fall back to local Markdown.
_Avoid_: 引导问卷, 需求调研, 多轮摸底

**Observable Competency Gate**:
A sub-module progression rule driven by demonstrated learner actions (explaining a mechanism, spotting generic AI output, rewriting with precision terms) rather than lesson count or self-rating.
_Avoid_: 打卡进度, 学习时长, 章节完成度

**Term Promotion**:
The rule that a High-Leverage Terminology entry is only added to the learner's personal glossary after the learner actively uses it in a closed-book explanation or rewrite, paired with the vague phrasing it replaces.
_Avoid_: 预习词表, 词汇表导入

**Brain-First Check**:
A focused skill-verification checkpoint where the learner submits their own judgment, critique, or draft before the AI diagnoses gaps, preventing answer-copying dependence.
_Avoid_: 随堂考试, 刷题, 苏格拉底连环问

**Circuit Breaker**:
A natural-language calibration cue from the learner that immediately shifts depth or pacing (simplify with analogy, skip to hard mechanics, or quiz me now) without breaking flow.
_Avoid_: 斜杠指令, 报错退出

**Turn Rhythm**:
The scannable 5-part conversational layout (coordinate bar, one-line intuition quote, short contrast-driven breakdown with restrained bolding, 1–2 takeaways, single next action) bounded to a strict length budget so every reply is dense yet comfortable to read.
_Avoid_: 聊天模板, 摘要格式
