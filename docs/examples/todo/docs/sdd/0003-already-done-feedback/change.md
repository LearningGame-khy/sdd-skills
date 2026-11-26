---
template: change@1.1.0
feature: 0003-already-done-feedback
target: 0001-todo-due-dates
change_type: bugfix
size: XS
size_reason: Small bug fix limited to repeated completion handling; no interface break or data migration.
status: verified
created: 2026-11-26
updated: 2026-11-26
---

# Change: Report repeated completion

## Intent

When an already completed item is marked done again, report that it is already done and leave the stored file unchanged.

## Baseline


| Item | Value |
|---|---|
| Target spec | `docs/sdd/0001-todo-due-dates/spec.md` |
| Target body SHA-256 | 4c57576cbd506d71b1155d536226030964b87a1a359e6a576d7445bf146efc10 |
| Highest IDs in target | REQ-006, MN-02, EC-07 |
| IDs involved | REQ-007, US-4 |

## Behavior Analysis


- **Reproduce:** Given an existing item whose `done` state is true, when the user runs `todo done <id>`, then today the CLI returns 0 without output and `Store.mark_done` saves the list again. [VERIFIED: src/todo/cli.py:77-80; src/todo/store.py:49-55]
- **Expected:** REQ-007: When a user runs `todo done <id>` for an item that is already done, the todo command shall print `todo: item <id> is already done` to standard output, exit with status 0, and leave the stored item unchanged.
- **Fault:** code does not match spec

## Added Requirements

### REQ-007: Report when an item is already done

- **Statement:** When a user runs `todo done <id>` for an item that is already done, the todo command shall print `todo: item <id> is already done` to standard output, exit with status 0, and leave the stored item unchanged.
- **Serves:** US-4
- **Priority:** P2
- **Verification:** automated test
- **Scenarios:**
  - Given an item that is already done, when the user runs `todo done <id>`, then the command prints `todo: item <id> is already done` to standard output, exits 0, and preserves the file byte-for-byte.

## Other Spec Changes

| Operation | Section | ID | New content | Related REQ | Verification |
|---|---|---|---|---|---|
| added | Users & Scenarios | US-4 | As a person managing a to-do list, I want repeated completion commands to confirm the item is already done so that I know no further action is needed. | REQ-007 | automated test |

## Protected Behavior


| Behavior | Regression check | Task |
|---|---|---|
| The todo command shall continue to mark an unfinished item done and show it as completed in `todo list`. | `CliTest.test_done` | T001 |

## Impact


- **Design notes:** In the done branch, distinguish a found item that was already completed before marking it, print the requested message to stdout for that case, and avoid saving the list. [VERIFIED: src/todo/cli.py:77-80; src/todo/store.py:49-55]
- **Interfaces and stored data:** No command syntax or stored data changes; the repeated command gains user-visible output, and the stored file remains byte-identical.
- **Target plan.md rows affected:** Interfaces & Contracts (`todo done <id>`); Test Strategy; existing `Store.mark_done` completion behavior.

| Path | Action | Component |
|---|---|---|
| `src/todo/cli.py` | modify | command-line |
| `src/todo/store.py` | modify | persistence |
| `tests/test_cli.py` | modify | command-line |

## Merge Record

| Merged on | IDs merged | Approved by | Target |
|---|---|---|---|
| Not merged | REQ-007, US-4 | Not applicable — merge not performed in write mode | `0001-todo-due-dates/spec.md#change-history` |
