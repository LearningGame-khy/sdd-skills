---
template: review@1.0.0
feature: 0001-todo-due-dates
target: plan.md
lenses: [engineering, security, ux, qa]
scope_mode: hold
execution: parallel
max_rounds: 3
created: 2026-11-26
updated: 2026-11-26
---

# Review: 0001-todo-due-dates / plan.md

<!-- repeat: one block per round (at most 3) -->

## Round 1 (2026-11-26)

- **Target body SHA-256 (before this round):** 4ece467f6e26c30c7274ce46da1410ed90cc1e9abbfb31390ead9173a1ea5914

### Structural Pre-check

| Check | Result | Details |
|---|---|---|
| structure | PASS | `validate.sh docs/sdd/0001-todo-due-dates`: plan headings and sections match template. |
| traceability | PASS | `validate.sh docs/sdd/0001-todo-due-dates`: all 14 spec IDs are traced. |

### Premises

| # | Premise | Evidence in document | Status |
|---|---|---|---|
| 1 | Existing JSON rows can be read when the new optional field is absent. | “For old rows, the dataclass default supplies `None`.” | supported |
| 2 | Comparing to the machine's local calendar date matches the requested overdue behavior. | “Compare due dates against the current local calendar date at list time.” | supported |
| 3 | The feature does not need an explicit performance or capacity limit. | “No explicit limits [ASSUMED]” | unsupported |

### Lens Checklist

| Lens | Passed | Findings | Not applicable |
|---|---|---|---|
| engineering | 1–11 | - | - |
| security | 1, 3, 5, 7 | - | 2, 4, 6, 8, 9, 10 |
| ux | 2, 3, 4, 6, 9, 10 | 7 → R1-F1 | 1, 5, 8 |
| qa | 1, 2, 6–10 | - | 3–5 |

### Findings

- **R1-F1** [MINOR] (confidence: 9/10) `docs/sdd/0001-todo-due-dates/plan.md#Interfaces & Contracts` — The CLI contract promises a nonzero error for invalid input but leaves the exit status and command help unspecified → Specify help for the new options and define invalid-date exit status as 2, with tests for both. [ASK]
  - Lens: ux
  - Evidence: “with nonzero command failure and no saved item.”

### Dropped

None.

### Not Judged

None.

### Applied Changes

| Finding | Change made | Approval |
|---|---|---|
| R1-F1 | Specified that add/list help includes the new options, invalid dates exit with status 2, and the test strategy covers help and exit status. | D-01 |

## Decision Ledger

| ID | Findings | Decision | Proposed by | Status | Answer | Applied in |
|---|---|---|---|---|---|---|
| D-01 | R1-F1 | Specify CLI help and an explicit invalid-date exit status, then cover both in tests. | ux | approved | pilot pre-approval: recommended option | Round 1 |

## Summary

- Rounds run: 1 / 3 (stop reason: converged)
- Open findings: BLOCKER 0 · MAJOR 0 · MINOR 0
- Deferred decisions: None
- Final target body SHA-256: d6f8b664e80255a2c4753312ef0877fec85209da625449022b8082e56d859e6c

Gate: PASS
