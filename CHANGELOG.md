# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/). Changes to template structure raise at least the minor version.

## [Unreleased]

## [0.3.0] - 2026-11-26

### Changed

- Shorter documents for small work. Template sections that only matter for larger work are marked `<!-- tiers: M, L -->` (or `S, M, L`) and are left out for smaller sizes; they can be added back with the same heading when needed. Templates `spec`, `plan`, `change`, `verify-report`, and `tasks` move to version 1.1.0. Documents written with 1.0.0 templates still validate.
- `tasks.json`: `dependsOn` and `parallel` are optional; `validate.sh` computes the waves. Short arrays go on one line, and size XS work usually needs one to three tasks.
- Size tiers judge interface changes by compatibility: new options or changed messages no longer push work to `M`; only breaking an existing interface or migrating stored data does.
- Measured: the XS example (`bm` 0002) shrinks from 319 to 188 lines; with Codex, one request came to 195 lines as XS, against 248 when it was sized M under the old rule. For an S feature, spec, plan, and verify report shrink by about a quarter, and reviews are skipped as before.
- The `todo` example's change 0003 now shows a complete XS run with the shorter documents.

### Added

- Validator checks: a change must change at least one requirement or spec item (unless it is a refactor), and a `NEEDS-HUMAN` result requires the Human Verification section.

## [0.2.0] - 2026-11-26

### Changed

- Every skill now does one step and stops: it names the next step but never starts another sdd-* skill unless the user asks. Pre-approved answers to questions are not a request to continue (found when Codex ran a whole change flow in one request).
- The verify report template gains an "Unrelated changes in the range (not gaps)" line under Scope Drift.
- README shortened to an overview; installation, updating, usage, reference, and design notes moved to `docs/` (tutorials, how-to guides, reference, explanation).
- The complete `bm` run moved from `tests/fixtures/` to `docs/examples/bm/` and is now the reference example for the tests.
- New example `docs/examples/todo`, produced with OpenAI Codex, and Codex notes in the install guide (read-only `.git` in the default sandbox).
- Release archives include `docs/`, so the README links work offline.

### Fixed

- `sdd-verify` no longer reports the SDD documents themselves (`docs/sdd/`) or files from unrelated commits in the range as scope drift; unrelated changes are listed separately.
- Re-running `sdd-verify` closes earlier gaps: their tasks become `done` or `skipped` with the reason.
- The validator no longer warns that a review is stale after a change was merged into the reviewed spec, and ignores `skipped` tasks when checking parallelism and file scope.
- Release archives are now byte-identical across machines: file modes are fixed (644, or 755 for `.sh`) instead of following the local umask. Shell scripts also keep their executable bit when unzipped with tools that honor it.

## [0.1.0] - 2026-11-26

### Added

- Nine skills: `sdd-init`, `sdd-specify`, `sdd-clarify`, `sdd-review`, `sdd-plan`, `sdd-tasks`, `sdd-implement`, `sdd-verify`, `sdd-change`.
- Templates (version 1.0.0): constitution, feature index, spec, change, plan, review, tasks (`tasks.json` with JSON Schema), verify report.
- Shared conventions: output layout under `docs/sdd/NNNN-<summary>/`, ID rules, EARS requirements, size tiers (XS, S, M, L), status values, body hashes, evidence tags.
- Review lenses: product, engineering, qa, security, ux.
- Scripts: `next-number.sh`, `hash.sh`, `validate.sh`.
- Claude Code plugin marketplace (`sdd@sdd-skills`) and `npx skills` support.

[Unreleased]: https://github.com/LearningGame-khy/sdd-skills/compare/v0.3.0...HEAD
[0.3.0]: https://github.com/LearningGame-khy/sdd-skills/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/LearningGame-khy/sdd-skills/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/LearningGame-khy/sdd-skills/releases/tag/v0.1.0
