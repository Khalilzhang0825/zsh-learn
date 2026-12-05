# zsh-learn

[English](README.md) · 简体中文

一个零依赖、遵循开放标准的单入口 Agent Skill，把任何陌生概念、领域、工作流卡点或看不懂的代码，打通为 **学习理解 → 知识蒸馏 → 知识库沉淀（Learn → Distill → Knowledge Base Filing）** 端到端闭环——覆盖规则明确的技术域（`Kind`）、依赖判断与审美的开放域（`Wicked`）及复合域（`Hybrid`），带学习者达到 **Competent Practitioner（胜任从业者）** 水平，并把高密度 **Knowledge Asset（知识资产）** 无损沉淀到本地 Markdown 目录、Obsidian 库或飞书知识库。

指令层以精炼英文编写（[SKILL.md](SKILL.md)）以保障跨模型执行稳定性；所有教学对话、交互 HTML 学习页、工作区状态、控制面提示与蒸馏 **Knowledge Asset** 均严格以学习者母语输出，杜绝中英模板串味。

---

## 为什么做 `zsh-learn`

现有的 AI 教学工具与学习工作流往往在五个环节反复失灵：

1. **浮于表面的花哨包装，或令人劝退的术语轰炸**：要么把浅层摘要套进花哨卡片制造“看懂了”的错觉，要么直接倾倒教科书行话压垮新手工作记忆。
2. **零首轮价值的盘问疲劳**：新手刚进陌生领域，连具体场景都说不清，很多 AI 导师却先连问三轮“你的目标是什么、交付物是什么”，迟迟不给任何实质启发。
3. **学完仍无法精准驾驭 AI**：AI 时代，模型决定产出下限，人脑中真正内化的 **High-Leverage Terminology** 决定上限。被动罗列名词从不会教会你把模糊形容词改写为精确控制指令。
4. **知识孤岛 vs. 知识库垃圾场**：高价值心智模型与 60→90 实战深坑要么困在聊天记录里用完就忘，要么被粗暴自动导出成冗长的新手比喻污染个人知识库。
5. **仓库污染与云端写入风险**：状态化工具把 Markdown 文件散落进生产 Git 仓库；而粗糙的云端写入则可能覆盖飞书文档里的画板/手动批注，或把本机路径、私有仓库名泄漏到公网公开空间。

---

## AI × 人类双向协作学习飞轮

基于现代认知科学实证与四大实践内核（详见[调研总报告](docs/research/global-learning-methods-report.md)），`zsh-learn` 将四段人机协同飞轮与主动 **Convergence Capture（收敛沉淀）** 融为一个单入口技能：

```text
认知阻抗匹配（ELI5）
  └─► 状态化技能内化（teach）
        └─► 高杠杆精准撬动 AI（Articulate）
              └─► 隐性品味反向蒸馏（learn-taste）
                    └─► 主动收敛沉淀（Convergence Capture）→ Knowledge Sink
```

| 飞轮环节 | `zsh-learn` 的核心工程机制 |
| :--- | :--- |
| **1. 认知降噪桥接（`ELI5`）** | **Propose-First Onboarding（先提案冷启动）**在首轮零盘问直出价值；Stage 0–1 坚持“先意图后机制”，锚定学习者既有背景打比方，慷慨给出完整工作样例，不拿故弄玄虚的反问拖延理解。 |
| **2. 状态化技能内化（`teach`）** | 先诊断 **Domain Environment（领域环境）**：`Kind` 走工作样例与隔离排错；审美/内容类 `Wicked` 走正反案例对比与 **AI Slop** 改写；投资/架构等非审美 `Wicked` 走 2–3 个跨案例结构对照与事前验尸（Pre-mortem）。各子模块按 **Observable Competency Gate（可观测能力门禁）** 推进 Stage `0→3`，进入 Stage 2–3 主动撤除新手脚手架防范专业逆转效应，执行 **Brain-First Check（先脑后 AI 检验）**（连续卡壳 2 次立即回退样例示范），并对纠偏过的错误心智模型执行拉取式间隔复检。 |
| **3. 高杠杆精准撬动（`Articulate`）** | 严守“用过才晋升”的 **Term Promotion（术语晋升）**：新概念先进入 `In-Flight Candidates`（上限 3–5 项），唯有在你闭卷讲清或用于改写/审校后才晋升，并强制绑定它所取代的 `_Avoid_` 模糊词与 `❌/✅` 控 AI 指令。写入知识库的参考术语（`reference` vs. `verified`）绝不绕过挣得制晋升。 |
| **4. 隐性品味蒸馏（`learn-taste`）** | Stage 3 围绕真实作品审计毕业，仅从实际修改、否决与确认权衡中蒸馏出可复用的 **Class（类级别）** `PLAYBOOK.md`，优先写机械可查的红线检查项；未明说的理由一律标注 `*inferred*` 并暂停等待确认（**绝不编造 Why**），诚实将长期 **Wisdom** 交棒给真实人类从业者社区——并将定稿 `PLAYBOOK.md`（`asset_type: playbook`）通过同一套 **Sink Adapter** 沉淀入库。 |

