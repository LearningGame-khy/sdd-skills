---
template: plan@1.1.0
feature: {{NNNN-summary}}
spec_body_sha256: {{HASH_OR_unknown}}
created: {{YYYY-MM-DD}}
updated: {{YYYY-MM-DD}}
---

# Plan: {{FEATURE_TITLE}}

## Summary

<!-- guide: At most 5 lines. The chosen approach and the main reason for it. -->
{{SUMMARY}}

## Technical Context

<!-- guide: Facts about the codebase and environment that shape the design. Tag each fact [VERIFIED: path:line] or [ASSUMED]. Unknowns get [NEEDS CLARIFICATION: question]. -->

| Item | Value |
|---|---|
| Languages and versions | {{VALUE}} |
| Key dependencies | {{VALUE}} |
| Storage | {{VALUE}} |
| Testing tools | {{VALUE}} |
| Target platform | {{VALUE}} |
| Performance and scale limits | {{VALUE}} |

## Spec Gaps

<!-- guide: Behavior the design needs but the spec does not define (a missing error case, an undefined input). Do not decide it here: list it, then send it back to the spec (sdd-clarify or a spec edit approved by the user) before finishing the plan. Write None when the spec covered everything. -->

| Gap | Where it showed up | Resolved in spec as |
|---|---|---|
| {{GAP}} | {{SECTION}} | {{REQ-ID_OR_EC-ID}} |

## Constitution Check

<!-- guide: One row per principle in docs/sdd/constitution.md. Check the principles before designing; record the result after the design is final. A FAIL needs a row in Complexity Justification. -->

| Principle | Result | Notes |
|---|---|---|
| {{P-ID}} | {{PASS|FAIL|N/A}} | {{NOTE}} |

## Reuse / Existing Code

<!-- guide: Search the codebase before designing. List existing modules, utilities, and patterns this feature will reuse, and anything that looks reusable but will not be reused, with the reason. Tag each row [VERIFIED: path:line] only if you actually read it in this session, otherwise [ASSUMED]. This prevents re-creating code that already exists. -->

| Existing code | Reuse? | Reason |
|---|---|---|
| {{PATH_OR_MODULE}} {{[VERIFIED: path:line]|[ASSUMED]}} | {{yes|no}} | {{REASON}} |

## Architecture

<!-- guide: Components, responsibilities, and data flow. A diagram (Mermaid or ASCII) is welcome. Each piece of state has one owner. -->
{{ARCHITECTURE}}

<!-- tiers: M, L -->
## Boundaries

| Item | Value |
|---|---|
| Owns | {{COMPONENTS_THIS_FEATURE_OWNS}} |
| Does not own | {{COMPONENTS_IT_MUST_NOT_CHANGE}} |
| Allowed dependencies | {{DEPENDENCIES}} |
| Re-plan when | {{CONDITIONS_THAT_INVALIDATE_THIS_PLAN}} |

<!-- tiers: M, L -->
## Decisions

<!-- guide: Each significant choice, with the alternatives considered and why they lost. -->

| Decision | Reason | Alternatives rejected |
|---|---|---|
| {{DECISION}} | {{REASON}} | {{ALTERNATIVES}} |

<!-- tiers: M, L -->
## Data Model

<!-- guide: Entities, fields, constraints, and state transitions. If long, move to data-model.md and link it here. Write "N/A — <reason>" if no data changes. -->
{{DATA_MODEL}}

<!-- tiers: M, L -->
## Interfaces & Contracts

<!-- guide: APIs, events, CLI commands, or UI entry points, precise enough that two people would build compatible sides. If long, move to contracts/ and link it here. -->
{{INTERFACES}}

## File Plan

<!-- guide: Files to create or change. The Component column is the canonical list of component names; Boundaries and tasks.json "boundary" use these names. tasks.json "files" must stay within this list. -->

| Path | Action | Component |
|---|---|---|
| {{PATH}} | {{create|modify|delete}} | {{COMPONENT}} |

## Requirements Traceability

<!-- guide: Every REQ, MN, covered EC, and SC from the spec appears at least once in the ID column (use one row per check when an ID needs several). The method is how sdd-verify will prove it: test, lint, typecheck, manual, review, or metric (measured after release), plus where the check lives. -->

| ID | Component | Verification method | Check location |
|---|---|---|---|
| REQ-001 | {{COMPONENT}} | {{test|lint|typecheck|manual|review|metric}} | {{TEST_FILE_OR_COMMAND}} |

<!-- tiers: M, L -->
## Error Handling & Failure Modes

| Failure | Detection | User-visible result | Recovery |
|---|---|---|---|
| {{FAILURE}} | {{DETECTION}} | {{RESULT}} | {{RECOVERY}} |

## Test Strategy

<!-- guide: What each test level covers, what existing tests guard against regressions, and any test data or environment needed. -->
{{TEST_STRATEGY}}

<!-- tiers: M, L -->
## Rollout & Migration

<!-- guide: Needed when stored data or public interfaces change. Steps to deploy, migrate, and roll back. Otherwise "N/A — <reason>". -->
{{ROLLOUT}}

<!-- tiers: M, L -->
## Risks & Trade-offs

| Risk | Impact | Mitigation |
|---|---|---|
| {{RISK}} | {{IMPACT}} | {{MITIGATION}} |

<!-- tiers: M, L -->
## Complexity Justification

<!-- guide: Only for Constitution Check FAIL rows or unusual complexity. Otherwise write None. -->

| Violation or complexity | Why it is needed | Simpler alternative rejected | Approved by |
|---|---|---|---|
| {{ITEM}} | {{WHY}} | {{ALTERNATIVE}} | {{USER_ANSWER_AND_DATE}} |
