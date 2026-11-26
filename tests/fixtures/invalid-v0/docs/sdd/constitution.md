---
template: constitution@1.0.0
version: 1.0.0
ratified: 2026-11-02
updated: 2026-11-02
---

# Project Constitution

## Purpose

These principles apply to every feature and change under `docs/sdd/` for the `bm` bookmark manager. When a spec or plan disagrees with this file, this file wins unless the plan records an approved exception (see Exceptions Policy).

## Project Context

| Item | Value |
|---|---|
| Product purpose | `bm` is a small local command-line bookmark manager: add, list, and remove URL bookmarks from a terminal. |
| Primary users | Developers who live in a terminal and keep a personal bookmark collection (hundreds to a few thousand entries). Single user, single machine. |
| Languages and frameworks | Python 3.12, standard library only at runtime (`argparse`, `sqlite3`) [ASSUMED]; dev tools: pytest, ruff, mypy [ASSUMED] |
| Repository layout | `src/bm/cli.py` (argument parsing, commands), `src/bm/store.py` (SQLite access), `src/bm/render.py` (terminal output), `tests/` (pytest) [ASSUMED] |
| Build, test, lint commands | `pytest -q`; `ruff check . && ruff format --check .`; `mypy --strict src` [ASSUMED] |
| Shared vocabulary | bookmark = one saved URL with an integer id and optional title; collection = all bookmarks in one database file; command = one `bm <subcommand>` invocation |

## Principles

| ID | Principle | Level | Rationale | Enforcement | Check |
|---|---|---|---|---|---|
| P-01 | Every behavior change ships with pytest tests that fail without the change. | MUST | The tool has no QA team; tests are the only safety net. | test | `pytest -q` in CI |
| P-02 | All code under `src/` passes strict type checking. | MUST | Catches None/int confusion around ids and rows early. | typecheck | `mypy --strict src` |
| P-03 | All code passes lint and format checks. | MUST | Keeps diffs small and reviews about behavior. | lint | `ruff check . && ruff format --check .` |
| P-04 | The runtime depends on the Python standard library only. | MUST | `pipx install` must work offline and stay small. | test | `tests/test_packaging.py::test_no_runtime_dependencies` (reads `pyproject.toml`) |
| P-05 | Every schema change is a numbered migration with an upgrade test from the previous schema version, and every command runs in a single transaction. | MUST | Users' bookmark files are irreplaceable personal data. | review | Plan review checklist; `tests/test_migration.py` per migration |
| P-06 | Exit status is 0 on success, 1 on a runtime error (for example an unknown id), 2 on a usage error; error text goes to stderr. | MUST | Scripts and shell pipelines depend on `bm` exit codes. | test | `tests/test_cli_contract.py` |

## Prose-Only Principles

| ID | Why it is not automated yet | Plan to automate |
|---|---|---|
| P-05 | "Single transaction per command" cannot be checked by a linter; migration tests exist only when the author writes them. | Add a test that lists migration files and fails when a migration has no matching `test_upgrade_to_v<N>` test. |

## Quality Gates

| Gate | Condition |
|---|---|
| Spec ready | No open `[NEEDS CLARIFICATION]` markers; every REQ has at least one scenario |
| Review passed | Latest `review.md` ends with `Gate: PASS` (tiers M and L) |
| Plan ready | Constitution Check has no unexplained FAIL; every REQ appears in Requirements Traceability |
| Done | `verify-report.md` status is `passed` |

## Exceptions Policy

A plan may break a principle only when it records the violation, the reason, and the simpler alternative that was rejected in `plan.md` "Complexity Justification", and the user approves it. The approval (the user's actual words and the date) is recorded in the same row. A MUST principle cannot be broken for size XS work; such work is re-tiered to S or larger.

## Amendment Log

| Version | Date | Type | Change | Affected features |
|---|---|---|---|---|
| 1.0.0 | 2026-11-02 | MAJOR | Initial version | – |
