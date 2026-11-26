---
template: plan@1.0.0
feature: 0001-todo-due-dates
spec_body_sha256: 4c57576cbd506d71b1155d536226030964b87a1a359e6a576d7445bf146efc10
created: 2026-11-26
updated: 2026-11-26
---

# Plan: To-do Due Dates

## Summary

Add an optional calendar date to each stored item, accept and validate `--due` on add, and render/filter dates in list. Keep the existing JSON store and argparse CLI, with a default value that lets existing rows load unchanged.

## Technical Context

| Item | Value |
|---|---|
| Languages and versions | Python 3.11+ [VERIFIED: README.md:3] |
| Key dependencies | Python standard library: argparse, dataclasses, json, datetime [VERIFIED: src/todo/cli.py:5-8; src/todo/store.py:5-8] |
| Storage | JSON file selected by `TODO_FILE` or `~/.todo.json`; rows are serialized from dataclasses [VERIFIED: src/todo/store.py:18-19, 32-35] |
| Testing tools | unittest; mypy [VERIFIED: README.md:11-12] |
| Target platform | Local command line [VERIFIED: README.md:3, 5-7] |
| Performance and scale limits | No explicit limits [ASSUMED] |

## Spec Gaps

None

## Constitution Check

| Principle | Result | Notes |
|---|---|---|
| P-01 | PASS | Preserve the add/list/done CLI paths and cover dated and undated flows in the unit suite. |
| P-02 | PASS | Keep annotations compatible with the configured mypy check. |
| P-03 | PASS | The design uses only the standard library. |
| P-04 | PASS | Add an optional field with a default so old JSON rows lacking it still load; retain ID, text, and done. [VERIFIED: src/todo/store.py:11-15, 26-35] |
| P-05 | PASS | Update README examples for `--due` and `--overdue` to match parser behavior. |

## Reuse / Existing Code

| Existing code | Reuse? | Reason |
|---|---|---|
| `Item` dataclass and `Store` JSON serialization [VERIFIED: src/todo/store.py:11-15, 22-35] | yes | Add optional date to the existing entity; `asdict` will persist it with other fields. |
| `Store.add` and item ID allocation [VERIFIED: src/todo/store.py:37-42] | yes | Extend the existing add operation to accept and store an optional due date. |
| argparse subcommands and `main` dispatch [VERIFIED: src/todo/cli.py:11-36] | yes | Add the option and filtering/display behavior within existing commands. |
| CLI test fixture and `run_cli` helper [VERIFIED: tests/test_cli.py:11-23] | yes | Extend existing command-level coverage with temporary JSON storage. |
| README command examples [VERIFIED: README.md:5-12] | yes | Update the documented interface and quality commands in place. |

## Architecture

The CLI parses `--due` as text, validates exact `YYYY-MM-DD` calendar dates using the standard library, and passes the validated ISO string to `Store.add`. `Item` owns the optional `due_date`; `Store` loads and saves it with the existing JSON row. For old rows, the dataclass default supplies `None`. The list command loads items once, optionally filters to unfinished items dated before the supplied `--today` date or, when omitted, the current local date, and renders the date for dated items. Invalid comparison dates are rejected before output. Empty results use the spec's no-matches outcome. No separate service or abstraction is needed.

## Boundaries

| Item | Value |
|---|---|
| Owns | Item due-date field, add date parsing/validation, list date rendering and overdue selection. |
| Does not own | Due-date editing/removal, reminders, notification delivery, storage location, or completion semantics. |
| Allowed dependencies | Existing `todo` package and Python standard library. |
| Re-plan when | Storage ceases to be local JSON, date/time-zone semantics change, or due-date editing/removal enters scope. |

## Decisions

| Decision | Reason | Alternatives rejected |
|---|---|---|
| Store an optional ISO calendar-date string in `Item.due_date`. | It is precise, locale-independent, and matches the required display format; old records can default to no date. | Store timestamps, which introduce time and timezone semantics not required by the spec. |
| Validate the supplied value before calling `Store.add`. | REQ-005 promises that invalid input creates no item. | Add first and validate later, which risks persisting invalid data. |
| Compare due dates against `--today` when supplied and otherwise the current local calendar date at list time. | REQ-004 and EC-03 define a deterministic override while preserving ordinary local-date behavior. | Compare UTC dates or stored timestamps. |
| Keep filtering and display in the existing CLI list branch. | The feature has one consumer and does not warrant a new abstraction. | Add a general query layer without a second use. |

## Data Model

Extend `Item` with `due_date: str | None = None`. Persist valid values as `YYYY-MM-DD`; absent dates are represented as `null` in newly serialized rows. Existing rows without the field load through the default. IDs, text, and done state remain unchanged. Completion state transitions remain as implemented by `Store.mark_done`.

## Interfaces & Contracts

