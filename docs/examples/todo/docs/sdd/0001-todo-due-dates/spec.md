---
template: spec@1.0.0
feature: 0001-todo-due-dates
size: M
size_reason: Adds a persisted item attribute and changes the add and list command interfaces.
status: verified
created: 2026-11-26
updated: 2026-11-26
---

# To-do Due Dates

## Summary

People cannot currently see which to-do items are time-sensitive. This feature adds optional due dates and an overdue filter to the to-do commands. Users can identify overdue work while keeping ordinary lists useful.

## Problem & Goals

- **Problem:** People managing a personal to-do list cannot record or find items that are past their due date. How often this occurs and the time or missed-work cost are not currently measured.
- **Evidence:** The current documented add and list commands have no due-date option or overdue filter. [VERIFIED: README.md:5-7] User demand and the frequency or cost of missed deadlines have not been measured.
- **Existing workarounds:** Users can include a date in item text, but dates cannot be separately shown or filtered. [ASSUMED: inferred from the current command interface]
- **If we do nothing:** Users must inspect item text themselves and may miss overdue tasks.
- **Goals:** Let users attach an optional calendar due date when adding an item, see dates in ordinary lists, and list only overdue unfinished items.

## Users & Scenarios

### US-1: Add an item with a due date (Priority: P1)

As a person managing a to-do list, I want to set a due date when I add an item so that its deadline is recorded with the item.

- **Independent check:** Add an item with `todo add "submit report" --due 2026-11-20`, then list items and confirm the item and date are present.

### US-2: See due dates in the ordinary list (Priority: P1)

As a person reviewing my to-do list, I want dated items to show their due dates so that I can see their deadlines without opening item details.

- **Independent check:** List items containing one dated item and one item without a date, and confirm the dated item's date is visible.

### US-3: Find only overdue unfinished items (Priority: P1)

As a person managing deadlines, I want to filter the list to overdue unfinished items so that I can focus on work whose due date has passed.

- **Independent check:** With past-due unfinished, due-today, future-due, completed past-due, and undated items present, run `todo list --overdue` and check that only the past-due unfinished item appears.

## Requirements

### REQ-001: Accept an optional due date when adding an item

- **Statement:** When a user runs `todo add <text> --due YYYY-MM-DD` with a valid calendar date, the todo command shall create the item with that due date.
- **Serves:** US-1
- **Priority:** P1
- **Verification:** automated test
- **Scenarios:**
  - Given an empty to-do list, when the user adds text with a valid `--due YYYY-MM-DD` value, then the new item is saved with the specified due date.

### REQ-002: Allow items without due dates

- **Statement:** When a user runs `todo add <text>` without `--due`, the todo command shall create the item without a due date.
- **Serves:** US-1, US-2, US-3
- **Priority:** P1
- **Verification:** automated test
- **Scenarios:**
  - Given an empty to-do list, when the user adds an item without `--due`, then the item is created and has no due date.

### REQ-003: Show due dates in the ordinary list

- **Statement:** When a user runs `todo list`, the todo command shall show each listed item's due date when one is set.
- **Serves:** US-2
- **Priority:** P1
- **Verification:** automated test
- **Scenarios:**
  - Given a dated item, when the user runs `todo list`, then the item's due date is visible in `YYYY-MM-DD` form.

### REQ-004: Filter to overdue unfinished items using a selectable comparison date

- **Statement:** When a user runs `todo list --overdue` with `--today YYYY-MM-DD`, the todo command shall show only unfinished items whose due date is before the supplied valid calendar date; when `--today` is omitted, it shall use the current local calendar date.
- **Serves:** US-3
- **Priority:** P1
- **Verification:** automated test
- **Scenarios:**
  - Given unfinished items due before, on, and after a valid supplied date, plus completed and undated items, when the user runs `todo list --overdue --today YYYY-MM-DD`, then only unfinished items due before the supplied date are shown.
  - Given an overdue item relative to the machine's local date, when the user runs `todo list --overdue` without `--today`, then the item is shown using the current local date as the comparison date.

### REQ-005: Reject invalid due dates and comparison dates

- **Statement:** If a user supplies a `--due` or `--today` value that is not a valid `YYYY-MM-DD` calendar date, then the todo command shall reject the command, identify the invalid value, state the expected format, and leave the to-do list unchanged.
- **Serves:** US-1, US-3
- **Priority:** P1
- **Verification:** automated test
- **Scenarios:**
  - Given a to-do list, when the user runs `todo list --overdue --today` with a malformed or impossible calendar date, then the command identifies the invalid value, states the expected `YYYY-MM-DD` format, and leaves stored items unchanged.
  - Given a to-do list, when the user adds an item with a malformed or impossible `--due` date, then the command identifies the invalid value, states the expected `YYYY-MM-DD` format, and does not create the item.

