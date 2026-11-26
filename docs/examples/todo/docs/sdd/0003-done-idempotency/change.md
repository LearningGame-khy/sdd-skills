---
template: change@1.0.0
feature: 0003-done-idempotency
target: 0001-todo-due-dates
change_type: bugfix
size: XS
size_reason: Defines a clearer response for repeated completion commands without changing command syntax or stored data.
status: draft
created: 2026-11-26
updated: 2026-11-26
---

# Change: Report already completed items

## Intent

Make repeated `todo done <id>` commands report that the item is already done while succeeding without modifying the list.

## Baseline

| Item | Value |
|---|---|
| Target spec | `docs/sdd/0001-todo-due-dates/spec.md` |
| Target body SHA-256 | 4c57576cbd506d71b1155d536226030964b87a1a359e6a576d7445bf146efc10 |
| Highest IDs in target | REQ-006, MN-02, EC-07 |
| IDs involved | REQ-007, US-4 |

## Behavior Analysis

- **Reproduce:** Given an item that is already done, when a user runs `todo done <id>` for its ID, then today the command exits successfully without output. [VERIFIED: src/todo/cli.py:53-57]
- **Expected:** The command shall report `todo: item <id> is already done` to standard output, exit with status 0, and leave the file unchanged.
- **Fault:** code does not match the requested behavior; the existing spec does not define repeated completion feedback.

## Added Requirements

<!-- repeat: one block per added requirement -->

### REQ-007: Report when an item is already done

- **Statement:** When a user runs `todo done <id>` for an item that is already done, the todo command shall print `todo: item <id> is already done` to standard output, exit with status 0, and leave the to-do list unchanged.
- **Serves:** US-4
- **Priority:** P1
- **Verification:** automated test
- **Scenarios:**
  - Given an item that is already done, when the user runs `todo done <id>`, then the command prints the specified message to standard output, exits 0, and does not change the file.

## Modified Requirements

None

## Removed Requirements

None

## Other Spec Changes

| Operation | Section | ID | New content | Related REQ | Verification |
|---|---|---|---|---|---|
| added | Users & Scenarios | US-4 | As a person managing a to-do list, I want repeated completion commands to tell me an item is already done so that I know the command succeeded without changing the list. Independent check: mark an item done, record the file bytes, run `todo done <id>` again, and confirm the message, successful exit, and identical file bytes. | REQ-007 | automated test |
| modified | Scope | - | In scope: existing add, list, and done workflows continue to work with dated and undated items; repeating `todo done <id>` on a completed item prints the already-done message, exits 0, and leaves the list unchanged. | REQ-007 | automated test |

## Protected Behavior

| Behavior | Regression check | Task |
|---|---|---|
| The todo command shall continue to mark an unfinished item done when `todo done <id>` is run. (REQ-007) | `CliTest.test_done` in `tests/test_cli.py` [VERIFIED: tests/test_cli.py:128-132] | TBD |
| The todo command shall continue to report an unknown item ID as an error. (REQ-007) | `CliTest.test_done_unknown_id` in `tests/test_cli.py` [VERIFIED: tests/test_cli.py:134-138] | TBD |

## Impact

- **Design notes:** Check the item's current completion state before writing. For an already-done item, print the exact message to standard output and return 0 without saving. Preserve unknown-ID handling and the first completion transition. [VERIFIED: src/todo/cli.py:53-57; src/todo/store.py:49-55]
- **Interfaces and stored data:** Output for repeated `done` commands is clarified; command syntax and stored data do not change.
- **Target plan.md rows affected:** Interfaces & Contracts row `todo done <id>`; Test Strategy's done regression coverage.

| Path | Action | Component |
|---|---|---|
| `src/todo/cli.py` | modify | command-line |
| `src/todo/store.py` | modify | persistence |
| `tests/test_cli.py` | modify | command-line |
| `README.md` | modify | documentation |

## Merge Plan

- [ ] verify-report verdict is `passed`
- [ ] Baseline body hash still matches the target spec
- [ ] No ID appears in two operations; every modified or removed ID exists in the target
- [ ] Target spec sections updated: requirements, Other Spec Changes rows, Change History
- [ ] Target plan.md rows listed under Impact marked `(superseded by <this folder>)` or updated; target plan and tasks hashes refreshed
- [ ] Diff shown to the user: not yet

## Merge Record

| Merged on | IDs merged | Approved by | Target |
|---|---|---|---|
| Not merged | - | Not merged | `0001-todo-due-dates/spec.md#change-history` |
