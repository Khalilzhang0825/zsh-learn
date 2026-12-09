# zsh-learn

[English](README.md) · 简体中文

一个零依赖、遵循开放标准的单入口 Agent Skill，把任何日常好奇、健康实操、工作排障、工程原理或工艺决策问题，转化为轻量、由好奇心驱动的 **Visual Thread（视觉对话流）**——借助宿主 Agent 内置生图模型（零外部 API Key）直接在对话中生成**一张聚焦的 `Visual Plate`（视觉图板）**，配合精炼的 **Dual-Track Learning（双轨教学）**，日常学习全程**严格零本地状态文件、零仓库污染**，并在理解收敛时把图文并茂的 **Knowledge Asset（知识资产）** 无损沉淀到本地 Markdown 目录、Obsidian 库或飞书知识库。

指令层以精炼英文编写（[SKILL.md](SKILL.md)）以保障跨模型执行稳定性；所有 **Visual Plate** 图内标签（4–8 条简短逐字母语标签）、对话拆解、控制面提示与蒸馏 **Knowledge Asset** 均严格以学习者母语输出，杜绝中英模板串味。

---

## 为什么 `zsh-learn` v2 用好奇心驱动的 Visual Thread 取代厚重 HTML 网页

`zsh-learn` v2 彻底退役了厚重且需要切换浏览器的单文件 HTML 页面与持久化本地多文件状态，全面转向对话内即开即看的绘本式 **Visual Thread**（详见 [ADR-0006](docs/adr/0006-visual-first-picture-book-learning.md)）：

1. **零摩擦高频唤起**：动辄数百行的网页生成、离线网页检查、切浏览器查看以及本地进度状态维护，让工具本身比问题还重；一张聚焦的 **Visual Plate** 几秒内直接落在对话流中，随时随地想问就画。
2. **好奇心驱动的翻绘本体验，而非僵硬教材大纲**：真实学习几乎从不以五层长篇讲义开场。你往往先想一图看懂眼前的具体痛点（比如拔完智齿冰敷到底敷在哪里、避开哪些坑），看懂后顺着好奇心自然翻到下一页（血凝块怎么一步步长成骨头），或在原图上局部放大微调。
3. **宿主原生前沿生图模型远胜手写矢量图**：现代编程 Agent——**Google Antigravity**（内置 Nano Banana 3）与 **OpenAI Codex**（内置 `gpt-image-2`）——已自带零外部 API Key 的高质量生图能力，能直接画出解剖剖面、触感类比与 3–4 格因果演进图。
4. **教学纪律、安全护栏与长期知识沉淀**：直接让通用聊天模型随手画图，常常产出文字堆砌、中文乱码、看似精致却方向画反的视觉幻觉，且聊完即忘。`zsh-learn` v2 强制四类认知图型路由、严格 4–8 条短标签卫生、画前信源核验与脱敏，以及图文并茂的 **Convergence Capture（收敛沉淀）**。

---

## `zsh-learn` v2 如何运转：`Visual Thread`、四类 `Visual Plate` 与 `Turn Rhythm`

```text
提出问题
  └─► 首轮画图价值门禁（Turn-1 Visual Worthiness Gate）
        ├── 涉及空间结构 / 因果演进 / 正误对比 / 物理类比？
        │     └─► 1 张聚焦 Visual Plate（经 Visual Renderer Adapter 路由）
        │           + 精炼 Dual-Track Learning 拆解（核心机制 + 关键深坑）
        │           + 2 个自然好奇心延伸钩子
        │           + 1 行轻入库提示（private 模式下自动隐藏）
        │                 │
        │                 ├─► 追问路由 1：原图局部修改（放大 / 纠偏 / 加标注）
        │                 ├─► 追问路由 2：顺序绘制下一张演进图板
        │                 └─► 追问路由 3：2–3 行零生图 Quick Mode 极速直答
        │
        └── 纯语法 / 纯数值 / CLI 参数查询 / 明确要求纯文字简答？
              └─► 零生图 Quick Mode（2–3 行直答，0 张图，0 文件落盘）
                    │
                    ▼  Convergence Capture（学完收尾、回复「入库」或按需提炼 playbook）
           图文 Knowledge Asset（concept | playbook，精选 1–2 张图板）
             └─► 离线 Seam 2A 门禁校验 → Knowledge Sink（本地 Markdown / Obsidian / 飞书知识库）
```