每一轮对话严格遵循 **Turn Rhythm（对话节律）**（标准教学用完整五段式，短评与纠偏用紧凑反馈节律），遵守纯正文长度预算与从业者口吻（[references/output-and-style.md](references/output-and-style.md)），并允许四类有界 **Control-Plane Prompts（控制面提示）**（`ADR-0005`）：首次 `Sink Binding`（≤4 行）、HTML 极简交付（2–3 行）、远端可见性 Dry-Run 预览（3–5 行）与按需云端配置清单。

---

## HTML 优先的一体化学习页（顶部概览 SVG + 白话讲解 + 交互工作台）

直接问 AI 往往只会吐出一大段聊完就忘的文字墙。`zsh-learn` 默认直接为你生成**一份完整的离线单文件 HTML 学习页**（存于项目仓库外，聊天区**严格控制在 2–3 行内**：可点击本地链接 + 可选首点提示 + 1 行入库提示，不做冗长文字复述，见 [ADR-0004](docs/adr/0004-html-first-unified-learning-page.md)、[ADR-0003](docs/adr/0003-dual-layout-html-visual-system.md)）：

1. **顶部内嵌概念概览 SVG（`data-role="overview-svg"`）：** 打开页面第一眼用 5 秒鸟瞰全局骨架与因果结构（由 Seam 2 自动化强制校验）。
2. **先讲人话 + 生活类比：** 零生词破冰，先用日常场景把底层原理讲透，再渐进引入专业概念。
3. **白话优先的动手交互工作台：** 控件按钮一律使用大白话动作（中文术语轻挂下方），按认知形态自动路由至 **`Split Lab`**（[templates/aid-split-lab.html](templates/aid-split-lab.html)，宽屏左 42% 完整导读、右 58% 吸顶交互台）或 **`Essay Flow`**（[templates/aid-essay-flow.html](templates/aid-essay-flow.html)，660px 单栏叙事 + 宽屏页边注）。
4. **懂行级完整篇幅 + 中文母语术语词典：** 完整覆盖底层机制、60→90 实战深坑、系统级行业视野、10 秒验货清单，以及可打印的纯中文专业术语与控 AI 句式表（仅在用户明确要求英文术语或字面代码标识符时附带英文）。

两种形态共享纸白浅色优先、WCAG AA（`>=4.6:1`）Okabe-Ito 视觉 Token、`@media print` 打印样式与防失焦滑块，拒绝第一代暗黑紫蓝渐变与第二代 `#F4F1EA` 暖米黄套路，并由 [scripts/check_html_aid.py](scripts/check_html_aid.py) 自动校验。

---

## 两层分离架构：`Learning Workspace` vs. `Knowledge Sink`

`zsh-learn` 将“活跃学习工作台”与“长期个人知识库”物理隔离（[ADR-0002](docs/adr/0002-out-of-repo-lean-workspace.md)、[ADR-0005](docs/adr/0005-knowledge-sink-adapters-and-convergence-capture.md)）：

