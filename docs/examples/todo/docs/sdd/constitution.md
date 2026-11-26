---
template: constitution@1.0.0
version: 1.0.0
ratified: 2026-11-26
updated: 2026-11-26
---

# Project Constitution

## Purpose

These principles apply to every feature and change documented under `docs/sdd/` and take priority over any individual spec or plan.

## Project Context

| Item | Value |
|---|---|
| Product purpose | A tiny command-line to-do list. [VERIFIED: README.md:3] |
| Primary users | People managing a personal to-do list from a command line. [ASSUMED] |
| Languages and frameworks | Python 3.11+; standard library only. [VERIFIED: README.md:3] |
| Repository layout | `src/todo/` application package; `tests/` unit tests. [VERIFIED: command: find src tests -maxdepth 3 -type f] |
| Build, test, lint commands | `PYTHONPATH=src python3 -m unittest discover -s tests`; `mypy src`. [VERIFIED: README.md:11-12] |
| Shared vocabulary | A to-do entry is an item with an ID, text, and done state. [VERIFIED: src/todo/store.py:11-15] |

## Principles

| ID | Principle | Level | Rationale | Enforcement | Check |
|---|---|---|---|---|---|
| P-01 | The CLI add, list, and done workflows shall keep passing the automated unit test suite. | MUST | These are the documented user workflows and have regression tests. [VERIFIED: README.md:5-7; tests/test_cli.py:25-37] | test | `PYTHONPATH=src python3 -m unittest discover -s tests` |
| P-02 | Python source shall pass the repository type check. | MUST | A type check is an existing project quality gate. [VERIFIED: README.md:12] | typecheck | `mypy src` |
| P-03 | Runtime dependencies shall remain in the Python standard library unless an exception is approved. | SHOULD | The project documents a standard-library-only stack. [VERIFIED: README.md:3] | review | Review dependency changes against the standard-library-only policy. |
| P-04 | Changes to persisted to-do data shall preserve item IDs, text, and done state. | MUST | These fields define the stored item and are needed to keep existing user data meaningful. [VERIFIED: src/todo/store.py:11-15, 26-35] | review | Review data-format changes and their migration or compatibility behavior. |
| P-05 | User-facing command examples shall match the implemented CLI commands. | SHOULD | README documents `add`, `list`, and `done`, which are the available subcommands. [VERIFIED: README.md:5-7; src/todo/cli.py:11-19] | review | Review README command examples whenever the CLI changes. |

## Non-Automated Principles

| ID | Why it is not automated yet | Plan to automate |
|---|---|---|
| P-03 | No dependency policy lint or CI rule exists. [VERIFIED: command: find . -maxdepth 3 -type f \( -name 'pyproject.toml' -o -name 'setup.cfg' -o -name 'tox.ini' -o -name 'Makefile' -o -path '*/.github/workflows/*' -o -name 'requirements*.txt' \)] | Add a dependency allowlist check if dependency management is introduced. |
| P-04 | The current suite covers CLI persistence workflows but has no explicit stored-format compatibility check. [VERIFIED: tests/test_cli.py:25-37] | Add compatibility tests when the persisted format changes or gains migrations. |
| P-05 | No documentation command validation exists. [VERIFIED: command: find . -maxdepth 3 -type f \( -name 'pyproject.toml' -o -name 'setup.cfg' -o -name 'tox.ini' -o -name 'Makefile' -o -path '*/.github/workflows/*' -o -name 'requirements*.txt' \)] | Add a documentation check that runs or validates each documented CLI example. |

## Quality Gates

| Gate | Condition |
|---|---|
| Spec ready | No open `[NEEDS CLARIFICATION]` markers; every REQ has a scenario and a verification method |
| Review passed | `spec-review.md`, `plan-review.md`, or `change-review.md` ends with `Gate: PASS` (tiers M and L) |
| Plan ready | Constitution Check has no unexplained FAIL; every REQ appears in Requirements Traceability |
| Done | `verify-report.md` verdict is `passed` (after any Human Verification Results are recorded) |

## Exceptions Policy

Record the violated principle, the reason, and the simpler alternative that was rejected in plan.md under “Complexity Justification”; get user approval before proceeding with the exception.

## Amendment Log

| Version | Date | Type | Change | Affected features |
|---|---|---|---|---|
| 1.0.0 | 2026-11-26 | MAJOR | Initial version; principle proposal accepted (pilot pre-approval: recommended option). | – |
