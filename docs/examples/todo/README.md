# Example: todo (Codex)

A run of the skills with **OpenAI Codex** (codex-cli 0.167.0) on `todo`, a small command-line to-do list in Python. The skills were installed with `npx skills add LearningGame-khy/sdd-skills -a codex`, and each step ran in a fresh Codex session, so every step picked up its state from these documents alone.

| Folder | What happened |
|---|---|
| [constitution.md](docs/sdd/constitution.md) | `sdd-init`: five principles, two enforced by tools (tests, mypy) and three by review |
| [0001-todo-due-dates](docs/sdd/0001-todo-due-dates/) | Size `M` feature — `todo add --due`, due dates in `todo list`, `todo list --overdue` |
| [0002-overdue-date-override](docs/sdd/0002-overdue-date-override/) | Size `M` change — `--today YYYY-MM-DD` for the overdue filter, reviewed in three rounds, verified, and merged into 0001 |
| [0003-already-done-feedback](docs/sdd/0003-already-done-feedback/) | Size `XS` change — `todo done` on a finished item reports it instead of failing; written, tasked, implemented, and verified in four separate requests, with the shorter XS documents (195 lines in total) |

Highlights:

- **Parallel reviews.** Codex ran the review lenses as parallel subagents (`execution: parallel`). The spec review raised three MAJOR findings: empty-list output, guidance for invalid dates, and handling of personal data. The fixes were applied under the pilot's pre-approved answers ("recommended option").
- **Evidence per requirement.** The verify report ties each requirement to the test that exercises it. After the skills were updated during the run, re-verification withdrew two earlier gaps (tasks T006 and T007, now `skipped` with the reason). The feature ended `passed`.
- **One step per request.** After the skills were changed to stop after their own step, Codex stopped after each step and named the next one.
- **Shorter XS documents.** Change 0003 uses the size-tiered templates: sections for larger work are left out, and the task list has two tasks.
- **Sandbox commits.** Codex's default sandbox keeps `.git` read-only, so commits were made outside Codex; see the Codex notes in [Install](../../how-to/install.md).

The `todo` source code itself is not included; the documents reference it as it was during the run.
