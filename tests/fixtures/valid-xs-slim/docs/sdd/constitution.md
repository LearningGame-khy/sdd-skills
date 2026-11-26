---
template: constitution@1.0.0
version: 1.0.0
ratified: 2026-11-26
updated: 2026-11-26
---

# Project Constitution

## Purpose

These principles apply to every feature and change under `docs/sdd/` and take priority over any single spec or plan. A plan that breaks one follows the Exceptions Policy below.

## Project Context

| Item | Value |
|---|---|
| Product purpose | `bm`, a tiny command-line bookmark manager [VERIFIED: README.md:3] |
| Primary users | One person managing their own bookmarks from a terminal or shell scripts [ASSUMED] |
| Languages and frameworks | Python 3, standard library only (argparse, sqlite3, unittest) [VERIFIED: README.md:3] [VERIFIED: src/bm/cli.py:3] [VERIFIED: src/bm/store.py:4] |
| Repository layout | `src/bm/` package (`cli.py`, `store.py`, `__main__.py`), `tests/` unittest suite [VERIFIED: src/bm/cli.py:1] [VERIFIED: tests/test_cli.py:1] |
| Build, test, lint commands | Tests: `python3 -m unittest discover -s tests` [VERIFIED: README.md:15]; type check: `mypy src` [VERIFIED: README.md:16]; no linter, no CI [VERIFIED: repository root listing] |
| Shared vocabulary | bookmark = stored URL with optional title and a numeric id shown by `bm list` [VERIFIED: src/bm/cli.py:31] |

## Principles

| ID | Principle | Level | Rationale | Enforcement | Check |
|---|---|---|---|---|---|
| P-01 | The unittest suite passes before any task is marked done | MUST | The suite is the only regression safety net | test | `python3 -m unittest discover -s tests` |
| P-02 | `src/` type-checks cleanly | MUST | Catches wrong argument and return types in a codebase without a linter | typecheck | `mypy src` |
| P-03 | Every user-visible CLI behavior (output, exit code, error message) has an automated test that runs the CLI entry function | MUST | Shell scripts depend on exact output | test | `python3 -m unittest discover -s tests` (tests in `tests/test_cli.py` call `bm.cli.main`) |
| P-04 | Standard library only; no third-party runtime dependencies | MUST | Install must stay copy-and-run | review | Reviewer checks imports in `src/` |
| P-05 | Existing databases keep working after an upgrade; schema changes are additive and applied automatically on open | MUST | Users' bookmarks must never be lost | review | Reviewer checks every schema change in `src/bm/store.py`; secondary: a test that opens an old-schema database |
| P-06 | Errors print `bm: <message>` to stderr and exit non-zero; normal output goes to stdout | SHOULD | Keeps output parseable by scripts | test | `python3 -m unittest discover -s tests` |

## Non-Automated Principles

| ID | Why it is not automated yet | Plan to automate |
|---|---|---|
| P-04 | No dependency manifest or import checker exists | Add a unittest that walks `src/` imports and fails on any module outside `sys.stdlib_module_names` |
| P-05 | Upgrade safety depends on the specific schema change | Keep a fixture database per released schema and a test that opens each one with the current code |

## Quality Gates

| Gate | Condition |
|---|---|
| Spec ready | No open `[NEEDS CLARIFICATION]` markers; every REQ has a scenario and a verification method |
| Review passed | `spec-review.md`, `plan-review.md`, or `change-review.md` ends with `Gate: PASS` (tiers M and L) |
| Plan ready | Constitution Check has no unexplained FAIL; every REQ appears in Requirements Traceability |
| Done | `verify-report.md` verdict is `passed` (after any Human Verification Results are recorded) |

## Exceptions Policy

A plan may break a principle only by recording the violation, the reason, and the simpler alternative that was rejected in `plan.md` Complexity Justification, and getting the user's approval before tasks are generated. MUST principles P-01 and P-02 have no exceptions.

## Amendment Log

| Version | Date | Type | Change | Affected features |
|---|---|---|---|---|
| 1.0.0 | 2026-11-26 | MAJOR | Initial version | – |