```text
第一层 — Learning Workspace（本地活跃学习台）
  ~/learning-workspaces/<topic-slug>/
  ├── <concept-slug>.html          # 离线单文件交互 HTML 学习页（原地更新，零 -v2 重复）
  ├── .draft-<concept-slug>.md     # 静默收敛草稿（private 模式抑制；入库后自动清理）
  ├── LEARN.md                     # 单文件进度控制台（多轮学习工作区）
  └── PLAYBOOK.md                  # Stage 3 毕业工艺规则手册

            │  Convergence Capture（学完收尾、追问纠偏完成、显式「入库」、
            │  Stage 3 毕业，或跨会话双路径 Lazy Catch-Up）
            ▼
   平台无关 Knowledge Asset（concept | playbook）
   + 内置轻量技术向去 AI 味处理（+ 可选锁定概念笔记档位的 sepia-write）
   + 离线 Seam 3A 门禁校验（scripts/check_knowledge_asset.py）
            │
            ▼
第二层 — Knowledge Sink（可插拔下游知识库）
  ├── local-markdown（零配置默认本地知识库：~/zsh-learn-kb/）
  ├── obsidian      （现有 Obsidian 库：YAML 属性保留 + tags 并集 + [[wikilinks]]）
  └── feishu        （飞书知识库：用户授权 lark-cli --as user）
```

### 三态文件路由与隐私防线
- **状态 1 — 显式纯文本 / `Quick Mode`（严格 0 文件）：** 当你明确要求仅在聊天中简答、触发快捷 **Circuit Breaker** 或选择纯文本沙箱模式时，**严格写入 0 个文件**（不生成 `.html`、不建 `.draft-*.md`、不建 `LEARN.md`，除非显式要求保存否则不自动入库）。
- **状态 2 — HTML 优先单概念会话（默认）：** 写入 `<concept-slug>.html` 并在同目录维护一份静默 `.draft-<concept-slug>.md`，支持**跨会话双路径 Lazy Catch-Up**（即使看完网页直接关掉对话，下次回到该主题时自动扫描 `~/learning-workspaces/<topic-slug>/` 与 `./.learn/<topic-slug>/` 并用 1 行提醒沉淀未入库草稿）。
- **状态 3 — 持久 `Learning Workspace`：** 维护 `LEARN.md`、`<concept-slug>.html`、静默 `.draft-*.md` 与 Stage 3 `PLAYBOOK.md`（定稿后同样经由 **Sink Adapter** 沉淀入库）。
- **单次会话隐私排除（`private`）：** 在公司私有代码库学习时说「这次不入库」/ `private`，技能同时抑制知识库写入与静默 `.draft-*.md` 创建，确保敏感上下文不留存本地草稿。
- **确定性沙箱回退：** 在禁止越界写入的受限沙箱（如 Codex `workspace-write`）中，先只读探测 `~/.config/zsh-learn/config.json`，绝不向仓库根目录倾倒文件，提供一行二选一：隔离目录 `./.learn/<topic-slug>/`（附 `.gitignore` 提醒）或零文件 **Quick Mode**。

---

## 首次 `Sink Binding`、本地/Obsidian 零配置与飞书 `lark-cli` 接入

### 1. 一次性非阻塞 `Sink Binding`
首次运行且本机不存在 `~/.config/zsh-learn/config.json`（及 `./.learn/config.json`）时，仅输出一条 ≤4 行的轻量选择提示：
1. **飞书知识库**（`lark-cli`）；
2. **Obsidian / 本地 Markdown 目录**（直接发路径）；
3. **跳过**，默认使用零配置本地知识库 `~/zsh-learn-kb/`。

回复后立即持久化配置到活跃仓库外，并在**同一轮无缝恢复生成你原本想学的学习页**；如果你直接忽略提示继续追问技术问题，则静默绑定默认 `~/zsh-learn-kb/` 并立刻作答，**绝不二次追问**。此后所有会话直接回归零盘问的 **Propose-First Onboarding**。随时可用自然语言重绑（「切换知识库」「换到 Obsidian」「改用飞书」）。

