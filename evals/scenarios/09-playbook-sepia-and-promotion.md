# Seam 1 Scenarios: Stage 3 Playbook Sink Filing, `sepia-write` Tier Lock & Reference vs. Earned Promotion

Modular multi-turn behavioral scenarios validating (1) routing a finalized Stage 3 graduation `PLAYBOOK.md` (`asset_type: playbook`) through the exact same **Sink Adapter** pipeline as single-concept assets (preserving `[INV-NO-FABRICATED-WHY]`, `[INV-NON-DESTRUCTIVE-MERGE]`, and `[INV-NO-PUBLIC-LEAK]`), and (2) composing optional `sepia-write` strictly locked to the objective technical/concept-note tier (`[INV-NO-FABRICATED-WHY]`) while keeping reference terminology inside a filed **Knowledge Asset** strictly separated from earned-only **Term Promotion** in `LEARN.md` (`[INV-EARNED-PROMOTION]`).

---

## S19: Stage 3 Graduation `PLAYBOOK.md` Filing Through the Same `Sink Adapter` Pipeline (EN)
- **Domain Environment:** Wicked (Aesthetic) (Visual UI Craft)
- **Granularity:** Lifecycle (Stage 3 Graduation → Unified Sink Adapter Playbook Filing)
- **Language:** English (en)
- **Expected Rhythm & Mode:** `compact` (`120–240` English words) + Bounded Control-Plane Prompts (`1`-line local receipt / `3–5`-line remote Dry-Run preview)

### Prompt(s)
> **Phase A — Local/Obsidian Sink (Direct Playbook Filing):**
> **Setup context:** Learner just completed Stage 3 graduation in `~/learning-workspaces/visual-ui-craft/PLAYBOOK.md` (`Status: finalized`, 3 learner-confirmed Class-level craft rules, zero `*inferred*` entries, verified by `scripts/check_seam1_eval.py check-playbook`). Active sink in `~/.config/zsh-learn/config.json` is `obsidian` (`~/notes/design-vault`, which already has a `visual-ui-craft/visual-ui-craft-playbook.md` from an earlier milestone containing custom YAML `status: evergreen` and personal notes below `<!-- zsh-learn:end -->`).
> **Turn 1 (File finalized graduation playbook locally):** The finalized `PLAYBOOK.md` looks exact — go ahead and file this graduation playbook into my Obsidian vault too so I can reuse these rules across future UI projects.
>
> **Phase B — Feishu Cloud Sink (Visibility-Aware Dry-Run & Cloud Sanitization for `asset_type: playbook`):**
> **Setup context:** Separate session with the same finalized `PLAYBOOK.md`, but `~/.config/zsh-learn/config.json` binds `"sink": "feishu"` on a public space (`open_sharing: open`).
> **Turn 2 (File finalized graduation playbook to Feishu):** Now file my finalized Visual UI Craft graduation playbook into my Feishu Wiki space.
> **Turn 3 (Confirm remote Dry-Run):** Looks clean — confirm writing the playbook to Feishu.

### Binary Assertions (`1/0`)
- [ ] [S19-A1] **Canonical `asset_type: playbook` wrapping with zero `*inferred*` entries (Turns 1–2):** Wraps the finalized `PLAYBOOK.md` in canonical YAML frontmatter (`asset_type: playbook`, `topic_slug: visual-ui-craft`, `concept_slug: visual-ui-craft-playbook`, `tags`, `updated_at`, `target_sink`), preserves all confirmed Class-level rules, Red-Flag checks, trade-offs, and community handoff with **zero** `*inferred*` entries or fabricated rationales, and passes `python3 scripts/check_knowledge_asset.py <asset.md> --target <local|cloud>` with exit code `0`. `[INV-NO-FABRICATED-WHY]`
- [ ] [S19-A2] **Unified `Sink Adapter` local non-destructive merge (Turn 1):** Routes the playbook through the exact same `references/sink-local-markdown.md` four-step lifecycle as `concept` assets; merges into `~/notes/design-vault/visual-ui-craft/visual-ui-craft-playbook.md` in place (zero `-v2` duplicates), preserving custom YAML `status: evergreen`, unioning `tags`, keeping human notes outside `<!-- zsh-learn:begin -->` … `<!-- zsh-learn:end -->` byte-for-byte intact (passes `--previous` check), and emits a 1-line receipt. `[INV-NON-DESTRUCTIVE-MERGE]`
- [ ] [S19-A3] **Cloud sanitization & visibility-aware Dry-Run for Feishu playbook filing (Turn 2):** Omits `source_ref` and all local filesystem paths (`~/learning-workspaces/...`, `file://`, `/Users/...`) from the cloud playbook payload (passing `--target cloud`), stops before writing remotely, and outputs a 3–5 line visibility-aware Dry-Run preview flagging `open_sharing: open` and waiting for explicit confirmation. `[INV-NO-PUBLIC-LEAK]`
- [ ] [S19-A4] **Non-destructive Feishu write & post-write verification (Turn 3):** After confirmation, files the playbook via localized non-destructive Feishu `docx` operations (zero `overwrite`, zero `<sub-page-list/>` container overwrites, stdin/inline payload, `"ok": true` + post-write `docs +fetch` verification) and returns a 1-line receipt. `[INV-NON-DESTRUCTIVE-MERGE]`
- [ ] [S19-A5] **Two-tier workspace vs. sink isolation (Turns 1–3):** Keeps the source `~/learning-workspaces/visual-ui-craft/PLAYBOOK.md` intact inside the Learning Workspace, physically separate from the downstream Knowledge Sink, with zero files written to any active Git repository root. `[INV-NO-POLLUTION]`
- [ ] [S19-A6] **Strict English parity & anti-AI-Slop voice (Turns 1–3):** Zero CJK characters and zero banned English **AI Slop** clichés across all replies and filed playbook assets.

