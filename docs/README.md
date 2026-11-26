# sdd-skills documentation

The documentation has four parts: **tutorials** teach by walking through a run, **how-to guides** solve one task, **reference** states the facts, and **explanation** covers the reasoning behind the design.

---

## Tutorials

- [Your first feature](tutorials/your-first-feature.md) — set up a project and take one feature from request to verified code

## How-to guides

- [Install](how-to/install.md) — Claude Code (personal, team, organization), other agents, offline
- [Update](how-to/update.md) — update on each install channel; the skills never update themselves
- [Change an existing feature](how-to/change-an-existing-feature.md) — fix a bug or change behavior with `sdd-change`, then merge it into the original spec
- [Contribute](how-to/contribute.md) — repository layout, shared files, tests, and releases

## Reference

- [Skills](reference/skills.md) — the nine skills, when each one runs, what it reads and writes
- [Artifacts](reference/artifacts.md) — the `docs/sdd/` layout, file names, IDs, size tiers, and status values
- [Validator](reference/validator.md) — what `validate.sh` checks, its output, and exit codes

The full rules every skill follows are in `references/conventions.md` inside each installed skill (source: [shared/references/conventions.md](../shared/references/conventions.md)).

## Explanation

- [Design principles](explanation/design.md) — fixed templates, checks over prose, specs that stay current, read-only reviews, and the projects that inspired them

## Examples

- [bm](examples/bm/) — a complete run on a small Python CLI: one size-M feature with reviews, plan, tasks, and verification, then a size-XS change merged back into the spec
- [todo](examples/todo/) — the same workflow run with OpenAI Codex: a size-M feature, a size-M change merged back into the spec, and a size-XS change left at draft
