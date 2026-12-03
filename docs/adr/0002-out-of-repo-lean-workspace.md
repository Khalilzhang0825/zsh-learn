# Out-of-repo default Learning Workspace with single-file LEARN.md

By default, `zsh-learn` stores every persistent Learning Workspace outside the user's current working repository (under `~/learning-workspaces/<topic-slug>/`) and consolidates all ongoing learning state into a single `LEARN.md` console, generating `PLAYBOOK.md` and `aids/` strictly on demand (and zero files in Quick Mode).

## Considered Options

- **Repo-local multi-file workspace (e.g. `teach`'s 6–7 root files)**: Rejected because learners frequently trigger a learning session mid-project inside a production Git repository; scattering `MISSION.md`, `RESOURCES.md`, `GLOSSARY.md`, and `learning-records/` into the repo pollutes `git status` and creates file sprawl.
- **Hidden dotfile directory inside the current repo (e.g. `.learn/`)**: Rejected as the default because it still touches the user's repository unless they modify `.gitignore`. Only allowed when the learner explicitly opts in to storing files in the current folder.

## Consequences

- Zero pollution of active engineering or content repositories by default.
- Learners open one file (`LEARN.md`) to see their mission, Domain Environment diagnosis, graduated High-Leverage Terminology, corrected misconceptions, and verified sources.
- `PLAYBOOK.md` stays cleanly separated as a portable Stage 3 output that learners can copy straight into any future AI project.
