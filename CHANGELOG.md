# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/). Changes to template structure raise at least the minor version.

## [Unreleased]

## [0.1.0] - 2026-11-26

First public release.

### Added

- **Nine skills** following the open Agent Skills format, for Claude Code, Codex, and other agents: `sdd-init`, `sdd-specify`, `sdd-clarify`, `sdd-review`, `sdd-plan`, `sdd-tasks`, `sdd-implement`, `sdd-verify`, `sdd-change`. Each skill does one step, names the next one, and stops; pre-approved answers are not a request to continue.
- **Worktree workflow.** All SDD work happens on a feature branch `sdd/NNNN-summary` in its own worktree `.worktrees/NNNN-summary/`, never on the base branch, so features can run in parallel. `sdd-specify`, `sdd-change`, and `sdd-init` create the worktree; later skills check that they run inside it. Merging into the base branch is left to the user, and so is resolving number collisions between parallel branches (the validator warns about duplicates).
- **Fixed templates** (version 1.1.0) under `docs/sdd/NNNN-summary/`: constitution, generated feature index, spec, change, plan, review (`spec-review.md`, `plan-review.md`, `change-review.md`), `tasks.json` with JSON Schema, and verify report.
- **Size tiers** XS, S, M, L. Smaller sizes skip clarification, reviews, and the understanding check, and template sections marked for larger work (`<!-- tiers: M, L -->`) are left out, so XS and S documents stay short. Size is judged by compatibility: only breaking an existing interface or migrating stored data makes work M.
- **Conventions** shared by every skill: output layout, permanent IDs, EARS requirements with scenarios and verification methods, spec-versus-plan boundary, status values, body hashes that ignore frontmatter, evidence tags, deferred review decisions carried into later steps.
- **Review lenses** product, engineering, qa, security, and ux, with checklists, severity and confidence, a decision ledger, at most three rounds, and a final `Gate:` line.
- **Changes as deltas.** `sdd-change` writes only the added, modified, and removed requirements plus the behavior to protect, and merges a verified change back into the original spec with a Change History row.
- **Verification with evidence.** `sdd-verify` proves each requirement clause by clause, asks a human only when the documents call for a manual check, records human results across re-runs, turns gaps into tasks, and closes earlier gaps on re-verification.
- **Scripts** shipped in every skill: `validate.sh` (structure, table columns read by name, IDs, EARS shape, traceability, task graph, verdict versus evidence, status cross-checks, duplicate numbers, stale index), `index.sh` (generated feature index, also used to resolve merge conflicts in it), `scope.sh` (files changed on the feature branch since the merge-base, against the plan; unplanned files are decided by the user), `worktree.sh`, `next-number.sh`, and `hash.sh`.
- **Distribution:** Claude Code plugin marketplace (`sdd@sdd-skills`), `npx skills`, and a reproducible release archive with `SHA256SUMS`.
- **Documentation** under `docs/`: tutorial, how-to guides (install, update, change a feature, contribute), reference (skills, artifacts, validator), design principles, and two complete example runs (`bm` with Claude Code, `todo` with Codex).

[Unreleased]: https://github.com/LearningGame-khy/sdd-skills/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/LearningGame-khy/sdd-skills/releases/tag/v0.1.0
