---
template: review@1.0.0
feature: 0001-todo-due-dates
target: spec.md
lenses: [product, ux, security, qa]
scope_mode: hold
execution: parallel
max_rounds: 3
created: 2026-11-26
updated: 2026-11-26
---

# Review: 0001-todo-due-dates / spec.md

<!-- repeat: one block per round (at most 3) -->

## Round 1 (2026-11-26)

- **Target body SHA-256 (before this round):** 9b09cd3f0ef4bb8fd83ab0680874b379c3cf943529675869547b0be09443c3dc

### Structural Pre-check

| Check | Result | Details |
|---|---|---|
| structure | PASS | `validate.sh docs/sdd/0001-todo-due-dates`: headings and sections match template; SUMMARY fail=0 warn=0 pass=1 not-run=0. |

### Premises

| # | Premise | Evidence in document | Status |
|---|---|---|---|
| 1 | Users encounter time-sensitive items often enough to benefit from due dates. | “People cannot currently see which to-do items are time-sensitive.” | unsupported |
| 2 | Users currently use dates in item text as a workaround. | “Users can include a date in item text” | unsupported |
| 3 | Recording and filtering deadlines will help users avoid missing tasks. | “may miss overdue tasks” | unsupported |

### Lens Checklist

| Lens | Passed | Findings | Not applicable |
|---|---|---|---|
| product | 3, 4, 6, 8, 9, 10 | 1 → R1-F1; 2 → R1-F2; 5 → R1-F3 | 7 |
| ux | 1, 4, 6, 8, 9, 10 | 2 → R1-F4; 3 → R1-F5 | 5, 7 |
| security | 7 | 5 → R1-F6 | 1, 2, 3, 4, 6, 8, 9, 10 |
| qa | 1, 2, 3, 4, 5, 7 | 6 → R1-F4 | 8, 9, 10 |

### Findings

- **R1-F1** [MINOR] (confidence: 9/10) `docs/sdd/0001-todo-due-dates/spec.md#Problem & Goals` — The problem does not state how often users face this issue or the cost today → State that frequency and cost are not measured unless reliable evidence is available. [ASK]
  - Lens: product
  - Evidence: “People managing a personal to-do list cannot record or find items that are past their due date.”

- **R1-F2** [MINOR] (confidence: 7/10) `docs/sdd/0001-todo-due-dates/spec.md#Problem & Goals` — The command documentation establishes missing date support but not user need, workaround use, or reduced missed deadlines → Identify demand and impact as unmeasured assumptions. [ASK]
  - Lens: product
  - Evidence: “The current documented add and list commands have no due-date option or overdue filter.”

- **R1-F3** [MINOR] (confidence: 8/10) `docs/sdd/0001-todo-due-dates/spec.md#Success Metrics` — The N/A explanation does not state why a meaningful success metric cannot be defined → Explain that usage cannot be measured for this local tool and command behavior is checked before release. [ASK]
  - Lens: product
  - Evidence: “N/A — this small local CLI feature has no meaningful release metric; command behavior is directly verified by automated tests.”

- **R1-F4** [MAJOR] (confidence: 8/10) `docs/sdd/0001-todo-due-dates/spec.md#Requirements` — Empty ordinary and overdue list outcomes are not specified → Define a no-matches result and cover empty list cases. [ASK]
  - Lens: ux; qa duplicate
  - Evidence: “Given an empty to-do list”

- **R1-F5** [MAJOR] (confidence: 9/10) `docs/sdd/0001-todo-due-dates/spec.md#REQ-005` — Invalid-date guidance does not tell the user how to correct the input → Require the error to identify the invalid value, state the expected format, and confirm no item was created. [ASK]
  - Lens: ux
  - Evidence: “report that the due date is invalid.”

- **R1-F6** [MAJOR] (confidence: 7/10) `docs/sdd/0001-todo-due-dates/spec.md#Key Entities` — The spec does not identify due-date data as personal task data or state its lifecycle → Identify it as personal task data and say it follows the associated item's retention and deletion lifecycle. [ASK]
  - Lens: security
  - Evidence: “A user's task with text, completion state, and an optional due date.”

### Dropped

| Lens | Finding | Reason |
|---|---|---|
| qa | Missing empty-list expected outcome | Duplicate of UX finding R1-F4; merged into that finding. |

### Not Judged

None.

### Applied Changes

| Finding | Change made | Approval |
|---|---|---|
| R1-F1 | Stated that frequency and cost are not measured. | D-01 |
| R1-F2 | Identified user demand, workaround use, and impact as unmeasured; added the demand assumption. | D-02 |
| R1-F3 | Explained why no adoption or outcome metric applies to the local CLI and that behavior is checked before release. | D-03 |
| R1-F4 | Added REQ-006 and EC-06 for empty and no-match list results. | D-04 |
| R1-F5 | Specified invalid value, expected format, and no-item-created feedback. | D-05 |
| R1-F6 | Identified due dates as personal task data following the item's existing retention and deletion lifecycle. | D-06 |

## Decision Ledger

| ID | Findings | Decision | Proposed by | Status | Answer | Applied in |
|---|---|---|---|---|---|---|
| D-01 | R1-F1 | State frequency and cost are unmeasured. | product | approved | pilot pre-approval: recommended option | Round 1 |
| D-02 | R1-F2 | Identify demand, workaround use, and impact as unmeasured assumptions. | product | approved | pilot pre-approval: recommended option | Round 1 |
| D-03 | R1-F3 | Explain why a meaningful release metric cannot be defined. | product | approved | pilot pre-approval: recommended option | Round 1 |
| D-04 | R1-F4 | Specify empty and no-match list behavior. | ux | approved | pilot pre-approval: recommended option | Round 1 |
| D-05 | R1-F5 | Give actionable invalid-date recovery guidance. | ux | approved | pilot pre-approval: recommended option | Round 1 |
| D-06 | R1-F6 | Identify due-date data and document its lifecycle. | security | approved | pilot pre-approval: recommended option | Round 1 |

## Summary

- Rounds run: 1 / 3 (stop reason: converged)
- Open findings: BLOCKER 0 · MAJOR 0 · MINOR 0
- Deferred decisions: None
- Final target body SHA-256: 68a22607cd2d8308877626dfe56c8c4b70ff028757ea883187302f2d9997af53

Gate: PASS