- `todo add <text> [--due YYYY-MM-DD]`: `todo add --help` lists the optional `--due YYYY-MM-DD` argument. A valid calendar date is stored, and invalid or impossible values produce an error identifying the supplied value and expected format, exit with status 2, and save no item.
- `todo list`: dated rows include the date in `YYYY-MM-DD` form; undated rows keep the ordinary item display without a date. If no rows match, report that no items match.
- `todo list --overdue [--today YYYY-MM-DD]`: `todo list --help` lists both options. Show only unfinished rows with due date strictly earlier than the supplied comparison date, or today's local calendar date when `--today` is omitted. A due date equal to the effective comparison date, future dates, completed rows, and undated rows are excluded. Invalid or impossible `--today` values produce an error identifying the supplied value and expected format, exit with status 2, and leave stored items unchanged. Empty results report no matches.
- Existing `todo done <id>` behavior and item identifiers remain intact.

## File Plan

| Path | Action | Component |
|---|---|---|
| `src/todo/store.py` | modify | persistence |
| `src/todo/cli.py` | modify | command-line |
| `tests/test_cli.py` | modify | command-line |
| `README.md` | modify | documentation |
| `docs/sdd/0001-todo-due-dates/spec.md` | modify | specification |
| `docs/sdd/README.md` | modify | specification |
| `docs/sdd/0001-todo-due-dates/plan.md` | create | specification |

## Requirements Traceability

| ID | Component | Verification method | Check location |
|---|---|---|---|
| REQ-001 | command-line, persistence | test | `tests/test_cli.py`: add with valid date and inspect listed date |
| REQ-002 | command-line, persistence | test | `tests/test_cli.py`: add without date and list |
| REQ-003 | command-line | test | `tests/test_cli.py`: dated item appears in ordinary list in ISO form |
| REQ-004 | command-line | test | `tests/test_cli.py`: supplied-date and local-date overdue inclusion/exclusion boundary cases |
| REQ-005 | command-line | test | `tests/test_cli.py`: malformed and impossible due/comparison dates rejected; stored items unchanged |
| REQ-006 | command-line | test | `tests/test_cli.py`: empty ordinary and overdue lists report no matches |
| MN-01 | command-line | test | `tests/test_cli.py`: completed overdue item excluded |
| MN-02 | command-line | test | `tests/test_cli.py`: item due on the effective comparison date excluded |
| EC-01 | command-line | test | `tests/test_cli.py`: previous day and today boundary |
| EC-02 | persistence, command-line | test | `tests/test_cli.py`: undated item persists and is absent from overdue output |
| EC-03 | command-line | test | `tests/test_cli.py`: supplied-date override and local-date fallback, including equality boundary |
| EC-04 | persistence, command-line | test | `tests/test_cli.py`: repeated lists do not mutate due date or done state |
| EC-05 | command-line, persistence | test | `tests/test_cli.py`: exact calendar format accepted; malformed/impossible date rejected |
| EC-06 | command-line | test | `tests/test_cli.py`: empty and no-match list feedback |
| EC-07 | command-line | test | `tests/test_cli.py`: invalid `--today` date rejected without changing storage |

## Error Handling & Failure Modes

| Failure | Detection | User-visible result | Recovery |
|---|---|---|---|
| Malformed or impossible due date | Standard-library date parser rejects the value or exact format check fails | Error includes the supplied value and expected `YYYY-MM-DD` format; no item is created | Correct the value and retry |
| Malformed or impossible `--today` date | Standard-library date parser rejects the value or exact format check fails | Error includes the supplied value and expected `YYYY-MM-DD` format; stored items are unchanged | Correct the value and retry |
| No items match a list request | Filtered result is empty | Report that no items match the requested list | Add items or run ordinary list |

## Test Strategy

Extend the existing CLI tests using their temporary `TODO_FILE` fixture. Cover valid and omitted due dates, JSON reload compatibility for rows without the new field, ordinary rendering, malformed and impossible due/comparison date rejection without persistence or mutation (including exit status 2), command help for due-date, overdue, and comparison-date options, overdue inclusion and exclusion for all spec boundaries with a fixed comparison date and with the local-date default, no-match output, and repeated list non-mutation. Preserve add/list/done regression coverage. Run `PYTHONPATH=src python3 -m unittest discover -s tests` and `mypy src`.

## Rollout & Migration

No bulk migration is needed: older JSON rows omit the optional field and load with its default; new writes serialize the added field. Rollback to the previous binary may not understand rows containing the new key, so rollback compatibility must be handled by retaining the updated reader or restoring a pre-feature data backup. [VERIFIED: src/todo/store.py:29-35]

## Risks & Trade-offs

| Risk | Impact | Mitigation |
|---|---|---|
| A new JSON key may not be readable by an older binary. | Downgrade to the previous implementation can fail on newly saved data. | Document the compatibility boundary; retain the new reader or restore a pre-feature backup to roll back. |
| Local calendar date depends on the machine's configured timezone. | An item near midnight may move into or out of overdue results as the local date changes. | This matches the explicit spec; derive the comparison date locally at each list invocation. |

## Complexity Justification

None