### REQ-006: Report when a list has no matching items

- **Statement:** When a user runs `todo list` or `todo list --overdue` and no items match, the todo command shall report that no items match the requested list.
- **Serves:** US-2, US-3
- **Priority:** P1
- **Verification:** automated test
- **Scenarios:**
  - Given an empty list or a list with no overdue unfinished items, when the user runs the corresponding list command, then the command reports that no items match.

## Must Not

| ID | Statement | Related REQ | Verification |
|---|---|---|---|
| MN-01 | The todo command shall not show a completed item in the `--overdue` results. | REQ-004 | automated test |
| MN-02 | The todo command shall not show an item due on the effective comparison date in the `--overdue` results. | REQ-004 | automated test |

## Edge Cases

| ID | Category | Case | Related REQ | Status |
|---|---|---|---|---|
| EC-01 | Boundary | An item due today is not overdue; an item due the previous calendar day is overdue if unfinished. | REQ-004 | covered |
| EC-02 | Empty or missing input | An item with no due date remains valid and is omitted from overdue results. | REQ-002, REQ-004 | covered |
| EC-03 | Ordering and timing | The overdue comparison uses the supplied valid `--today` calendar date when present and otherwise uses the user's current local calendar date; a due date equal to the effective comparison date is not overdue. | REQ-004 | covered |
| EC-04 | Repetition and idempotency | Repeated list commands do not change due dates or item completion state. | REQ-003, REQ-004 | covered |
| EC-05 | Encoding/locale/precision | Dates are calendar dates in the exact `YYYY-MM-DD` format, not locale-dependent timestamps. | REQ-001, REQ-003, REQ-005 | covered |
| EC-06 | Empty or missing input | An ordinary or overdue list with no matching items reports that there are no matches. | REQ-006 | covered |
| EC-07 | Empty or missing input | A malformed or impossible `--today` value is rejected in `todo list --overdue` with the expected `YYYY-MM-DD` format identified, and stored items remain unchanged. | REQ-005 | covered |

- **Dismissed categories:** Concurrency — this single-user local CLI feature has no concurrent operation requirement; failure and timeout — no remote operation is introduced; permission and access — the feature uses the existing local list access model and adds no access control behavior.

## Key Entities

| Entity | Meaning | Relationships |
|---|---|---|
| To-do item | A user's task with text, completion state, and an optional due date. [VERIFIED: command: inspect the current item definition] | May have one due date; appears in ordinary lists and, when unfinished and past due, overdue lists. |
| Due date | The calendar date by which a to-do item is due. It is personal task data stored with the item and follows the item's existing retention and deletion lifecycle. | Belongs to one to-do item; compared with the supplied date for an overdue query when `--today` is present, and otherwise with the user's current local calendar date. |

## Success Metrics

N/A — this local CLI feature has no meaningful adoption or outcome metric: it runs without a service that can measure usage, and its promised command behavior is directly checked against the automated scenarios before release.

## Scope

- **In scope:** US-1 to US-3; optional due-date entry, display, overdue filtering, and an optional fixed comparison date for overdue filtering.
- **Out of scope:** Editing or removing a due date after adding an item — not requested.
  - Notifications or reminders — the request covers recording and listing due dates only.
- **Adjacent expectations:** Existing add, list, and done workflows continue to work with dated and undated items. [VERIFIED: README.md:5-7]

## Assumptions

- [ASSUMED] The current local calendar date determines whether an item is overdue when `--today` is omitted.
- [ASSUMED] Some users need due-date tracking to avoid missing time-sensitive tasks; user demand, frequency, and impact have not been measured.
- [ASSUMED] Due dates appear in `YYYY-MM-DD` form wherever the list displays them.
- [ASSUMED] A malformed or impossible date is rejected without adding an item.

## Readiness

| Dimension | Rating | Gap |
|---|---|---|
| Goal | Clear | - |
| Scope | Clear | - |
| Constraints | Clear | Existing to-do workflows remain supported; dates use the stated calendar-date format. |
| Acceptance | Clear | Each requested command behavior and invalid-date handling has an observable scenario. |

## Clarifications

None

## Open Questions

None

## Change History

| Change | Merged | Type | IDs affected |
|---|---|---|---|
| [0002-overdue-date-override](../0002-overdue-date-override/change.md) | 2026-11-26 | feature | REQ-004, REQ-005, MN-02, EC-03, EC-07 |
