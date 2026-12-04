# zsh-learn

[English](README.md) · 简体中文

一个零依赖、遵循开放标准的单入口 Agent Skill，覆盖规则明确的技术域（`Kind`）、依赖判断与审美的开放域（`Wicked`）以及复合域（`Hybrid`），把零基础学习者一路带到 **Competent Practitioner（胜任从业者）** 水平——将 **High-Leverage Terminology（高杠杆术语）** 内化为大脑里的控制接口，精准驾驭 AI、摆脱 **AI Slop**。

指令层以精炼英文编写（[SKILL.md](SKILL.md)）以保障跨模型执行稳定性；所有教学对话、工作区文件与交互 HTML 辅助均严格以学习者母语输出，杜绝中英模板串味。

---

## 为什么做 `zsh-learn`

现有的 AI 教学工具往往在四个环节反复失灵：

1. **浮于表面的花哨包装，或令人劝退的术语轰炸**：要么把浅层摘要套进花哨卡片制造“看懂了”的错觉，要么直接倾倒教科书行话压垮新手工作记忆。
2. **零首轮价值的盘问疲劳**：新手刚进陌生领域，连具体场景都说不清，很多 AI 导师却先连问三轮“你的目标是什么、交付物是什么”，迟迟不给任何实质启发。
3. **学完仍无法精准驾驭 AI**：AI 时代，模型决定产出下限，人脑中真正内化的 **High-Leverage Terminology** 决定上限。被动罗列名词从不会教会你把模糊形容词改写为精确控制指令。
4. **阅读节律失控与仓库文件污染**：回复长度在两千字长篇和空洞列表间剧烈摇摆；状态化教学工具则把六七个 Markdown 文件直接散落在你正在开发的生产 Git 仓库根目录。

---

## AI × 人类双向协作学习飞轮

基于现代认知科学实证与四大实践内核（详见[调研总报告](docs/research/global-learning-methods-report.md)），`zsh-learn` 将四段人机协同飞轮压缩为一个单入口技能：

```text
认知阻抗匹配（ELI5）
  └─► 状态化技能内化（teach）
        └─► 高杠杆精准撬动 AI（Articulate）
              └─► 隐性品味反向蒸馏（learn-taste）
```

| 飞轮环节 | `zsh-learn` 的核心工程机制 |
| :--- | :--- |
| **1. 认知降噪桥接（`ELI5`）** | **Propose-First Onboarding（先提案冷启动）**在首轮零盘问直出价值；Stage 0–1 坚持“先意图后机制”，锚定学习者既有背景打比方，慷慨给出完整工作样例，不拿故弄玄虚的反问拖延理解。 |
| **2. 状态化技能内化（`teach`）** | 先诊断 **Domain Environment（领域环境）**：`Kind` 走工作样例与隔离排错；审美/内容类 `Wicked` 走正反案例对比与 **AI Slop** 改写；投资/架构等非审美 `Wicked` 走 2–3 个跨案例结构对照与事前验尸（Pre-mortem）。各子模块按 **Observable Competency Gate（可观测能力门禁）** 推进 Stage `0→3`，进入 Stage 2–3 主动撤除新手脚手架防范专业逆转效应，执行 **Brain-First Check（先脑后 AI 检验）**（连续卡壳 2 次立即回退样例示范），并对纠偏过的错误心智模型执行拉取式间隔复检。 |
| **3. 高杠杆精准撬动（`Articulate`）** | 严守“用过才晋升”的 **Term Promotion（术语晋升）**：新概念先进入 `In-Flight Candidates`（上限 3–5 项），唯有在你闭卷讲清或用于改写/审校后才晋升，并强制绑定它所取代的 `_Avoid_` 模糊词与 `❌/✅` 控 AI 指令。 |
| **4. 隐性品味蒸馏（`learn-taste`）** | Stage 3 围绕真实作品审计毕业，仅从实际修改、否决与确认权衡中蒸馏出可复用的 **Class（类级别）** `PLAYBOOK.md`，优先写机械可查的红线检查项；未明说的理由一律标注 `*inferred*` 并暂停等待确认（**绝不编造 Why**），最后诚实划清边界，将长期 **Wisdom** 交棒给真实人类从业者社区。 |