### 1. 四类认知 `Visual Plate` 与防乱码卫生规范
每一轮视觉教学只生成**一张**严格匹配问题认知结构的 **Visual Plate**（[references/visual-renderer.md](references/visual-renderer.md)）：

| 认知图型 | 最适用场景 | 强制构图线索 |
| :--- | :--- | :--- |
| **1. 解剖 / 剖面图（Anatomy / Cross-Section）** | 空间位置、内部层级、解剖地标、内存或协议结构 | 干净的侧面或剖面示意图，配合清晰引线精准指向目标区域。 |
| **2. 3–4 格演进图（3–4 Panel Progression）** | 时序状态迁移、因果链条、生理愈合、请求或协议生命周期 | 带编号的横向或 2×2 格（`1 → 2 → 3` 或 `1 → 2 → 3 → 4`），用清晰方向箭头串联。 |
| **3. 正误对比图（`❌ vs ✅` Contrast）** | 实操安全红线、故障边界、模糊需求 vs. 精准工艺 / 反 **AI Slop** 对比 | 均衡左右分栏，用明确红色 `❌` 与绿色 `✅` 锚点锁定唯一关键差异。 |
| **4. 日常类比对照图（Everyday Analogy Contrast）** | 把陌生抽象机制映射到熟悉的物理物件或生活场景 | 左右分栏将日常实体与真实机制并行对应，使用平行匹配标签。 |

所有画图指令强制遵守三项清晰度不变量：
- **浅色绘本 / 白板画布**：干净的纸白或浅米白底色、25–35% 留白、克制的扁平矢量或淡彩教科书线条，零大字报横幅、零暗黑霓虹装饰杂物。
- **严格 4–8 条简短逐字母语标签**：图内总文字严格控制在 4–8 条简短标签（每条理想为 2–8 个汉字或 1–4 个英文词）并在画图指令中逐字加引号；剂量、细节与边界条件全部放到图下文字，从根源避免中文乱码。
- **医疗与生物抽象示意图约束**：所有医疗、口腔、生理图解一律采用扁平、低饱和度的抽象教科书示意图，严禁写实皮肤、血液或伤口；若触发安全拦截或额度错误，最多以纯抽象几何措辞重试一次，随后无缝降级为精炼文字 + ASCII/Mermaid 图解。

### 2. 三路追问路由与四种 `Turn Rhythm` 模式
在活跃 **Visual Thread** 中，后续追问自动走三条清晰路径：**（1）原图局部编辑**（放大、加标注或微调细节）、**（2）顺序绘制新图板**（推进到下一个相连机制）、**（3）2–3 行纯文字 `Quick Mode`**（简单数值或是非追问零等待直答）。

每次面向学习者的回复严格匹配四种 **Turn Rhythm（对话节律）**，坚持从业者口吻并杜绝 **AI Slop**（[references/output-and-style.md](references/output-and-style.md)）：
- **`visual_general`（`100–400` 汉字 / `70–260` 英文词）**：1 张 **Visual Plate** + 白话机制、可执行步骤与高危实操/安全坑 + 2 个好奇心追问钩子 + 1 行轻入库提示。
- **`visual_pro`（`160–600` 汉字 / `110–380` 英文词）**：1 张 **Visual Plate** + 核心机制、60→90 实战边界坑、**High-Leverage Terminology**（`❌/✅` 控 AI 句式对比）与 10 秒验货视角 + 2 个好奇心追问钩子 + 1 行轻入库提示。
- **`quick`（`≤150` 汉字 / `≤90` 英文词）**：严格 0 图 0 文件，面向纯语法、纯数值、CLI 参数、显式纯文字首轮问题或简单追问。
- **`circuit_breaker`（`100–350` 汉字 / `70–220` 英文词）**：默认 0 图，零寒暄即刻完成深度或节奏校准。

---

## 跨宿主 `Visual Renderer Adapter`（零外部 API Key）

同一份可移植技能无需打包外部密钥脚本（不索要 `OPENAI_API_KEY`、`GEMINI_API_KEY`），按宿主原生能力自动路由（[references/visual-renderer.md](references/visual-renderer.md)）：

