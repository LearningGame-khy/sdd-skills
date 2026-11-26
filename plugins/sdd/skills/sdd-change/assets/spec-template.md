---
template: spec@1.1.0
feature: {{NNNN-summary}}
size: {{XS|S|M|L}}
size_reason: {{ONE_LINE}}
status: draft
created: {{YYYY-MM-DD}}
updated: {{YYYY-MM-DD}}
---

# {{FEATURE_TITLE}}

## Summary

<!-- guide: At most 3 lines: the problem in one line, what will be built in one line, the expected outcome in one line. No implementation details. -->
{{SUMMARY}}

## Problem & Goals

<!-- guide: Who has the problem, how often, what it costs today, and the evidence (report, metric, incident). Name existing features or workarounds that partly solve it and why they are not enough. State what happens if nothing is built. -->

- **Problem:** {{PROBLEM}}
- **Evidence:** {{EVIDENCE}}
- **Existing workarounds:** {{WORKAROUNDS_AND_WHY_NOT_ENOUGH}}
- **If we do nothing:** {{DO_NOTHING_OUTCOME}}
- **Goals:** {{GOALS}}

## Users & Scenarios

<!-- repeat: one block per user scenario, highest priority first -->

### US-1: {{SCENARIO_TITLE}} (Priority: P1)

{{SCENARIO_DESCRIPTION}}

- **Independent check:** {{HOW_TO_CHECK_THIS_SCENARIO_ALONE}}

## Requirements

<!-- guide: The statement is one EARS sentence (conventions §4). Every requirement serves a scenario, has at least one Given/When/Then scenario, and names its verification method. Mark unknowns inline with [NEEDS CLARIFICATION: question] (at most 3 in the whole spec). -->

<!-- repeat: one block per requirement -->

### REQ-001: {{REQUIREMENT_TITLE}}

- **Statement:** {{EARS_SENTENCE}}
- **Serves:** {{US-IDS}}
- **Priority:** {{P1|P2|P3}}
- **Verification:** {{automated test|manual check|metric after release}}
- **Scenarios:**
  - Given {{CONTEXT}}, when {{ACTION}}, then {{OUTCOME}}.

## Must Not

<!-- guide: Behavior the feature must never show. Each row must be checkable by an automated test or a named manual check. -->

| ID | Statement | Related REQ | Verification |
|---|---|---|---|
| MN-01 | The {{SYSTEM}} shall not {{BEHAVIOR}}. | {{REQ-IDS}} | {{automated test|manual check}} |

## Edge Cases

<!-- guide: Consider every category: boundary, empty or missing input, ordering and timing, concurrency, repetition and idempotency, failure and timeout, permission and access, encoding/locale/precision. Give an EC ID only to real cases that a requirement handles (covered) or that still need an answer (unresolved; blocks planning for tiers M and L). List categories that do not apply on the "Dismissed categories" line with a reason each. -->

| ID | Category | Case | Related REQ | Status |
|---|---|---|---|---|
| EC-01 | {{CATEGORY}} | {{CASE}} | {{REQ-IDS}} | {{covered|unresolved}} |

- **Dismissed categories:** {{CATEGORY — REASON; ...}}

<!-- tiers: M, L -->
## Key Entities

<!-- guide: Domain concepts this feature works with and how they relate. No field types or storage details (those go in plan.md). -->

| Entity | Meaning | Relationships |
|---|---|---|
| {{ENTITY}} | {{MEANING}} | {{RELATIONSHIPS}} |

<!-- tiers: M, L -->
## Success Metrics

<!-- guide: Measurable, technology-neutral outcomes, with a threshold and when they are checked. Write N/A with a reason for internal tools with no meaningful metric. -->

| ID | Metric | Target | When measured |
|---|---|---|---|
| SC-01 | {{METRIC}} | {{TARGET}} | {{before release|after release: DATE_OR_PERIOD}} |

## Scope

<!-- guide: In scope may refer to the scenarios ("US-1 to US-3") instead of repeating them. Out of scope lists things a reader might expect but will not get this time, each with a reason. Adjacent expectations are things this feature relies on but does not own. -->

- **In scope:** {{IN_SCOPE}}
- **Out of scope:**
  - {{ITEM}} — {{REASON}}
- **Adjacent expectations:**
  - {{DEPENDENCY}}

## Assumptions

<!-- guide: Defaults chosen without confirmation, each tagged [ASSUMED]. When the user confirms or changes one, record it in Clarifications, apply it to the requirements, and delete it from this list. Write None when nothing is assumed. -->

- [ASSUMED] {{ASSUMPTION}}

<!-- tiers: M, L -->
## Readiness

<!-- guide: Rate each dimension Clear, Partial, or Missing, and name the gap. Tiers M and L need every row Clear before planning. -->

| Dimension | Rating | Gap |
|---|---|---|
| Goal | {{RATING}} | {{GAP_OR_-}} |
| Scope | {{RATING}} | {{GAP_OR_-}} |
| Constraints | {{RATING}} | {{GAP_OR_-}} |
| Acceptance | {{RATING}} | {{GAP_OR_-}} |

<!-- tiers: M, L -->
## Clarifications

<!-- guide: Only sdd-clarify writes here (review decisions stay in the review file). Write None until the first session. -->

<!-- repeat: one block per clarification session -->

### Session {{YYYY-MM-DD}}

- Q: {{QUESTION}} → A: {{ANSWER}} (updated: {{SECTION_OR_ID}})

## Open Questions

<!-- guide: Every remaining [NEEDS CLARIFICATION] marker, every unresolved edge case, and every review decision deferred to later ("deferred in <review file> D-NN"), with its location. Write None when nothing is open. -->

- {{LOCATION}}: {{QUESTION}}

## Change History

<!-- guide: sdd-change appends a row when a change is merged into this spec. Write None for a new spec. -->

| Change | Merged | Type | IDs affected |
|---|---|---|---|
| {{NNNN-summary}} | {{YYYY-MM-DD}} | {{feature|bugfix|removal|refactor}} | {{IDS}} |
