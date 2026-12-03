# zsh-learn

[English README](./README.md)

**一个面向 AI 时代的开源学习类 Agent Skill：把门外汉一步步带到某个陌生领域的“专业胜任线（Competent Practitioner）”——拒绝浅层套壳、拒绝连环盘问、零仓库污染、彻底去 AI 味。**

---

## 为什么做 `zsh-learn`？

市面上绝大多数学习类 Skill 都有三个通病：
1. **太浅、AI 味重**：把泛泛而谈的教科书清单塞进花里胡哨的暗黑渐变 Bento HTML 卡片里，看起来很酷，关掉页面什么都没真正进脑子；
2. **要么劝退、要么一直盘问没产出**：要么上来狂抛术语让新手云里雾里，要么开局连问五轮“你的目标/时间/背景是什么”，半天给不出一句干货；
3. **脱离 AI 协作的真实上限**：在 AI 时代，**模型决定产出下限，人脑中真正内化的“高杠杆专业术语（Brain API）”决定你驾驭 AI 的上限**——只会说“高级一点、有节奏感”，就只能得到千篇一律的 AI Slop。

`zsh-learn` 将认知科学实证铁律（专业逆转效应、温和 vs. 险恶环境、必要难度与提取练习、2024–2026 AI 导师 RCT）与前沿人机协作实践融为一体，沉淀为一套**零运行依赖、兼容主流 Agent Harness** 的开源教学协议。完整理论底座见 [`docs/research/global-learning-methods-report.md`](docs/research/global-learning-methods-report.md)。

---

## 核心特性

- **开局零盘问，首轮即有产出（Propose-First Onboarding）**：门外汉根本说不清具体场景。哪怕你只说一句“我想学自媒体”或“我想学前端”，第 1 轮 AI 直接替你想全——交付**领域全景分叉图 + 2–3 个默认毕业小项目 + 1 个立即可懂的核心底层概念**。
- **自动区分“温和”与“险恶”领域（Kind vs. Wicked Routing）**：原生通吃硬技能（如前端、编程）与审美策略领域（如自媒体、视频剪辑、产品设计）。硬技能走“样例 + 紧反馈排错”，险恶领域走“正反对照 + AI Slop 找茬与精准术语改写实战”。
- **高杠杆术语“用出来才晋升”（Term Promotion）**：绝不在开局丢一大张词表让你死背。只有当你闭卷讲清原理、或亲手用该术语把一句模糊 Prompt 改写成专家指令后，词条才会晋升写入你的 `LEARN.md`，并明确标出它替代的 `_Avoid_` 模糊废话。
- **一屏看得舒服的对话排版 + 去 AI 味导师口吻（Turn Rhythm）**：每轮教学严格遵循 5 段视觉节奏（顶部坐标条 → 一句话直觉引用 → ≤3 行短段 + `❌/✅` 正反对照 + 克制加粗 → `🔑` 核心抓手 → `👉` 单一步骤），微课字数稳控在 **350–650 字**；随时用自然语言喊“太深了换比喻 / 太浅了上硬核 / 考考我”实时熔断校准。
- **业务仓库零污染（Out-of-Repo & 2+1 极简结构）**：单点概念速通（Quick Mode）**0 文件**；系统化学习默认存入独立目录 `~/learning-workspaces/<topic-slug>/`，全部状态收拢进唯一总控台 `LEARN.md`，毕业时才按需沉淀可跨项目复用的 `PLAYBOOK.md`。
- **彻底去 AI 化的双形态交互 HTML 教具**：零外部 CDN/字体依赖、浅色纸白 + Okabe-Ito 科学色盲安全色板、同时禁用第一代“暗黑紫蓝渐变/Bento 卡片”与第二代“米黄底+赤陶橙”陈词，只在纯文字讲不清时按需生成两种布局：
  - **`Essay Flow`**（`samwho.dev` 风格单栏书卷流 + 宽屏悬浮边注 + 内嵌可玩模拟器）：适合原理推导与心智模型拆解；
  - **`Split Lab`**（42/58 粘性左学右练分屏实验台）：适合高频主观互动、AI 术语改写对照与密集速查。

---

## 安装与使用

遵循开放 **Agent Skills** 标准，零依赖兼容 **Antigravity / Claude Code / Cursor / Codex** 等主流工具：

1. 将本仓库拉取或通过你的 Skill 管理工具挂载到对应目录（项目级 `.agents/skills/zsh-learn/` 或个人 Skill 库）；
2. 直接用自然语言开启学习（自动匹配你的母语）：
   - *“用 zsh-learn：我完全不懂自媒体，但想系统学一学，带我入门到能独立把关。”*
   - *“用 zsh-learn：我剪口播视频总觉得切镜生硬，教我底层门道，以及怎么用行话让 AI 写出靠谱脚本。”*
   - *“用 zsh-learn：帮我彻底搞懂前端的 Hydration 报错，顺便告诉我怎么精准指挥 AI 改代码。”*
3. 过程中随时用大白话校准节奏：**“太深了换个比喻”**、**“太浅了直接上硬核”**、**“考考我”**。

---

## 仓库结构

```text
.
├── SKILL.md                        # 主入口协议（高信噪比执行主循环）
├── references/
│   ├── pedagogy-engine.md          # 先提案开局、温和/险恶路由、阶段门禁与术语晋升
│   ├── output-and-style.md         # 5 段式对话排版、字数预算与去 AI 味规范
│   └── html-visual-system.md       # 非纯文门槛、Essay Flow / Split Lab 路由与反陈词红线
├── templates/
│   ├── LEARN.md                    # 单总控台工作区模板
│   ├── PLAYBOOK.md                 # Stage 3 可复用个人品味与 AI 协作宪法模板
│   ├── aid-essay-flow.html         # 零依赖 Essay Flow 教具骨架
│   └── aid-split-lab.html          # 零依赖 Split Lab 教具骨架
├── evals/
│   ├── scenarios.md                # 4 场景对照评测用例（前端 + 自媒体/剪辑）
│   └── rubric.md                   # 12 条二元客观断言评分表（Baseline vs. zsh-learn）
├── docs/
│   ├── research/                   # 全球学习方法与人机协作总调研报告
│   └── adr/                        # 架构决策记录（ADR-0001 ~ ADR-0003）
├── GLOSSARY.md                     # 项目核心领域词汇表
├── README.md
├── README.zh.md
└── LICENSE                         # MIT
```

## 开源协议

MIT License