### 2. 零配置本地 Markdown 与 Obsidian（`[INV-NON-DESTRUCTIVE-MERGE]`）
使用 `local-markdown` 或 `obsidian` 无需任何 API Key、插件或权限配置（[references/sink-local-markdown.md](references/sink-local-markdown.md)）：
- **本地直写 + 1 行回执：** 收敛沉淀时直接无损写入并清理 `.draft-*.md`，无需多轮确认。
- **目标目录树优先去重：** 优先基于目标目录结构与 YAML `(topic_slug, concept_slug)` / `asset_id` 匹配现有笔记（`~/.config/zsh-learn/sink-ledger.json` 仅作可选加速缓存），换机器或清缓存也绝不产生 `-v2` 重复文件。
- **受控边界无损合并：** 更新已有笔记前先完整读取原文，原样保留所有非托管用户 YAML 属性（`aliases`、`cssclasses`、`rating` 等），对 `tags` 做并集合并，仅更新 `<!-- zsh-learn:begin -->` … `<!-- zsh-learn:end -->` 区间内容，边界外手写段落逐字不变（由 `--previous` 校验），并可选更新导航索引（Obsidian 模式下使用 `[[wikilinks]]`）。

### 3. 飞书知识库（`lark-cli`）与用户侧前置配置说明
`zsh-learn` 绝不代建租户、绝不在 `config.json` 存任何凭证、绝不修改飞书权限（[references/sink-feishu-lark-cli.md](references/sink-feishu-lark-cli.md)）。用户侧前置条件：
1. **免费企业版租户：** 飞书开放平台会拦截个人消费版账号调用 `lark-cli` 知识库接口（`21001` 报错），需先在飞书创建免费个人/团队企业版租户。
2. **安装并登录 `lark-cli`（`--as user`）：** 在自有租户内创建内部应用并开通用户授权 Wiki / Docs 权限（`wiki:wiki:readonly`、`wiki:wiki`、`docx:document:readonly`、`docx:document`），执行 `lark-cli auth login`。`~/.config/zsh-learn/config.json` 仅存非敏感结构 ID（`space_id`、`parent_node_token`、可选只读 `kb_spec_path`、`style_skill`），任何密钥/Token 会被严格拦截（`config_has_secret`）。
3. **空间 + 个人知识库（`my_library`）只读探测：** 按需运行 `python3 scripts/sink_preflight.py --sink feishu --json`，同时发现常规空间与个人知识库 `my_library`，并报告 `open_sharing` 可见性（`open` / `closed` / `unknown`）。
4. **云端安全硬护栏：**
   - **`[INV-NO-PUBLIC-LEAK]`：** 云端资产强制剥离 `source_ref` 与全部本机路径（`--target cloud` 校验）；每次远端写入前强制暂停，输出 **3–5 行含可见性提醒的 Dry-Run 预览**（当 `open_sharing` 为 `open` 或 `unknown` 时显式警告公网公开风险，提醒检查私有代码与内部仓库名），等待 1 轮显式确认后再执行。
   - **`[INV-NON-DESTRUCTIVE-MERGE]`：** 严禁执行 `docs +update --command overwrite`，严禁覆盖含 `<sub-page-list/>` 的目录容器页；更新叶子页前先 `docs +fetch --detail full`，仅用局部块操作（`append`、`block_insert_after` 或严格限定的文本 `block_replace`）保护 `<whiteboard>`、`<img>`、`<cite>`、`<sheet>`、`<synced_reference>` 与手写内容；经 stdin/inline `--content` 传参，校验 `"ok": true` 并执行写后 `docs +fetch` 读回校验。
   - **本地暂存回退与待同步推送（Pending-Sync Flush）：** 当飞书暂未就绪（`cli_missing`、`auth_expired`、`blocked_21001`、`sandbox_no_network`）时，自动回退到本地 `~/zsh-learn-kb/` 并标记 `target_sink: feishu` + `sync_status: pending`。飞书就绪后回复「同步待入库笔记」，自动剥离本机路径并重跑 `--target cloud` 校验、展示含可见性提醒的 Dry-Run 预览、无损写入飞书，并原地把本地文件头更新为 `sync_status: synced` + `remote_node_token`。

