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
An isolated local directory (defaulting outside the user's active project repository under `~/learning-workspaces/<topic-slug>/`) for a single domain a learner is studying, containing a single `LEARN.md` console plus on-demand `PLAYBOOK.md` and `aids/`.
_Avoid_: 笔记本, 知识库, 聊天记录, 仓库内学习文件夹

**Quick Mode**:
A zero-file, single-session flow used when a learner only wants to grasp one isolated concept quickly without creating a Learning Workspace.
_Avoid_: 简易版, 浅层模式

**High-Leverage Terminology**:
Precision domain concepts internalized through demonstrated use that act as a learner's mental API for commanding AI and spotting generic output.
_Avoid_: 黑话清单, 专业词汇表, 提示词模板

**AI Slop**:
Statistical-average, generic AI output produced when vague adjectives leave critical craft decisions unspecified, or when models default to overused visual and prose clichés.
_Avoid_: AI味模板, 低质输出, 敷衍回答

**Interactive Teaching Aid**:
A zero-dependency, single-file HTML artifact used strictly for mechanisms, contrasts, or reference lookups that static prose cannot effectively convey. Routed to either Essay Flow or Split Lab based on cognitive shape.
_Avoid_: 网页课件, Bento 卡片, PPT

**Essay Flow**:
The single-column narrative Interactive Teaching Aid layout (660px measure, wide-screen floating margin sidenotes, inline playable simulations) used when step-by-step explanation and mental-model prose carry the primary load.
_Avoid_: 长文页面, 博客模板

**Split Lab**:
The sticky two-pane Interactive Teaching Aid layout (42% clickable guide on the left, 58% persistent interactive workbench on the right) used when hands-on parameter play, side-by-side comparison, or multi-concept lookup carries the primary load.
_Avoid_: 仪表盘, 后台分栏

**Propose-First Onboarding**:
A zero-interrogation cold start where the teacher delivers a domain map, default practice scenarios, and one immediate anchor concept on the first turn instead of asking a questionnaire.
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