| 宿主环境 | 原生渲染通路 | 质检闭环与多轮连续性 | 展示与降级策略 |
| :--- | :--- | :--- | :--- |
| **Google Antigravity** *（一等原生视觉宿主）* | 内置 `image-generator` 子代理（**Nano Banana 3**，经 `invoke_subagent` 调用；嵌套子代理环境自动回退内置 `generate_image`） | 常规话题信任子代理内置 3 次视觉自检；涉及医疗、安全或 `❌ vs ✅` 极性敏感话题时经 `read_file` 复核地标与正误方向（最多重试 1 次）。原图微调时向同一子代理发送 `send_message`（或传前图路径）保持画风与地标稳定。 | 在聊天中显式内嵌返回的制品图路径；日常学习期间图片留在宿主原生制品目录，绝不拷贝进活跃 Git 仓库（`[INV-NO-POLLUTION]`）。 |
| **OpenAI Codex** *（一等原生视觉宿主）* | 内置 `image_gen.imagegen` 工具（基于 ChatGPT 订阅的 **`gpt-image-2`**——严禁要求或静默回退到 `OPENAI_API_KEY` 外部脚本） | 严格遵循结构化提示顺序（画布风格 → 主体布局 → 逐字引号母语标签 → 留白约束）。默认静态图板；当动态时序明显优于分格图或学习者明确要求时，按需生成 **2–16 帧循环 GIF**。每张图经 `view_image` 检查，仅在严重乱码、裁切或事实/正误反转时**最多重试 1 次**——若重试后仍存在事实或极性反转，立即中止并降级为文字 + ASCII/Mermaid。原图微调传 `referenced_image_paths` 或对话图引用（二者严禁同时传）。 | Codex 会自动行内渲染生成结果——严禁重复输出多余的 Markdown 图片链接。 |
| **纯文本宿主** *（Claude Code、Cursor 等）* | 仅检查专用的**光栅生图 MCP 工具**（明确排除 HTML/UI 设计、PPT、Figma 或浏览器自动化等无关 MCP） | 发现光栅生图 MCP 时复用同一份结构化教学视觉简报。 | 平滑降级为精炼母语讲解 + 清晰 **ASCII/Mermaid** 图解，并附 1 行提示说明在 Google Antigravity 或 OpenAI Codex 中运行可自动生成绘本级插图。 |

---

## `Dual-Track Learning` 双轨教学与画前安全护栏

### 1. 自适应 `Dual-Track Learning`（零盘问菜单）
无需前置问卷，按问题意图自然分轨（[references/pedagogy-engine.md](references/pedagogy-engine.md)）：

- **通用好奇与实操轨（`track: general`）**：覆盖日常健康、生活排障、自然科学与实用原理。聚焦白话因果机制、具体可执行步骤与关键安全/操作深坑——**绝不向日常好奇硬塞 AI 提示词行话**。
- **专业工程与工艺轨（`track: professional`）**：只要目标涉及**构建、排障、设计或指挥 AI 产出作品**（或明确要求领域术语与控 AI 表达）即自动激活。给出 60→90 实战边界坑、先白话动作后母语专业词的 **High-Leverage Terminology（高杠杆专业术语）**、避开的模糊词 `_Avoid_`、可直接复制的 `❌/✅` 控 AI 指令，以及 10 秒识别 **AI Slop** 的验货视角。
- **对话中无缝升轨**：意图模棱两可时默认以 `track: general` 起手；一旦你在追问中转向写代码、调设计或指挥 AI，即刻在同一对话流中平滑升轨至 `track: professional`，无需重开会话或弹模式菜单。

### 2. 画前一手信源诚实度、医疗免责与指令脱敏
- **画前一手信源诚实度（Primary Source Honesty）**：凡涉及医疗/口腔/人身安全、版本敏感 API/CLI 或政策/经验事实，**在发出画图指令前**优先在线核验权威一手信源（临床指南、官方文档、RFC）；离线环境下先用 1 行诚实声明知识边界，避免把过时参数或危险护理步骤画进像素。
- **医疗与人身安全非诊断声明**：医疗安全类图板必做正误极性与解剖地标复核，并在对话回复与入库 **Knowledge Asset** 中同步附带 1 行简明非诊断安全提示。
- **画前简报脱敏（Pre-Draw Brief Sanitization / `[INV-NO-PUBLIC-LEAK]`）**：向任何生图模型发指令前一律剥离凭证、Token、密钥与个人隐私信息（即使开启 `private` 模式也不例外）；在活跃工作仓库内调用时，默认将内部公司、仓库与私有服务名抽象为通用领域标签，除非你明确要求保留原名。