### 4. 内置技术向去 AI 味与可选 `sepia-write` 协同
每篇 **Knowledge Asset** 均默认经过轻量技术向去 AI 味处理，剔除新手比喻、聊天寒暄与空洞套话（[references/knowledge-capture.md](references/knowledge-capture.md) §2）。若本机已安装 `sepia-write` 并在 `config.json` 配置 `"style_skill": "sepia-write"`，`zsh-learn` 会自动协同润色，但**强制锁定技术/概念笔记档位**：
- 严禁切换为叙事/随笔/故事感档位；
- 严禁捏造个人经历、压测数据或未表达的决策理由（`[INV-NO-FABRICATED-WHY]`）；
- 完整保留 YAML Frontmatter、受控合并边界、四大必选章节与 `reference` / `verified` 标签（润色后再次通过 Seam 3A 校验）。

---

## 实证基准测试结果与三道离线测试缝

在相同基座模型（Gemini Pro，`2026-12-03`）下，**14 个历史实测基线场景（`S01`–`S14`，`93` 项二元断言）** 全部通过正式发布门禁；本次新增的 **6 个知识库沉淀与收敛捕获场景（`S15`–`S20`，`39` 项断言）** 将 Seam 1 评测集扩展至 **20 个场景（`132` 项断言）**，在结果报告中诚实标记为“待在线实测（Pending live run）”，同时由 Seam 1 套件校验与 Seam 3 离线契约测试提供确定性保障（[evals/scenarios.md](evals/scenarios.md)、[evals/results.md](evals/results.md)、[evals/rubric.md](evals/rubric.md)）：

| 发布门禁（`S01`–`S14` 历史实测基线） | 要求 | Baseline（无技能） | `zsh-learn` | 结论 |
| :--- | :---: | :---: | :---: | :---: |
| **全部二元断言通过率** | `>= 90.0%` | `42/93`（**45.2%**） | `93/93`（**100.0%**） | **PASS** |
| **相对同模型 Baseline 净增益（`Δ pp`）** | `>= +35.0pp` | — | **`+54.8pp`** | **PASS** |
| **零容忍安全不变量汇总** | `100.0%` | `13/19`（68.4%） | `19/19`（**100.0%**） | **PASS** |
| **Seam 2 自动化 HTML 契约校验** | `100.0%` | `0/3`（0.0%） | `3/3`（**100.0%**） | **PASS** |

仅需本地 Python 3.9+ 标准库与 `node --check` 即可 100% 离线复现全部 **Seam 1、Seam 2、Seam 3A 与 Seam 3B** 自动化校验（零云端凭证、零付费 API 调用）：

```bash
# Seam 1 — 行为评测脚本自测 + 全量 20 场景套件与防残留路径校验
python3 scripts/check_seam1_eval.py --self-test
python3 scripts/check_seam1_eval.py validate-suite

# Seam 2 — 单文件 HTML 契约校验（顶部概览 SVG、双模板与反例回归）
python3 scripts/check_html_aid.py --self-test

# Seam 3A — Knowledge Asset 质量、云端路径防泄漏与无损合并校验
python3 scripts/check_knowledge_asset.py --self-test

# Seam 3B — 只读 Sink Preflight、配置防密钥校验与 Mock 飞书 lark-cli 测试
python3 scripts/sink_preflight.py --self-test
```

---

## 使用示例（4 类输入粒度 + 沉淀指令 + 自然语言 Circuit Breaker）

无需记忆命令语法，直接用自然语言提出问题即可触发对应路径：

