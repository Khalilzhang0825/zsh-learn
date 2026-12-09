# Out-of-repo default Learning Workspace with single-file LEARN.md

**Status:** Superseded by [ADR-0006](0006-visual-first-picture-book-learning.md)

By default, `zsh-learn` stores every persistent Learning Workspace outside the user's current working repository (under `~/learning-workspaces/<topic-slug>/`) and consolidates all ongoing learning state into a single `LEARN.md` console, generating `PLAYBOOK.md` and `aids/` strictly on demand (and zero files in Quick Mode).

## Considered Options

- **Repo-local multi-file workspace (e.g. `teach`'s 6–7 root files)**: Rejected because learners frequently trigger a learning session mid-project inside a production Git repository; scattering `MISSION.md`, `RESOURCES.md`, `GLOSSARY.md`, and `learning-records/` into the repo pollutes `git status` and creates file sprawl.
- **Hidden dotfile directory inside the current repo (e.g. `.learn/`)**: Rejected as the default because it still touches the user's repository unless they modify `.gitignore`. Only allowed when the learner explicitly opts in to storing files in the current folder.

## Consequences

- Zero pollution of active engineering or content repositories by default.
- In workspace-sandboxed harnesses (such as Codex `workspace-write` or restricted IDE file tools) where writing outside the current directory is blocked, the skill must never fail silently or dump files at the repo root; instead, on first persistence it offers a 1-line choice between an isolated local `.learn/<topic-slug>/` subfolder (reminding the user to add `.learn/` to `.gitignore`) or staying in zero-file Quick Mode with a copyable `LEARN.md` snapshot at session end. Session resumption checks both `~/learning-workspaces/<topic-slug>/LEARN.md` and `./.learn/<topic-slug>/LEARN.md`.
- Learners open one file (`LEARN.md`) to see their mission, Domain Environment diagnosis, graduated High-Leverage Terminology, corrected misconceptions, and verified sources.
- `PLAYBOOK.md` stays cleanly separated as a portable Stage 3 output that learners can copy straight into any future AI project.