---

## 零状态文件流与图文 `Convergence Capture`（`Knowledge Sink`）

日常视觉学习全程**严格写入 0 个本地状态文件、0 个临时草稿文件、0 个活跃 Git 仓库文件**（`[INV-NO-POLLUTION]`）。生成的 **Visual Plate** 留在宿主原生制品目录，直到触发 **Convergence Capture（收敛沉淀）**（学完收尾、追问纠偏完成、回复「入库」/ *"save this"* 或按需提炼 `playbook`）才精选入库（[references/knowledge-capture.md](references/knowledge-capture.md)）。

### 1. 一次性非阻塞 `Sink Binding`、自然语言重绑、`private` 隐私排除与沙箱回退
- **全局只读优先探测**：始终先只读探测 `~/.config/zsh-learn/config.json`（再回退 `./.learn/config.json`）。配置存在后，后续每次对话完全跳过配置菜单，首轮直接画图解答。
- **首次 ≤4 行轻量绑定**：仅在完全未配置时给出 1 次选择：**（1）飞书知识库（`lark-cli`）**、**（2）Obsidian / 本地 Markdown 目录**、**（3）跳过**（零配置默认 `~/zsh-learn-kb/`），持久化到仓库外并在**同一轮立即恢复解答你的首轮问题**；若你忽略提示继续发问，则静默默认绑定 `~/zsh-learn-kb/` 且绝不二次追问。随时可口语重绑（「切换知识库到 Obsidian」「改用飞书」）。
- **单次会话 `private` 隐私排除**：回复「这次不入库」/ *"private"*，整场会话同时抑制全部知识库写入与图下 1 行入库提示（画前脱敏依然严格拦截密钥与 PII）。
- **显式沙箱回退契约（`[INV-NO-POLLUTION]`）**：
  - 当受限沙箱（如 Codex `workspace-write`）阻止向主目录写入配置或笔记时，绝不向仓库根目录倾倒文件，而是给出单行二选一：隔离目录 `./.learn/kb/`（附 `.gitignore` 提醒）或对话内零落盘文字总结。
  - 当沙箱隔离阻止跨目录复制宿主制品图时，输出干净的 0 图 Markdown 笔记（零断链），并在回执中给出原图路径供手动拷贝。

### 2. 双轨 `concept` 与按需 `playbook` 知识资产
- **双轨 `concept`（`track: general | professional`）**：四大高密度章节——（1）核心心智模型（本地库内嵌 **1–2 张精选 `Visual Plate`**，纯文本模式或受限回退为 0 张）、（2）边界陷阱与决策/安全标准、（3）分轨第三章（`track: general` 为**实操行动清单与关键要点**，`track: professional` 为**参考术语与 AI 指挥短语**）、（4）权威参考与本次真实踩坑。
- **按需 `playbook`（`[INV-NO-FABRICATED-WHY]`）**：从当前 **Visual Thread** 实际出现的案例、批改与改写中提炼三章已确认规则（**背景与复用范围**、**已确认工艺规则**、**已确认权衡与否决**），直接沉淀进 **Knowledge Sink**。凡存在你未明说的理由，强制执行**对话内先提案并暂停确认（标注 `*inferred*`）**，未经确认绝不落盘（Seam 2A 硬拦截任何残留 `*inferred*`）。
- **内置轻量技术向去 AI 味 + 锁定技术档的 `sepia-write`**：自动剥离聊天寒暄与空洞套话；若配置 `"style_skill": "sepia-write"`，严格锁定技术/概念笔记档位，绝不切换故事随笔风、绝不编造案例或未表达理由，润色后必过 Seam 2A 复检。