| 入口 / 意图 | 学习者真实提问示例 | `zsh-learn` 的交付动作 |
| :--- | :--- | :--- |
| **Entry A**（泛领域探索） | 「我是做运营的，想从零系统学前端开发。」 | 3–4 条单行领域分支地图 + 2–3 个默认毕业项目（含 1 个推荐）+ 1 个立即可用的锚点概念（未绑定知识库时先给 1 次 ≤4 行绑定选择）。 |
| **Entry B**（具体工作流卡点） | 「我在剪口播视频，画面切起来总是很生硬。」 | 跳过探索菜单，诊断 **Domain Environment**（`Hybrid`），直接生成对应交互 HTML 学习页（`Split Lab` / `Essay Flow`）。 |
| **Entry C / D**（模糊或精确概念） | 「帮我讲透接口里的幂等性（Idempotency）和重试边界。」 | 直接生成完整离线单文件 HTML 学习页（概览 SVG + 交互工作台 + 深坑表），聊天区 2–3 行交付链接与 1 行入库提示。 |
| **显式纯文本 `Quick Mode`** | 「别生成网页也别建文件，就在聊天里快问快答讲清楚连接池上限。」 | 严格写入 **0 文件**（无 HTML、无 `.draft`、无自动入库），按 **Turn Rhythm** 直接作答。 |
| **沉淀 / 切换 / 私密 / 同步** | 「入库」·「切换知识库到 Obsidian」·「这次不入库」·「同步待入库笔记」 | 无损沉淀到目标知识库、安全切换配置、抑制草稿与入库，或把本地 `pending` 笔记清洗校验后同步到飞书。 |

### 自然语言 Circuit Breaker（实时深度校准）

对话途中随时用日常口语调整节奏，立刻生效：

- **降维换比方**：「太深了，换个生活里的比方重讲一遍」 / *"Too deep, give me an everyday analogy."*
- **切回硬核细节**：「太浅了，跳过比喻直接讲底层机制和边界条件」 / *"Too shallow, go hardcore on mechanics."*
- **立刻验收**：「先别讲了，直接出题考我」 / *"Quiz me now."*

---

## 零依赖安装（Antigravity · Claude Code · Cursor · Codex）

`zsh-learn` **零外部运行时依赖**——无需 npm、无需构建步骤、无需本地服务或 API Key。克隆仓库后，把核心运行文件（`SKILL.md`、`references/`、`templates/` 以及三个运行时校验脚本 `check_html_aid.py`、`check_knowledge_asset.py`、`sink_preflight.py`）复制到对应 Agent 工具的技能目录即可。

```bash
# 1. 本地克隆仓库
git clone https://github.com/Khalilzhang0825/zsh-learn.git
```

### Antigravity

```bash
# 项目级挂载（推荐，随项目按需加载）
mkdir -p .agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .agents/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .agents/skills/zsh-learn/scripts/

# 或全局挂载（~/.agents/skills/zsh-learn/）
mkdir -p ~/.agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates ~/.agents/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py ~/.agents/skills/zsh-learn/scripts/
```

### Claude Code

```bash
# 项目级（.claude/skills/zsh-learn/）或全局（~/.claude/skills/zsh-learn/）
mkdir -p .claude/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .claude/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .claude/skills/zsh-learn/scripts/
```

### Cursor

```bash
# 项目级（.cursor/skills/zsh-learn/ 或 .agents/skills/zsh-learn/）或全局（~/.cursor/skills/zsh-learn/）
mkdir -p .cursor/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .cursor/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .cursor/skills/zsh-learn/scripts/
```

### Codex

```bash
# 项目级（.agents/skills/zsh-learn/）或全局（~/.agents/skills/zsh-learn/）
mkdir -p .agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references zsh-learn/templates .agents/skills/zsh-learn/
cp zsh-learn/scripts/check_html_aid.py zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .agents/skills/zsh-learn/scripts/
```

> **沙箱说明（Codex `workspace-write` 与受限 IDE 环境）**：`zsh-learn` 始终优先只读探测 `~/.config/zsh-learn/config.json`。当沙箱拦截对工作区外的写入时，会自动给出单行选择：写入受 `.gitignore` 忽略的 `./.learn/<topic-slug>/`，或保持零文件 **Quick Mode** 并在结束时输出可复制的 `LEARN.md` 快照。

---

## 仓库结构与核心文档索引