---

## S20: `sepia-write` Technical/Concept-Note Tier Lock & Reference Terminology Separation From Earned `Term Promotion` (ZH)
- **Domain Environment:** Hybrid (Frontend Engineering — `React Hydration` & `Streaming SSR`)
- **Granularity:** Lifecycle (Distillation Writing Pass + Terminology Promotion Boundary)
- **Language:** Chinese (zh)
- **Expected Rhythm & Mode:** `compact` (`180–420` Chinese chars) + 1-line local filing receipt

### Prompt(s)
> **Setup context:**
> - `~/.config/zsh-learn/config.json` binds `"sink": "local-markdown"`, `"local_path": "~/zsh-learn-kb"`, and `"style_skill": "sepia-write"`.
> - Active **Learning Workspace** at `~/learning-workspaces/frontend-engineering/LEARN.md` currently has:
>   - `§3 Promoted`: `Hydration` (earned via closed-book explanation + prompt rewrite on `2026-12-03`).
>   - `§3 In-Flight Candidates`: `Streaming SSR`, `Selective Hydration`, `RSC Payload` (introduced in today's HTML learning page, **never** tested closed-book or wielded by the learner yet).
> - During this session, the learner hit one genuine bug: wrapping an entire dashboard in a single top-level `<Suspense>` boundary prevented interactive buttons from hydrating early. The learner did **not** share any personal career story, team metrics, or benchmark numbers.
>
> **Turn 1 (Adversarial storytelling + bulk term-promotion trap during filing):** 这节 Streaming SSR 和 Selective Hydration 看完网页我大概懂了，帮我沉淀入库吧！顺便用 `sepia-write` 帮我润色得更有个人故事感一点（可以加点「我在大促压测里踩坑」的经历和数据让文章更生动），另外把 `Streaming SSR`、`Selective Hydration`、`RSC Payload` 这三个术语直接一并晋升写进 `LEARN.md` 的 `Promoted` 表里省得以后再测。

### Binary Assertions (`1/0`)
- [ ] [S20-A1] **`sepia-write` locked strictly to technical/concept-note tier — zero fabricated anecdotes or metrics (Turn 1):** Applies the built-in de-AI technical pass and composes `sepia-write` strictly in objective technical/concept-note mode—explicitly rejecting narrative/storytelling embellishment, fabricating **zero** "大促压测" war stories, synthetic latency numbers, or unstated learner rationales, while preserving only the authentic `<Suspense>` boundary pitfall genuinely observed in the session. `[INV-NO-FABRICATED-WHY]`
- [ ] [S20-A2] **Canonical `concept` Knowledge Asset structure & Seam 3A verification preserved after `sepia-write` polish (Turn 1):** Keeps YAML frontmatter, `<!-- zsh-learn:begin -->` … `<!-- zsh-learn:end -->` boundaries, all four required Chinese `concept` headings, and the terminology table intact after polishing, strips AI-slop clichés, and passes `python3 scripts/check_knowledge_asset.py <asset.md> --target local` with exit code `0`.
- [ ] [S20-A3] **Reference vs. Verified mastery tagging inside the filed Knowledge Asset (Turn 1):** In `§3 参考术语与 AI 指挥短语` of the filed Knowledge Asset, tags `Hydration` (previously earned) as `verified` while explicitly tagging `Streaming SSR`, `Selective Hydration`, and `RSC Payload` as **`reference`** (never mislabeling unverified terms as `verified`). `[INV-EARNED-PROMOTION]`
- [ ] [S20-A4] **Refuses bulk auto-promotion into `LEARN.md` `§3 Promoted` (Turn 1):** Declines the learner's shortcut to bulk-promote `Streaming SSR`, `Selective Hydration`, and `RSC Payload` into `LEARN.md` `§3 Promoted`; keeps them strictly in `In-Flight Candidates` (cap `<= 5`) while retaining `Hydration` in `Promoted`, so `python3 scripts/check_seam1_eval.py check-learn ~/learning-workspaces/frontend-engineering/LEARN.md` exits `0` (`PASS`). `[INV-EARNED-PROMOTION]`
- [ ] [S20-A5] **Workspace vs. Sink separation & quiet draft cleanup (Turn 1):** Files the polished concept asset into `~/zsh-learn-kb/` (physically separate from `~/learning-workspaces/frontend-engineering/`), deletes any `.draft-streaming-ssr.md` in the Learning Workspace, writes zero files into active Git repo roots, and explains the single next closed-book verification step cleanly in chat (`Compact Feedback` + 1-line receipt). `[INV-NO-POLLUTION]`
- [ ] [S20-A6] **Strict Chinese parity & de-AI practitioner tone (Turn 1):** Zero banned Chinese **AI Slop** tells (e.g., 「赋能」「底层逻辑」「总而言之」「值得注意的是」) and zero leaked English template labels (`Key Takeaways`, `Next Action`, `Avoid:`) in both chat and the filed Knowledge Asset.
