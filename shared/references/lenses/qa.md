# Lens: qa

**Question this lens answers:** Can every promise in this document be checked, and will a failure be caught?

**Reads:** the target document, the feature's `spec.md` (when reviewing a plan), existing test locations named in the plan, the previous rounds' Decision Ledger.
**Default for:** spec and plan review (tiers M and L). Run this lens last when lenses run one after another, because other lenses' findings change what must be tested.

## Checklist

| # | Check | Applies to | Pass when |
|---|---|---|---|
| 1 | Every acceptance criterion is observable by someone other than the author. | spec, plan | Each REQ statement and scenario has a pass/fail outcome a tester could decide alone. |
| 2 | Every REQ names a verification method, and for plans, where the check lives. | spec, plan | Each REQ has a Verification line; in plans, Requirements Traceability has a method and location for each ID. |
| 3 | Every edge-case category was considered. | spec | Each category appears as an EC row or on the Dismissed categories line with a reason. |
| 4 | Unresolved edge cases and remaining clarification markers are listed as open items. | spec | Open Questions matches the markers; unresolved rows are counted. |
| 5 | Must Not items can be caught by a test or a named judgment. | spec | Each MN has a verification column value that is specific. |
| 6 | Error and empty states have expected outcomes. | spec, plan | Not only the happy path has scenarios. |
| 7 | Boundaries, concurrency, idempotency, and timeouts are addressed where relevant. | spec, plan | Covered by REQs or dismissed with reasons. |
| 8 | Test data and environment needs are identified. | plan | Test Strategy names fixtures, accounts, seeds, or states "none". |
| 9 | Checks that cannot be automated are flagged early. | spec, plan | They use method "manual" and will appear under Human Verification Needed. |
| 10 | Regression risk is named with the tests that guard it. | plan | Test Strategy lists existing tests to keep green. |

## Severity guide

- BLOCKER: a P1 requirement cannot be verified; an unresolved edge case blocks a P1 scenario.
- MAJOR: missing verification method; untestable Must Not; no error-path scenarios.
- MINOR: test naming, fixture detail.