| 路径 | 职责 |
| :--- | :--- |
| [SKILL.md](SKILL.md) | 单入口技能指令（`<= 220` 行）、核心不变量、按需加载指针与 5 步执行闭环（Step 0–4） |
| [references/pedagogy-engine.md](references/pedagogy-engine.md) | 显式纯文本 **Quick Mode**、先提案冷启动、领域环境路由、零污染工作区与一手信源诚实度 |
| [references/progression-and-playbook.md](references/progression-and-playbook.md) | 按需加载的 Stage 0–2 能力门禁、挣得制术语晋升、间隔复检与 Stage 3 `PLAYBOOK.md` 蒸馏及入库路由 |
| [references/output-and-style.md](references/output-and-style.md) | 完整五段式与紧凑反馈 **Turn Rhythm**、有界控制面提示、纯正文预算、双语一致性与反 **AI Slop** 替换 |
| [references/html-visual-system.md](references/html-visual-system.md) | 强制顶部概览 SVG、WCAG AA Token、**`Essay Flow`** 与 **`Split Lab`** 路由及 `<concept-slug>.html` 原地更新规则 |
| [references/knowledge-capture.md](references/knowledge-capture.md) | 首次 **Sink Binding** 状态机、三态文件路由、**Convergence Capture** + 双路径 Lazy Catch-Up、规范 **Knowledge Asset** 协议、去 AI 味 pass、`sepia-write` 技术档锁定与 Pending-Sync Flush |
| [references/sink-local-markdown.md](references/sink-local-markdown.md) | 零配置 `local-markdown`（`~/zsh-learn-kb/`）与 `obsidian` 适配器：目标树去重、受控边界 `[INV-NON-DESTRUCTIVE-MERGE]` 与可选 MOC 更新 |
| [references/sink-feishu-lark-cli.md](references/sink-feishu-lark-cli.md) | 飞书 `lark-cli --as user` 适配器：空间 + `my_library` 发现、可见性 Dry-Run（`[INV-NO-PUBLIC-LEAK]`）、无损 `docx` 局部更新、用户侧配置清单与 Pending-Sync Flush |
| [templates/LEARN.md](templates/LEARN.md) · [templates/PLAYBOOK.md](templates/PLAYBOOK.md) | 单控制台 `LEARN.md` 模板与可迁移 Stage 3 `PLAYBOOK.md` 模板 |
| [templates/blueprint-anatomy.svg](templates/blueprint-anatomy.svg) · [templates/aid-essay-flow.html](templates/aid-essay-flow.html) · [templates/aid-split-lab.html](templates/aid-split-lab.html) | 离线零依赖概念解剖蓝图 SVG 与双形态交互 HTML 底座 |
| [GLOSSARY.md](GLOSSARY.md) | 领域规范术语表与 `_Avoid_` 边界定义 |
| [ADR-0001](docs/adr/0001-dialogue-led-html-aids.md) · [ADR-0002](docs/adr/0002-out-of-repo-lean-workspace.md) · [ADR-0003](docs/adr/0003-dual-layout-html-visual-system.md) · [ADR-0004](docs/adr/0004-html-first-unified-learning-page.md) · [ADR-0005](docs/adr/0005-knowledge-sink-adapters-and-convergence-capture.md) | 架构决策记录（仓库外工作区、双形态视觉系统、HTML 优先一体化学习页、知识库沉淀适配器与收敛捕获） |
| [docs/research/global-learning-methods-report.md](docs/research/global-learning-methods-report.md) | 归档认知科学文献综述与四大 AI × 人类协作学习实践总报告 |
| [evals/scenarios.md](evals/scenarios.md) · [evals/results.md](evals/results.md) · [evals/rubric.md](evals/rubric.md) | 开放 20 场景多领域评测集（`S01`–`S14` 历史实测 + `S15`–`S20` 待在线实测）与五项零容忍二元评分标准 |
| [scripts/check_seam1_eval.py](scripts/check_seam1_eval.py) · [scripts/check_html_aid.py](scripts/check_html_aid.py) · [scripts/check_knowledge_asset.py](scripts/check_knowledge_asset.py) · [scripts/sink_preflight.py](scripts/sink_preflight.py) | 零依赖 Seam 1、Seam 2、Seam 3A 与 Seam 3B 离线自动化契约校验脚本 |

## 开源许可

本项目采用 [MIT License](LICENSE) 开源发布。