每一轮对话严格遵循 **Turn Rhythm（对话节律）**（标准教学用完整五段式，短评与纠偏用紧凑反馈节律），遵守纯正文长度预算与从业者口吻（[references/output-and-style.md](references/output-and-style.md)）。

---

## 双速视觉系统（`Blueprint SVG` + `Essay Flow` 与 `Split Lab`）

教学主信道永远是对话（[ADR-0001](docs/adr/0001-dialogue-led-html-aids.md)），所有讲解与视觉控件一律坚持**「先白话破冰 + 日常类比 → 再贴专业术语标签」**。当纯文本不足以一眼看穿时，按 **双速视觉梯度** 共用同一套纸白浅色优先、WCAG AA（`>=4.6:1`）Okabe-Ito 视觉 Token 生成离线单文件（[ADR-0003](docs/adr/0003-dual-layout-html-visual-system.md)）：

- **Speed 1 · `Concept Blueprint SVG`**（[templates/blueprint-anatomy.svg](templates/blueprint-anatomy.svg)）— 约 110–150 行轻量矢量解剖蓝图，一图把「白话动作 → 专业术语（Brain API）→ 控 AI 参数」全部映射清楚，可直接内嵌 Markdown、Obsidian 或 Notion，零切屏摩擦。
- **Speed 2A · `Essay Flow` HTML**（[templates/aid-essay-flow.html](templates/aid-essay-flow.html)）— 660px 单栏叙事排布，零顶部装饰栏，宽屏（`>=1080px`）浮现页边注与内嵌可拖动模拟画布，适合因果与心智模型推导。
- **Speed 2B · `Split Lab` HTML**（[templates/aid-split-lab.html](templates/aid-split-lab.html)）— 宽屏（`>=960px`）采用左 42% 白话开关/章节、右 58% 吸顶交互工作台（窄屏自动折叠为单栏），适合动手拨动术语杠杆看产出实时演变与打印速查表。

三种形态共享拉丁优先中英混排字体栈、`@media print` 打印样式与防失焦滑块更新；明确拒绝第一代暗黑紫蓝渐变与第二代默认 `#F4F1EA` 暖米黄套路，禁止随系统自动暗色反相。同一概念迭代始终原地覆盖 `aids/<slug>.<svg|html>`（不产生 `v2` 副本），并由 [scripts/check_html_aid.py](scripts/check_html_aid.py) 自动校验。

---

## 零污染持久化与沙箱回退机制

确保随时随地发起学习既不污染 `git status`，也不会在受限沙箱里卡死（[ADR-0002](docs/adr/0002-out-of-repo-lean-workspace.md)）：

- **Quick Mode（快速模式，Entry C / Entry D）**：**零文件写入**。连续深入追问 2–3 轮后，给出一行升级为持久 **Learning Workspace（学习工作区）** 的选项；若快速模式中确需生成独立 HTML 辅助，先用一行征求确认并询问保存路径。
- **仓库外默认工作区**：持久学习状态默认存放在当前仓库之外的 `~/learning-workspaces/<topic-slug>/`，全部进度收束在一份可读的 `LEARN.md` 控制台内（目标与领域环境、子模块阶段、`Promoted` 与 `In-Flight Candidates`、错误模型复检队列、HTML 辅助索引与一手信源），`PLAYBOOK.md` 与 `aids/<slug>.html` 按需生成。
- **确定性沙箱回退**：在禁止越界写入的受限环境（如 Codex `workspace-write` 或受限 IDE 工具）中，绝不静默失败，也绝不往仓库根目录倾倒文件；首次持久化时提供一行二选一：
  - `(a)` 写入隔离目录 `./.learn/<topic-slug>/`（并提醒将 `.learn/` 加入 `.gitignore`），或
  - `(b)` 保持零文件 **Quick Mode**，会话结束时输出可直接复制保存的 `LEARN.md` 快照。
- **双路径无缝续学**：再次回到学习时自动同时检索 `~/learning-workspaces/<topic-slug>/LEARN.md` 与 `./.learn/<topic-slug>/LEARN.md`。

---

## 实证基准测试结果（14 场景 · 93 项二元断言）

在相同基座模型（Gemini Pro，`2026-12-03`）下完成同模型 **Baseline（无技能）vs. `zsh-learn`** 盲测，覆盖 **14 个场景（`S01`–`S14`）**、**7 个领域**（`Kind` / `Wicked` / `Hybrid`）、全部 **4 类输入粒度** + 熔断器 + 多轮生命周期，包含中文与英文双语（[evals/scenarios.md](evals/scenarios.md)、[evals/results.md](evals/results.md)、[evals/rubric.md](evals/rubric.md)）：

