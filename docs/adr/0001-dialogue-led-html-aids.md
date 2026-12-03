# Dialogue-led pacing with HTML restricted to interactive teaching aids

We use conversational dialogue as the primary teaching and pacing channel, and restrict single-file HTML output strictly to Interactive Teaching Aids (simulators, AI-Slop-vs-Articulate comparators, concept topologies, and lookup reference sheets) where static prose fails.

## Considered Options

- **Full web-app course shell**: Rejected because it requires build tooling or server state, breaks zero-dependency open-source portability, and pulls focus away from real-time adaptive coaching.
- **Wrapping every lesson in styled HTML cards**: Rejected because decorative Bento cards turn shallow prose into "AI slop" while hiding weak pedagogy behind visual polish.
- **Pure Markdown only**: Rejected because interactive parameter tuning, side-by-side dynamic contrasts, and printable quick-reference sheets genuinely benefit from self-contained HTML/JS.

## Consequences

- Every HTML artifact must pass a "non-prose necessity" test before generation.
- Visual typography and layout rules must be explicitly specified as an anti-AI-slop design system (refined separately against curated editorial/explorable references) so generated aids stay calm, legible, and high-signal.
