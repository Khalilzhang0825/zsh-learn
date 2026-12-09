# Dual-layout HTML visual system routed by cognitive shape

**Status:** Superseded by [ADR-0006](0006-visual-first-picture-book-learning.md)

`zsh-learn` ships two coexisting Interactive Teaching Aid layouts — **Essay Flow** (`samwho.dev`-inspired single-column narrative with floating sidenotes and inline simulations) and **Split Lab** (42/58 sticky two-pane workbench with chapter-linked tabs) — over one unified, zero-dependency, light-first paper-white and Okabe-Ito design token layer.

## Considered Options

- **Single layout for all topics**: Rejected because narrative mental-model deep dives suffer in cramped split panes, while hands-on prompt-rewrite labs and multi-parameter drills force frustrating scroll-back inside long single-column essays.
- **Step-by-step slide deck (`Guided Deck`) or dark studio console (`Instrument Dark`) as default**: Rejected after live 4-variant prototype evaluation (`prototype/html-visual-exploration` branch) because single-screen decks hide global context for skimming and dark consoles fatigue extended reading and break printability.

## Consequences

- Before generating any visual aid, the agent applies a **Two-Speed Visual Ladder** grounded in **Plain-Language First → Term Second**:
  - **Speed 1 (`Concept Blueprint SVG`)**: lightweight standalone vector diagram (`templates/blueprint-anatomy.svg`, ~110–150 lines) when 2D spatial anatomy or vague-to-precision term mapping communicates fastest and embeds cleanly in notes without browser switching.
  - **Speed 2 (`Essay Flow` / `Split Lab` HTML)**: interactive single-file HTML when dynamic parameter play, audio synthesis, live rendering, or clickable prompt rewrites carry the load (prose/derivation-heavy → `Essay Flow`; hands-on switches/sliders/lookup → `Split Lab`). Every visual aid opens with a concise plain-language intro + analogy and uses beginner-readable control labels paired with secondary precision term badges.
- All formats share identical typography, colorblind-safe Okabe-Ito tokens, tactile motion curves, and anti-AI-slop rules (explicitly rejecting both Gen-1 dark purple-blue gradients and Gen-2 warm-beige/terracotta clichés).
