# zsh-learn

[中文文档](./README.zh.md)

**An open-source AI × Human collaborative learning skill that takes a complete novice to a Competent Practitioner — without shallow fluff, endless questionnaires, repo pollution, or AI slop.**

---

## Why `zsh-learn` Exists

Most AI learning skills fall into one of three traps:
1. **Too shallow:** Wrapping generic textbook bullet points inside flashy HTML Bento cards that feel productive while teaching nothing durable.
2. **Too obtuse or too pushy:** Dumping jargon at novices or interrogating them for five turns (*"What are your goals? How many hours a week?"*) before delivering a single useful idea.
3. **Disconnected from the AI era:** Ignoring the single biggest leverage point of learning a new field today — **internalizing High-Leverage Terminology (Brain APIs)** so you stop getting statistical-average AI Slop and start steering models with practitioner precision.

`zsh-learn` synthesizes evidence-based cognitive science (Expertise Reversal, Kind vs. Wicked Environments, Desirable Difficulties, Retrieval Practice, 2024–2026 AI tutoring RCTs) with frontier AI-human collaboration practices into one zero-dependency, open-standard Agent Skill. See the full scientific foundation in [`docs/research/global-learning-methods-report.md`](docs/research/global-learning-methods-report.md).

---

## Core Design Pillars

- **Propose-First Onboarding (0–1 Turn Max):** Never interrogate a novice who doesn't even know the domain map yet. On vague requests (*"teach me self-media"* / *"teach me frontend"*), Turn 1 immediately delivers a domain fork map, 2–3 concrete default graduation projects, and 1 high-value anchor concept.
- **Kind vs. Wicked Domain Routing:** Automatically adapts pedagogy to the field's feedback structure — worked examples & debugging drills for **Kind** hard skills (frontend, SQL, syntax), side-by-side failure contrasts & AI-Slop prompt rewrites for **Wicked** craft domains (self-media, video editing, design taste).
- **Earned Term Promotion ("Use It to Earn It"):** Never hands you a 30-word glossary upfront. High-Leverage Terminology is promoted into your `LEARN.md` *only after* you actively explain it closed-book or wield it to fix a vague AI prompt — always paired with the `_Avoid_` vague phrasing it replaces.
- **Scannable Turn Rhythm + De-AI Voice:** Every reply obeys a disciplined 5-part layout (coordinate bar → upfront intuition quote → ≤3-line breakdown with `❌/✅` contrast & restrained bolding → `🔑` takeaways → `👉` single next action) inside a strict length budget (350–650 CJK chars / 220–420 words).
- **Zero Repo Pollution:** Quick single-concept queries create **0 files**. Multi-session learning workspaces default outside your active Git repo under `~/learning-workspaces/<topic-slug>/`, consolidated into a single `LEARN.md` console plus on-demand `PLAYBOOK.md` and `aids/`.
- **Anti-AI-Slop Dual-Layout Interactive HTML Aids:** Zero external CDN/font dependencies, light-first paper-white + Okabe-Ito colorblind-safe tokens, generated *only* when static prose falls short:
  - **`Essay Flow`** (`samwho.dev`-inspired single-column narrative + floating sidenotes + inline playable simulations) for mental-model deep dives;
  - **`Split Lab`** (42/58 sticky two-pane workbench) for hands-on parameter tuning, AI-Slop-vs-Brain-API rewrites, and dense lookup tables.

---

## Install & Usage

Compatible with any harness supporting the open **Agent Skills** format (**Antigravity**, **Claude Code**, **Cursor**, **Codex**, etc.) with **zero runtime dependencies**.

1. Clone or copy this repository into your skill directory (or mount via your skills manager):
   - Project scope: `.agents/skills/zsh-learn/` (or `.claude/skills/zsh-learn/`)
   - Personal vault / global scope: follow your harness's skill installation path.
2. Start learning in your own language:
   - *"Use zsh-learn: I know nothing about self-media, teach me from scratch."*
   - *"Use zsh-learn: I'm making videos and my cuts feel choppy; teach me the real craft and how to steer AI scripts."*
   - *"Use zsh-learn: Explain React Hydration so I actually get it and stop fighting AI bugs."*
3. Use natural-language **Circuit Breakers** anytime: *"too deep, give an analogy"*, *"too shallow, go deeper"*, or *"quiz me"*.

---

## Repository Structure

```text
.
├── SKILL.md                        # Lean skill entry & execution loop
├── references/
│   ├── pedagogy-engine.md          # Onboarding, Kind/Wicked routing, stage gates, term promotion
│   ├── output-and-style.md         # Turn Rhythm 5-part layout, length budgets, de-AI voice
│   └── html-visual-system.md       # Non-prose gate, Essay Flow / Split Lab router, anti-slop rules
├── templates/
│   ├── LEARN.md                    # Single-console workspace template
│   ├── PLAYBOOK.md                 # Stage 3 portable taste & AI steering playbook
│   ├── aid-essay-flow.html         # Zero-dependency Essay Flow starter
│   └── aid-split-lab.html          # Zero-dependency Split Lab starter
├── evals/
│   ├── scenarios.md                # 4 benchmark scenarios (Frontend + Self-Media)
│   └── rubric.md                   # 12 binary pass/fail assertions (Baseline vs. zsh-learn)
├── docs/
│   ├── research/                   # Full global learning-science & AI-collaboration report
│   └── adr/                        # Architecture Decision Records (ADR-0001..0003)
├── GLOSSARY.md                     # Canonical project domain vocabulary
├── README.md
├── README.zh.md
└── LICENSE                         # MIT
```

## License

MIT