### 3. 零配置本地 Markdown 与 Obsidian（`[INV-NON-DESTRUCTIVE-MERGE]`）
无需任何 API Key、插件或云端授权（[references/sink-local-markdown.md](references/sink-local-markdown.md)）：
- **本地直写 + 1 行回执**：以目标目录树与 YAML `(topic_slug, concept_slug)` / `asset_id` 为首要幂等依据（即使笔记被移动或重命名也绝不产生 `-v2` 重复文件）。
- **可移植精选图片存放**：将 1–2 张精选图板拷贝至 `<sink-root>/assets/<topic-slug>/<concept-slug>-<n>.<ext>` 并保留真实扩展名（`png`/`jpg`/`webp`/`gif`），基于笔记真实父目录动态计算 **POSIX 相对路径**，深层嵌套或移动后的 Obsidian 笔记永不断链。
- **受控边界无损合并**：完整保留所有非托管用户 YAML 属性（`aliases`、`cssclasses`、`rating` 等），对 `tags` 做并集合并，仅更新 `<!-- zsh-learn:begin -->` … `<!-- zsh-learn:end -->` 区间，边界外手写段落逐字不变（由 `--previous` 校验）；若同名槽位图片被边界外手写笔记引用，自动改用带日期防冲突后缀（`-YYYYMMDD.<ext>`），永不覆盖或删除用户图片。

### 4. 飞书知识库（`lark-cli --as user`，`[INV-NO-PUBLIC-LEAK]` & `[INV-NON-DESTRUCTIVE-MERGE]`）
`zsh-learn` 绝不代建租户、绝不在 `config.json` 存任何密钥、绝不修改飞书权限（[references/sink-feishu-lark-cli.md](references/sink-feishu-lark-cli.md)）：
1. **用户侧前置配置**：先创建免费飞书企业版租户（规避个人消费版账号 `21001` 拦截）；在自建内部应用中开通用户授权 Wiki / Docs 权限（`wiki:wiki:readonly`、`wiki:wiki`、`docx:document:readonly`、`docx:document`）**以及云盘/媒体上传权限（`drive:drive` / `drive:file:upload`，供 `docs +media-insert` 嵌入图解）**；执行 `lark-cli auth login`。`~/.config/zsh-learn/config.json` 仅存非敏感结构 ID（`space_id`、`parent_node_token`、可选 `kb_spec_path`、`style_skill`），任何凭证均被 `config_has_secret` 硬拦截。
2. **只读探测与可见性告警**：按需运行 `python3 scripts/sink_preflight.py --sink feishu --json`，同步发现常规空间与个人知识库 `my_library`，并上报 `open_sharing` 可见性（`open` / `closed` / `unknown`），明确提示公开风险覆盖**正文与全部嵌入图解**。
3. **三选一可见性 Dry-Run 预览**：每次云端写入或待同步推送前，先跑 `--target cloud` 校验（硬拦截本机路径及相对/Obsidian/非 HTTPS 图链），复核图板内是否存在像素级私有标识，列出精确图片动作（新增 `N` 张或保留既有图片）与图注；当 `open_sharing` 为 `open` 或 `unknown` 时显式告警**正文与嵌入图解均将公网可见**，并等待三选一明确回复：**「确认图文」** / **「仅文字」**（跳过传图）/ **「取消」**（改存本地）。
4. **严格写白名单、第一章确定性落位与叶子页图片幂等**：严禁 `docs +update --command overwrite`，严禁覆盖 `<sub-page-list/>` 目录容器页；写 Markdown 必带 `--doc-format markdown` 且 `--doc` 只认 `obj_token`（严禁传 `/wiki/...` URL）；新建页面通过交错写入或仅限本次新建图片块 ID 的受限 `block_move_after` 将图板精准落位在第一章内；更新既有叶子页前必查 `docs +fetch --detail full`，保护 `<whiteboard>`、`<img>`、`<cite>`、`<sheet>`、`<synced_reference>`，默认保留既有图解不静默重复上传；校验 `"ok": true` 并执行写后 `docs +fetch` 读回校验。
5. **两阶段 Pending-Sync Flush 与部分失败恢复**：飞书未就绪或离线时自动暂存本地 `~/zsh-learn-kb/`（标记 `target_sink: feishu` + `sync_status: pending` 并保留本地相对图链）。就绪后回复「同步待入库笔记」：阶段一解析并校验本地图片存在 → 从云端正文剥离全部本地/相对图链 → 通过 `--target cloud` → 暂停展示三选一 Dry-Run；阶段二先无损写云端正文并立即原地把本地文件头更新为 `sync_status: synced` + `remote_node_token`（本地相对图链原样保留）→ 再经 `docs +media-insert` 逐张上传。若正文成功但单张图片上传失败，保持已写正文与 `synced` 状态防止重复写入，并直接输出可执行的单行手动补传命令。

