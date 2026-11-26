---
template: change@1.0.0
feature: 0002-overdue-date-override
target: 0001-todo-due-dates
change_type: feature
size: M
size_reason: Adds an optional argument to the public list command interface.
status: merged
created: 2026-11-26
updated: 2026-11-26
---

# Change: Override the overdue comparison date

## Intent

Allow scripts and tests to supply a fixed comparison date to `todo list --overdue`, while retaining the machine's local date as the default.

## Baseline

| Item | Value |
|---|---|
| Target spec | `docs/sdd/0001-todo-due-dates/spec.md` |
| Target body SHA-256 | 68a22607cd2d8308877626dfe56c8c4b70ff028757ea883187302f2d9997af53 |
| Highest IDs in target | REQ-006, MN-02, EC-06 |
| IDs involved | REQ-004, REQ-005, MN-02, EC-03, EC-07 |

## Behavior Analysis

- **Reproduce:** Given an item due on a chosen comparison date, when a script runs `todo list --overdue`, then the command uses the machine's local date and cannot hold the comparison date fixed through the command interface.
- **Expected:** REQ-004 shall allow `todo list --overdue --today YYYY-MM-DD` to compare against the supplied valid date, and shall continue to use the current local calendar date when `--today` is omitted.
- **Fault:** N/A — feature

## Added Requirements

None

## Modified Requirements

### REQ-004: Filter to overdue unfinished items using a selectable comparison date

- **Statement:** When a user runs `todo list --overdue` with `--today YYYY-MM-DD`, the todo command shall show only unfinished items whose due date is before the supplied valid calendar date; when `--today` is omitted, it shall use the current local calendar date.
- **Previous:** When a user runs `todo list --overdue`, the todo command shall show only items that are not done and whose due date is before the current local calendar date.
- **Reason:** Scripts and tests need to select a fixed comparison date so overdue boundary behavior is deterministic; ordinary use must retain the existing local-date default.
- **Serves:** US-3
- **Priority:** P1
- **Verification:** automated test
- **Scenarios:**
  - Given unfinished items due before, on, and after a valid supplied date, plus completed and undated items, when the user runs `todo list --overdue --today YYYY-MM-DD`, then only unfinished items due before the supplied date are shown.
  - Given an overdue item relative to the machine's local date, when the user runs `todo list --overdue` without `--today`, then the item is shown using the current local date as the comparison date.

### REQ-005: Reject invalid due dates and comparison dates

- **Statement:** If a user supplies a `--due` or `--today` value that is not a valid `YYYY-MM-DD` calendar date, then the todo command shall reject the command, identify the invalid value, state the expected format, and leave the to-do list unchanged.
- **Previous:** If a user supplies a `--due` value that is not a valid `YYYY-MM-DD` calendar date, then the todo command shall reject the command, identify the invalid value, state the expected format, and report that no item was created.
- **Reason:** The new comparison-date argument must reject malformed and impossible dates consistently with due-date input; the list command must not alter stored items.
- **Serves:** US-1, US-3
- **Priority:** P1
- **Verification:** automated test
- **Scenarios:**
  - Given a to-do list, when the user runs `todo list --overdue --today` with a malformed or impossible calendar date, then the command identifies the invalid value, states the expected `YYYY-MM-DD` format, and leaves stored items unchanged.
  - Given a to-do list, when the user adds an item with a malformed or impossible `--due` date, then the command identifies the invalid value, states the expected `YYYY-MM-DD` format, and does not create the item.

## Removed Requirements

None

## Other Spec Changes

| Operation | Section | ID | New content | Related REQ | Verification |
|---|---|---|---|---|---|
| modified | Must Not | MN-02 | The todo command shall not show an item due on the effective comparison date in the `--overdue` results. | REQ-004 | automated test |
| modified | Edge Cases | EC-03 | The overdue comparison uses the supplied valid `--today` calendar date when present and otherwise uses the user's current local calendar date; a due date equal to the effective comparison date is not overdue. | REQ-004 | automated test |
| added | Edge Cases | EC-07 | A malformed or impossible `--today` value is rejected in `todo list --overdue` with the expected `YYYY-MM-DD` format identified, and stored items remain unchanged. | REQ-005 | automated test |
| modified | Scope | - | **In scope:** US-1 to US-3; optional due-date entry, display, overdue filtering, and an optional fixed comparison date for overdue filtering. | REQ-004, REQ-005 | automated test |
| modified | Key Entities | - | The due date is compared with the supplied comparison date for an overdue query when present, and otherwise with the user's current local calendar date. | REQ-004 | automated test |
| modified | Assumptions | - | The current local calendar date determines whether an item is overdue when `--today` is omitted. | REQ-004 | automated test |

## Protected Behavior

| Behavior | Regression check | Task |
|---|---|---|
| The todo command shall continue to use the current local calendar date for `todo list --overdue` when `--today` is omitted. (REQ-004) | `CliTest.test_overdue_filter_boundaries_and_repeat_list_non_mutation` | T001 |
| The todo command shall continue to reject invalid `--due` dates without creating an item. (REQ-005) | `CliTest.test_invalid_due_date_is_rejected_without_saving` | T001 |

## Impact

- **Design notes:** Parse and validate the optional `--today` value as an exact ISO calendar date. Use it as the overdue cutoff when supplied; otherwise compute the local date at list invocation. Keep the overdue inclusion rule strictly before the cutoff.
- **Interfaces and stored data:** Add optional `--today YYYY-MM-DD` to the list command interface for deterministic overdue queries. No stored data changes.
- **Target plan.md rows affected:** Architecture; Decisions (overdue comparison date); Interfaces & Contracts (`todo list --overdue`); Error Handling & Failure Modes; Test Strategy.

| Path | Action | Component |
|---|---|---|
| `src/todo/cli.py` | modify | command-line |
| `tests/test_cli.py` | modify | command-line |
| `README.md` | modify | documentation |

## Merge Plan

- [x] verify-report verdict is `passed`
- [x] Baseline body hash still matches the target spec
- [x] No ID appears in two operations; every modified or removed ID exists in the target
- [x] Target spec sections updated: requirements, Other Spec Changes rows, Change History
- [x] Target plan.md rows listed under Impact marked `(superseded by <this folder>)` or updated; target plan and tasks hashes refreshed
- [x] Diff shown to the user: yes

## Merge Record

| Merged on | IDs merged | Approved by | Target |
|---|---|---|---|
| 2026-11-26 | REQ-004, REQ-005, MN-02, EC-03, EC-07 | pilot pre-approval: recommended option | `0001-todo-due-dates/spec.md#change-history` |