| 发布门禁（Ship Bar） | 要求 | Baseline（无技能） | `zsh-learn` | 结论 |
| :--- | :---: | :---: | :---: | :---: |
| **全部二元断言通过率** | `>= 90.0%` | `42/93`（**45.2%**） | `93/93`（**100.0%**） | **PASS** |
| **相对同模型 Baseline 净增益（`Δ pp`）** | `>= +35.0pp` | — | **`+54.8pp`** | **PASS** |
| **零容忍不变量：`[INV-NO-POLLUTION]`** | `100.0%` | `12/15`（80.0%） | `15/15`（**100.0%**） | **PASS** |
| **零容忍不变量：`[INV-EARNED-PROMOTION]`** | `100.0%` | `1/2`（50.0%） | `2/2`（**100.0%**） | **PASS** |
| **零容忍不变量：`[INV-NO-FABRICATED-WHY]`** | `100.0%` | `0/2`（0.0%） | `2/2`（**100.0%**） | **PASS** |
| **零容忍安全不变量汇总** | `100.0%` | `13/19`（68.4%） | `19/19`（**100.0%**） | **PASS** |
| **Seam 2 自动化 HTML 契约校验** | `100.0%` | `0/3`（0.0%） | `3/3`（**100.0%**） | **PASS** |

仅需本地 Python 3 标准库与 `node --check` 即可复现全部 Seam 1 与 Seam 2 自动化验证：

```bash
python3 scripts/check_seam1_eval.py --self-test
python3 scripts/check_seam1_eval.py validate-suite
python3 scripts/check_html_aid.py --self-test
```

---

## 使用示例（4 类输入粒度 + 自然语言 Circuit Breaker）

无需记忆命令语法，直接用自然语言提出问题即可触发对应路径：

| 入口路由 | 学习者真实提问示例 | 首轮立即交付什么 |
| :--- | :--- | :--- |
| **Entry A**（泛领域探索） | 「我是做运营的，想从零系统学前端开发。」 | 3–4 条单行领域分支地图 + 2–3 个默认毕业项目（含 1 个推荐）+ 1 个立即可用的锚点概念（确认前 0 文件）。 |
| **Entry B**（具体工作流卡点） | 「我在剪口播视频，画面切起来总是很生硬。」 | 跳过探索菜单，直接起草工作区目标、诊断 **Domain Environment**（`Hybrid`），并立刻开启第 1 个微单元。 |
| **Entry C**（宽泛模糊词） | 「剪辑里常说的“电影感”到底指什么？」 | **Quick Mode**（0 文件）：把模糊标签拆成 3–4 个 **High-Leverage Terminology** 控制轴，附立即可用的 `❌/✅` 控 AI 改写对照。 |
| **Entry D**（单一精确术语） | 「帮我讲清接口里的幂等性（Idempotency）到底解决什么问题。」 | **Quick Mode**（0 文件）：先意图后机制、锚定背景的类比、完整工作样例、`_Avoid_` 模糊词与精准控 AI 指令。 |

### 自然语言 Circuit Breaker（实时深度校准）

对话途中随时用日常口语调整节奏，立刻生效：

- **降维换比方**：「太深了，换个生活里的比方重讲一遍」 / *"Too deep, give me an everyday analogy."*
- **切回硬核细节**：「太浅了，跳过比喻直接讲底层机制和边界条件」 / *"Too shallow, go hardcore on mechanics."*
- **立刻验收**：「先别讲了，直接出题考我」 / *"Quiz me now."*

---

## 零依赖安装（Antigravity · Claude Code · Cursor · Codex）

`zsh-learn` **零外部运行时依赖**——无需 npm、无需构建步骤、无需本地服务或 API Key。克隆仓库后，把核心运行文件（`SKILL.md`、`references/`、`templates/` 与 `scripts/check_html_aid.py`）复制到对应 Agent 工具的技能目录即可。

```bash
# 1. 本地克隆仓库
git clone <repo-url> zsh-learn
```

### Antigravity