---

## 使用示例与自然语言 `Circuit Breaker`

无需记忆任何斜杠命令，直接用日常口语提问：

| 场景 / 意图 | 学习者真实提问示例 | `zsh-learn` 的交付动作 |
| :--- | :--- | :--- |
| **日常好奇（`track: general`）** | 「刚拔完智齿，冰敷到底应该敷在哪里？有哪些坑？」 | 画前核验临床指南 → 生成 1 张简洁抽象剖面/正误对比 **Visual Plate** + 白话机制、冰敷时长、禁忌坑、1 行医疗非诊断提示、2 个好奇心追问钩子（如血凝块愈合）与 1 行入库提示。 |
| **顺序演进 / 原图微调** | 「血凝块怎么慢慢长成骨头的？」·「把刚才那张图里神经的位置放大标清」 | 无缝生成 3–4 格演进 **Visual Plate**，或基于前图/同一子代理原地局部修改。 |
| **专业工程与工艺（`track: professional`）** | 「讲透 React Hydration，顺便告诉我怎么防止 AI 乱写绕过 SSR 的 client hack。」 | 生成 1 张聚焦 **Visual Plate** + 生产故障边界 + **High-Leverage Terminology**（`_Avoid_` 模糊词 vs. `❌/✅` 精准控 AI 句式）+ 10 秒反 **AI Slop** 验货视角 + 2 个追问钩子。 |
| **零生图 `Quick Mode`** | 「HTTP 429 是什么意思？」·「冰敷一共敷几天？」 | 严格 **0 图 0 文件**——以 `quick` **Turn Rhythm** 在 2–3 行内直出答案。 |
| **入库 / 提炼规则 / 重绑 / 私密 / 同步** | 「入库」·「把这些工艺规则整理成 playbook」·「切换知识库到 Obsidian」·「这次不入库」·「同步待入库笔记」 | 精选 1–2 张图板入库、先确认 `*inferred*` 再沉淀 `playbook`、安全重绑配置、隐藏提示并抑制落盘，或执行两阶段待同步推送。 |

### 自然语言 `Circuit Breaker`（实时节奏与深度校准）
对话途中随时用口语校准深度（默认 0 图，紧凑 `circuit_breaker` **Turn Rhythm**）：
- **降维换比方**：「太深了，说人话，举个生活例子」 / *"Too deep—give me an everyday analogy."*
- **切回硬核细节**：「太浅了，讲硬核点，直接上底层边界」 / *"Too shallow—go hardcore on failure boundaries."*
- **立刻自测验收**：「别讲了，直接出题考我」 / *"Quiz me now—don't leak the answer."*

---

## 合并双缝离线校验与 OpenAI Codex 手动实测清单

`zsh-learn` v2 坚守四项零容忍安全不变量——**`[INV-NO-POLLUTION]`**、**`[INV-NO-PUBLIC-LEAK]`**、**`[INV-NON-DESTRUCTIVE-MERGE]`** 与 **`[INV-NO-FABRICATED-WHY]`**——由合并后的**双缝（Seam 1 + Seam 2）**自动化校验离线保障（仅需 Python 3.9+ 标准库，零 API Key、零云端凭证，详见 [evals/rubric.md](evals/rubric.md)、[evals/scenarios.md](evals/scenarios.md)、[evals/results.md](evals/results.md)）：

```bash
# Seam 1 — 行为与视觉对话流评测校验自测 + 模块化评测套件完整性校验
python3 scripts/check_seam1_eval.py --self-test
python3 scripts/check_seam1_eval.py validate-suite

# Seam 2A — 双轨图文 Knowledge Asset 质量、云端防泄漏与无损合并校验
python3 scripts/check_knowledge_asset.py --self-test

# Seam 2B — 只读 Sink Preflight、配置防密钥校验与 Mock 飞书 lark-cli 测试
python3 scripts/sink_preflight.py --self-test
```

### OpenAI Codex 在线生图手动实测清单
由于基于 ChatGPT 订阅的 `gpt-image-2` 实时生图需在交互式 **OpenAI Codex** 会话中运行，挂载技能后可按以下 6 项清单快速验收：

