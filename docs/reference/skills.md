# Skills

Each skill is a folder with `SKILL.md` plus `assets/` (templates), `references/` (conventions, lenses), and `scripts/`. Every skill follows `references/conventions.md`.

| Skill | Use when | Reads | Writes | Status after |
|---|---|---|---|---|
| `sdd-init` | A project starts using SDD, or its principles change | README, build, CI, lint and test setup | `docs/sdd/constitution.md`, `docs/sdd/README.md` | – |
| `sdd-specify` | A new feature is requested | the request, constitution, related specs | worktree `.worktrees/NNNN-<summary>/` on `sdd/NNNN-<summary>`; `NNNN-<summary>/spec.md`; index | `draft` |
| `sdd-clarify` | The spec has `[NEEDS CLARIFICATION]` markers, unresolved edge cases, or Readiness gaps | `spec.md` or `change.md` | Clarifications and affected sections | `clarified` |
| `sdd-review` | Sizes `M`/`L` before planning and before tasks, or on request | target document, constitution, lens files, earlier decisions | `spec-review.md`, `plan-review.md`, or `change-review.md`; approved edits to the target | `spec-reviewed` / `plan-reviewed` (on `Gate: PASS`) |
| `sdd-plan` | The spec is ready | `spec.md`, constitution, the codebase | `plan.md` (optionally `data-model.md`, `contracts/`) | `planned` |
| `sdd-tasks` | The plan (or a change) is ready | `spec.md` + `plan.md`, or `change.md` | `tasks.json` | `tasked` |
| `sdd-implement` | Tasks exist | `tasks.json`, spec, plan | code, task status, `understandingCheck` | `implementing` |
| `sdd-verify` | Implementation is done, or a human reports manual check results | everything in the folder, the code, test output | `verify-report.md`, gap tasks in `tasks.json` | `verified` / `needs-human` / `implementing` |
| `sdd-change` | An existing feature needs a fix or change; or a verified change is ready to merge | target `spec.md` and `plan.md` | `NNNN-<summary>/change.md`; on merge, the target spec, plan, and index | `draft`; `merged` after merging |

## Where each skill runs

| Skill | Runs in |
|---|---|
| `sdd-init` | creates `.worktrees/constitution/` (branch `sdd/constitution`) |
| `sdd-specify`, `sdd-change` (write) | starts from the main checkout and creates `.worktrees/NNNN-<summary>/` (branch `sdd/NNNN-<summary>`) |
| all other skills, and `sdd-change` (merge) | the feature's worktree; anywhere else they print the worktree path and stop |

Merging a branch into `main` is always done by you. Parallel features each have their own worktree.

## Flows by size

| Size | Typical work | Flow |
|---|---|---|
| `XS` | Bug fix or small tweak in one module; messages and output of the fix may change, no new options, no data migration | change → tasks → implement → verify |
| `S` | Small new feature or change that only adds (new commands, options, fields) and keeps existing use working | specify → plan → tasks → implement → verify |
| `M` | Normal feature, multi-module work, or a change that breaks existing use or migrates stored data | S + clarify (if needed) + review of spec and plan + understanding check |
| `L` | Multi-module, multi-week, or security, money, or personal data | M with larger review lens sets |

## Review lenses

| Lens | Question | Default |
|---|---|---|
| `product` | Right problem, right scope, measurable outcome? | spec and change, `M` and `L` |
| `engineering` | Will the design work, fit the codebase, and stay simple? | plan, `M` and `L` |
| `qa` | Can every promise be checked, and will a failure be caught? | spec, change, and plan, `M` and `L` |
| `security` | Who can do what, and what leaks if it fails? | plan at `L`; any size touching auth, money, personal data, or untrusted input |
| `ux` | Can the user succeed, understand failures, and recover? | spec at `L`; `M` when a UI, CLI, or public API changes |
