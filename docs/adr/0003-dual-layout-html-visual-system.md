# Dual-layout HTML visual system routed by cognitive shape

`zsh-learn` ships two coexisting Interactive Teaching Aid layouts — **Essay Flow** (`samwho.dev`-inspired single-column narrative with floating sidenotes and inline simulations) and **Split Lab** (42/58 sticky two-pane workbench with chapter-linked tabs) — over one unified, zero-dependency, light-first paper-white and Okabe-Ito design token layer.

## Considered Options

- **Single layout for all topics**: Rejected because narrative mental-model deep dives suffer in cramped split panes, while hands-on prompt-rewrite labs and multi-parameter drills force frustrating scroll-back inside long single-column essays.
- **Step-by-step slide deck (`Guided Deck`) or dark studio console (`Instrument Dark`) as default**: Rejected after live 4-variant prototype evaluation (`prototype/html-visual-exploration` branch) because single-screen decks hide global context for skimming and dark consoles fatigue extended reading and break printability.

## Consequences

- Before generating any HTML aid, the agent classifies the content's primary cognitive load: prose/derivation-heavy → `Essay Flow`; hands-on comparison/parameter-play/lookup-heavy → `Split Lab`.
- Both layouts share identical typography, colorblind-safe Okabe-Ito tokens, tactile motion curves, and anti-AI-slop rules (explicitly rejecting both Gen-1 dark purple-blue gradients and Gen-2 warm-beige/terracotta clichés).