- [ ] **1. 零密钥订阅直调**：提出一个空间结构或正误对比问题（如「拔完智齿冰敷应该敷在哪里、避开哪些坑？」或「用正误对比图讲清 HTTP 幂等性」）。确认 Codex 直接通过 ChatGPT 订阅调用内置 `image_gen.imagegen`，绝不索要 `OPENAI_API_KEY` 或回退外部脚本。
- [ ] **2. 行内展示与图板卫生**：确认 1 张浅色底静态 **Visual Plate** 自动行内展示且**没有重复的 Markdown 图片链接**，图内 4–8 条简短中文标签清晰无乱码，图下符合简洁 **Turn Rhythm**、附 2 个好奇心钩子与 1 行入库提示（医疗话题附 1 行非诊断声明）。
- [ ] **3. `view_image` 质检与单次重试止损**：确认 Codex 经 `view_image` 检视出图；若出现严重乱码、裁切或正误方向反转，确认最多重试 **1 次**，若重试仍方向错误则果断中止并降级为文字 + ASCII/Mermaid。
- [ ] **4. 原图局部编辑连续性**：追问局部修改（如「把错误侧的冻伤风险区域放大，突出 15 分钟轮换提示」），确认构图与地标保持一致，且仅传 `referenced_image_paths` 或对话图引用之一（不同时传入）。
- [ ] **5. 按需 2–16 帧 GIF（静态优先）**：确认常规默认出静态图，随后显式要求动态机制演示（如「画一个简短循环 GIF 展示 TCP 三次握手数据包往返」），确认生成清晰可读的 2–16 帧 GIF。
- [ ] **6. 零生图 `Quick Mode` 与 `workspace-write` 沙箱沉淀**：发一条纯 CLI 参数或数值查询确认 0 图 0 文件；随后在活跃 Git 仓库的 `workspace-write` 沙箱下回复「入库」，确认零仓库根目录污染（主目录不可写时触发单行 `./.learn/kb/` + `.gitignore` vs. 对话纯文字总结二选一；跨目录图片复制受限时保存零断链纯文字笔记并报告原图路径）。

---

## 零依赖安装（Antigravity · Codex · Claude Code · Cursor）

`zsh-learn` **零外部运行时依赖**——无需 npm、无需构建、无需本地服务或 API Key。克隆仓库后，仅需复制 `SKILL.md`、`references/` 以及两个运行时校验脚本（`check_knowledge_asset.py`、`sink_preflight.py`）到对应 Agent 工具的技能目录即可。

```bash
# 1. 本地克隆仓库
git clone https://github.com/Khalilzhang0825/zsh-learn.git
```

### Google Antigravity *（一等原生视觉宿主 — Nano Banana 3）*

```bash
# 项目级挂载（推荐，随项目按需加载）
mkdir -p .agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references .agents/skills/zsh-learn/
cp zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .agents/skills/zsh-learn/scripts/

# 或全局挂载（~/.agents/skills/zsh-learn/）
mkdir -p ~/.agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references ~/.agents/skills/zsh-learn/
cp zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py ~/.agents/skills/zsh-learn/scripts/
```

### OpenAI Codex *（一等原生视觉宿主 — `gpt-image-2`）*

```bash
# 项目级（.agents/skills/zsh-learn/）或全局（~/.agents/skills/zsh-learn/）
mkdir -p .agents/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references .agents/skills/zsh-learn/
cp zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .agents/skills/zsh-learn/scripts/
```

### Claude Code *（纯文本宿主 — 光栅 MCP 或 ASCII/Mermaid 降级）*

```bash
# 项目级（.claude/skills/zsh-learn/）或全局（~/.claude/skills/zsh-learn/）
mkdir -p .claude/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references .claude/skills/zsh-learn/
cp zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .claude/skills/zsh-learn/scripts/
```

### Cursor *（纯文本宿主 — 光栅 MCP 或 ASCII/Mermaid 降级）*

```bash
# 项目级（.cursor/skills/zsh-learn/ 或 .agents/skills/zsh-learn/）或全局（~/.cursor/skills/zsh-learn/）
mkdir -p .cursor/skills/zsh-learn/scripts
cp -R zsh-learn/SKILL.md zsh-learn/references .cursor/skills/zsh-learn/
cp zsh-learn/scripts/check_knowledge_asset.py zsh-learn/scripts/sink_preflight.py .cursor/skills/zsh-learn/scripts/
```

