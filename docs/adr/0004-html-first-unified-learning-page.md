# HTML-First Unified Learning Page with Inline Overview SVG and Minimal Chat Output

**Status:** Superseded by [ADR-0006](0006-visual-first-picture-book-learning.md) (previously superseded [ADR-0001](0001-dialogue-led-html-aids.md); refined [ADR-0003](0003-dual-layout-html-visual-system.md))

## Context

Live end-to-end testing revealed two practical problems with dialogue-led prose plus separate optional SVG/HTML files:

1. **Weak differentiation from raw chat AI:** Delivering a long Markdown essay in chat duplicates what frontier models already produce natively, while gating HTML behind strict restraint meant most everyday learning queries never surfaced `zsh-learn`'s visual and interactive strengths.
2. **Fragmented learning artifacts:** Splitting a quick overview diagram (`.svg`) from thorough explanations and interactive controls (`.html`) forced learners to jump across chat prose, static diagrams, and separate interactive tabs—and wasted tokens generating redundant prose in both chat and HTML.

## Decision

Make a **single, complete, offline HTML learning page** the primary default deliverable of `zsh-learn`, with **minimal chat output (clickable file link only, zero redundant teaching prose in chat)**:

1. **Unified Page Architecture (One File Holds Everything):** Every generated learning page opens with an **inline Concept Overview `<svg>`** (5-second visual bird's-eye map), followed immediately by **Plain-Language Foundation & Everyday Analogy**, **Hands-On Interactive Workbench** (`Split Lab` or `Essay Flow` over our unified WCAG AA light-first Okabe-Ito tokens), **Practitioner Depth** (failure traps, edge boundaries, system-level horizon), and a **Printable Native-Language Terminology Dictionary** (how to steer AI with precision terms).
2. **Zero-Chat-Bloat Delivery:** On initial concept or domain requests, the agent writes the verified HTML file directly outside the active repository (`~/learning-workspaces/<topic-slug>/<concept-slug>.html`, or approved sandbox fallback `./.learn/<topic-slug>/<concept-slug>.html`) and returns **only the clickable local link (1 line)** in chat—never dumping a duplicate Markdown lecture alongside the HTML.
3. **Native-First Terminology:** Author all page chrome, overview SVG labels, plain-language switches, prose chapters, and terminology dictionaries in the learner's native language by default (Chinese terms for Chinese learners; English terms included only when explicitly requested or for literal code/API tokens).

## Consequences

- Learners get a signature, unmistakable **1-click publication-grade interactive learning page** that raw chat AI does not provide, with zero chat noise and zero active-repo pollution.
- Token budget focuses entirely on generating one rich, cohesive HTML learning page rather than paying twice for chat prose + HTML.
- Iterative follow-ups ("explain chapter 3 deeper", "add my real prompt case") update the same HTML file in place (zero `v2` duplicates) or answer briefly in chat when the learner asks a quick question.
- `scripts/check_html_aid.py` verifies both HTML interactive hygiene and presence of the inline overview `<svg>` cleanly offline.
