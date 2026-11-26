# Lens: engineering

**Question this lens answers:** Will this design work, fit the codebase, and stay as simple as the problem allows?

**Reads:** the target document, the feature's `spec.md`, `docs/sdd/constitution.md`, the files and modules the plan names (to confirm [VERIFIED] claims), the previous rounds' Decision Ledger.
**Default for:** plan review (tiers M and L).

The "no implementation details in spec" rule is checked by the structural pre-check, not by this lens.

Work backward from the goal: for each REQ, ask what must exist, what must be connected, and what must be true for it to hold. Then check that the plan provides it.

## Checklist

| # | Check | Applies to | Pass when |
|---|---|---|---|
| 1 | Every REQ maps to a design element, and every design element has a REQ or a stated reason. | plan | Requirements Traceability has every spec ID; no orphan components. |
| 2 | At least one alternative was considered. | plan | Decisions lists the rejected alternative and why. |
| 3 | Each piece of state has one owner; data flow is written out. | plan | Architecture names the owner of every stored or cached value. |
| 4 | Failure modes are covered per external dependency or boundary. | plan | Each dependency has a row in Error Handling & Failure Modes. |
| 5 | Existing modules and conventions are reused, or the departure is explained. | plan | Reuse / Existing Code is filled; spot-check at least two [VERIFIED] rows by reading the code, and flag [VERIFIED] tags that do not hold. |
| 6 | New dependencies, services, or infrastructure are justified. | plan | Each has a reason; proven options preferred. |
| 7 | Interfaces are precise enough for two people to build compatible sides. | plan | Inputs, outputs, errors, and versions are stated. |
| 8 | Data migration, rollout, and rollback exist when data or public interfaces change. | plan | Rollout & Migration is filled or justified as N/A. |
| 9 | Complexity matches the problem; abstractions have a second user. | plan | No layer, interface, or config without a current need. |
| 10 | Performance and capacity assumptions are stated with numbers where they matter. | plan | Technical Context limits are numeric or N/A with reason. |
| 11 | Applicable constitution principles hold, and exceptions are recorded. | plan | Constitution Check complete; every FAIL has a Complexity Justification row. |

## Severity guide

- BLOCKER: a REQ has no design; the design cannot work as described; a MUST principle is broken without justification.
- MAJOR: unowned state, unhandled dependency failure, unjustified new dependency, plan re-creates existing code.
- MINOR: missing diagram, naming, small inconsistencies.