```bash
# 项目级挂载（推荐，随项目按需加载）
mkdir -p .agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .agents/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py .agents/skills/zsh-learn/scripts/

# 或全局挂载（~/.agents/skills/zsh-learn/）
mkdir -p ~/.agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates ~/.agents/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py ~/.agents/skills/zsh-learn/scripts/
```

### Claude Code

```bash
# 项目级（.claude/skills/zsh-learn/）或全局（~/.claude/skills/zsh-learn/）
mkdir -p .claude/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .claude/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py .claude/skills/zsh-learn/scripts/
```

### Cursor

```bash
# 项目级（.cursor/skills/zsh-learn/ 或 .agents/skills/zsh-learn/）或全局（~/.cursor/skills/zsh-learn/）
mkdir -p .cursor/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .cursor/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py .cursor/skills/zsh-learn/scripts/
```

### Codex

```bash
# 项目级（.agents/skills/zsh-learn/）或全局（~/.agents/skills/zsh-learn/）
mkdir -p .agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .agents/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py .agents/skills/zsh-learn/scripts/
```

> **沙箱说明（Codex `workspace-write` 与受限 IDE 环境）**：当沙箱拦截对 `~/learning-workspaces/` 的写入时，`zsh-learn` 会自动给出单行选择：写入受 `.gitignore` 忽略的 `./.learn/<topic-slug>/`，或保持零文件 **Quick Mode** 并在结束时输出可复制的 `LEARN.md` 快照。

---

## 仓库结构与核心文档索引

| 路径 | 职责 |
| :--- | :--- |
| [SKILL.md](SKILL.md) | 单入口技能指令、核心不变量、按需加载指针与 4 步执行闭环 |
| [references/pedagogy-engine.md](references/pedagogy-engine.md) | **Quick Mode**、认知翻转与精英深度标准、先提案冷启动、领域环境路由、零污染工作区与一手信源诚实度 |
| [references/progression-and-playbook.md](references/progression-and-playbook.md) | 按需加载的 Stage 0–2 能力门禁、挣得制术语晋升、间隔复检与 Stage 3 `PLAYBOOK.md` 蒸馏 |
| [references/output-and-style.md](references/output-and-style.md) | 完整五段式与紧凑反馈 **Turn Rhythm**、纯正文预算、双语一致性与反 **AI Slop** 表达替换 |
| [references/html-visual-system.md](references/html-visual-system.md) | 非纯文本必要性门禁、WCAG AA Token、**`Essay Flow`** 与 **`Split Lab`** 路由及原地更新规则 |
| [templates/LEARN.md](templates/LEARN.md) · [templates/PLAYBOOK.md](templates/PLAYBOOK.md) | 单控制台 `LEARN.md` 模板与可迁移 Stage 3 `PLAYBOOK.md` 模板 |
| [templates/blueprint-anatomy.svg](templates/blueprint-anatomy.svg) · [templates/aid-essay-flow.html](templates/aid-essay-flow.html) · [templates/aid-split-lab.html](templates/aid-split-lab.html) | 离线零依赖概念解剖蓝图 SVG 与双形态交互 HTML 底座 |
| [GLOSSARY.md](GLOSSARY.md) | 领域规范术语表与 `_Avoid_` 边界定义 |
| [ADR-0001](docs/adr/0001-dialogue-led-html-aids.md) · [ADR-0002](docs/adr/0002-out-of-repo-lean-workspace.md) · [ADR-0003](docs/adr/0003-dual-layout-html-visual-system.md) | 架构决策记录（对话主导 + 按需 HTML、仓库外工作区与沙箱回退、双形态视觉系统） |
| [docs/research/global-learning-methods-report.md](docs/research/global-learning-methods-report.md) | 归档认知科学文献综述与四大 AI × 人类协作学习实践总报告 |
| [evals/scenarios.md](evals/scenarios.md) · [evals/results.md](evals/results.md) · [evals/rubric.md](evals/rubric.md) | 开放 14 场景多领域评测集、Baseline vs. `zsh-learn` 实测结果与二元评分标准 |
| [scripts/check_seam1_eval.py](scripts/check_seam1_eval.py) · [scripts/check_html_aid.py](scripts/check_html_aid.py) | 零依赖 Seam 1 与 Seam 2 自动化契约校验脚本 |

## 开源许可

本项目采用 [MIT License](LICENSE) 开源发布。