> **沙箱说明（Codex `workspace-write` 与受限 IDE 环境）**：日常学习全程 **0 文件落盘**。在执行 **Convergence Capture** 时，`zsh-learn` 始终优先只读探测 `~/.config/zsh-learn/config.json`；若主目录写入受限，自动给出单行选择（隔离目录 `./.learn/kb/` 附 `.gitignore` 提醒，或对话内零落盘纯文字总结）；若跨目录复制宿主图片受限，则写入干净的 0 图 Markdown 笔记并附原图路径供手动拷贝。

---

## 仓库结构与核心文档索引

| 路径 | 职责 |
| :--- | :--- |
| [SKILL.md](SKILL.md) | 单入口 v2 技能指令（`<= 220` 行）、核心不变量、按需加载指针与 5 步执行闭环（Step 0–4） |
| [references/visual-renderer.md](references/visual-renderer.md) | 跨宿主 **Visual Renderer Adapter**（Antigravity、Codex + GIF、纯文本宿主光栅 MCP / ASCII+Mermaid 降级）、四类 **Visual Plate**、4–8 短标签卫生、医疗抽象图、画前脱敏与三路追问路由 |
| [references/pedagogy-engine.md](references/pedagogy-engine.md) | 首轮画图价值门禁、**Dual-Track Learning**（`track: general` vs. `track: professional` 与对话中无缝升轨）、画前一手信源诚实度与医疗免责、**Circuit Breaker** 与零本地状态契约 |
| [references/output-and-style.md](references/output-and-style.md) | 四种 v2 **Turn Rhythm** 模式（`visual_general`、`visual_pro`、`quick`、`circuit_breaker`）、纯正文预算、有界控制面提示、双语一致性与反 **AI Slop** 替换 |
| [references/knowledge-capture.md](references/knowledge-capture.md) | 首次 **Sink Binding**、沙箱回退、图文 **Convergence Capture**、双轨 `concept` 与三章已确认 `playbook` 协议、去 AI 味处理、`sepia-write` 技术档锁定与两阶段 Pending-Sync Flush |
| [references/sink-local-markdown.md](references/sink-local-markdown.md) | 零配置 `local-markdown`（`~/zsh-learn-kb/`）与 `obsidian` 适配器：保留原扩展名存图、动态 POSIX 相对路径、边界外图片保护与 `[INV-NON-DESTRUCTIVE-MERGE]` |
| [references/sink-feishu-lark-cli.md](references/sink-feishu-lark-cli.md) | 飞书 `lark-cli --as user` 适配器：空间 + `my_library` 发现、三选一公开空间 Dry-Run（`[INV-NO-PUBLIC-LEAK]`）、第一章确定性插图、叶子页图片幂等、云盘/媒体上传权限清单与两阶段推送及部分失败恢复 |
| [GLOSSARY.md](GLOSSARY.md) | v2 领域规范术语表与 `_Avoid_` 词汇边界 |
| [ADR-0006](docs/adr/0006-visual-first-picture-book-learning.md) · [ADR-0005](docs/adr/0005-knowledge-sink-adapters-and-convergence-capture.md) | 生效中的 v2 架构决策记录（视觉优先绘本学习与图文知识库沉淀适配器） |
| [docs/research/global-learning-methods-report.md](docs/research/global-learning-methods-report.md) | 归档认知科学文献综述与 AI × 人类协作学习调研总报告 |
| [evals/scenarios.md](evals/scenarios.md) · [evals/results.md](evals/results.md) · [evals/rubric.md](evals/rubric.md) | 模块化 Seam 1 行为评测套件、四项零容忍二元评分标准与验证结果 |
| [scripts/check_seam1_eval.py](scripts/check_seam1_eval.py) · [scripts/check_knowledge_asset.py](scripts/check_knowledge_asset.py) · [scripts/sink_preflight.py](scripts/sink_preflight.py) | 零依赖 Seam 1、Seam 2A 与 Seam 2B 离线自动化契约校验脚本 |

## 开源许可

本项目采用 [MIT License](LICENSE) 开源发布。
