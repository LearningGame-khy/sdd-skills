---
template: change@1.1.0
feature: {{NNNN-summary}}
target: {{TARGET_NNNN-summary}}
change_type: {{feature|bugfix|removal|refactor}}
size: {{XS|S|M|L}}
size_reason: {{ONE_LINE}}
status: draft
created: {{YYYY-MM-DD}}
updated: {{YYYY-MM-DD}}
---

# Change: {{CHANGE_TITLE}}

## Intent

<!-- guide: One sentence: what changes and why. If one sentence is not enough, split the change into several change folders. -->
{{INTENT}}

## Baseline

<!-- guide: The state of the target spec when this change was written. Before merging, sdd-change recomputes the body hash; if it differs, another change was merged first and this one must be re-checked. -->

| Item | Value |
|---|---|
| Target spec | `docs/sdd/{{TARGET_NNNN-summary}}/spec.md` |
| Target body SHA-256 | {{HASH_OR_unknown}} |
| Highest IDs in target | {{REQ-NNN, MN-NN, EC-NN}} |
| IDs involved | {{IDS}} |

## Behavior Analysis

<!-- guide: Bugfix only; for other change types write N/A with the change type. "Current" is an observation, not a requirement: give reproduction steps and what happens. "Expected" names the requirement that should hold (an existing REQ, or a new one below). -->

- **Reproduce:** Given {{CONTEXT}}, when {{ACTION}}, then today {{OBSERVED_RESULT}}.
- **Expected:** {{REQ-ID_OR_EARS_SENTENCE}}
- **Fault:** {{spec is wrong|code does not match spec}}

<!-- tiers: M, L -->
## Added Requirements

<!-- guide: New requirements, numbered after the target's highest REQ-ID. Same block format as spec.md. For XS and S, delete this section when nothing is added; for M and L write None. -->

<!-- repeat: one block per added requirement -->

### REQ-{{NNN}}: {{TITLE}}

- **Statement:** {{EARS_SENTENCE}}
- **Serves:** {{US-IDS}}
- **Priority:** {{P1|P2|P3}}
- **Verification:** {{automated test|manual check|metric after release}}
- **Scenarios:**
  - Given {{CONTEXT}}, when {{ACTION}}, then {{OUTCOME}}.

<!-- tiers: M, L -->
## Modified Requirements

<!-- guide: Existing requirements whose block changes (statement, scenarios, priority, or verification). Give the full new block (no partial edits), plus the previous statement and the reason. If only scenarios change, Previous is "unchanged" and Reason says which scenario was added or changed. For XS and S, delete this section when nothing is modified; for M and L write None. -->

<!-- repeat: one block per modified requirement -->

### REQ-{{NNN}}: {{TITLE}}

- **Statement:** {{NEW_EARS_SENTENCE}}
- **Previous:** {{OLD_STATEMENT}}
- **Reason:** {{REASON}}
- **Serves:** {{US-IDS}}
- **Priority:** {{P1|P2|P3}}
- **Verification:** {{automated test|manual check|metric after release}}
- **Scenarios:**
  - Given {{CONTEXT}}, when {{ACTION}}, then {{OUTCOME}}.

<!-- tiers: M, L -->
## Removed Requirements

<!-- guide: For XS and S, delete this section when nothing is removed; for M and L write None. Removed IDs are never reused. -->

| REQ-ID | Reason | Migration |
|---|---|---|
| {{REQ-NNN}} | {{REASON}} | {{WHAT_USERS_OR_CODE_MUST_DO}} |

<!-- tiers: M, L -->
## Other Spec Changes

<!-- guide: Every other part of the target spec this change touches: Must Not rows, edge cases, key entities, scope, clarifications that become obsolete. Same columns as the target. Write None if there are none. -->

| Operation | Section | ID | New content | Related REQ | Verification |
|---|---|---|---|---|---|
| {{added|modified|removed|superseded}} | {{Must Not|Edge Cases|Key Entities|Scope|Clarifications}} | {{ID_OR_-}} | {{CONTENT}} | {{REQ-IDS}} | {{automated test|manual check|-}} |

## Protected Behavior

<!-- guide: Existing behavior that must not regress, written as "The <system> shall continue to ...". Name the existing test that guards it when there is one. sdd-tasks fills the Task column (several rows may share one regression task); write TBD until then. -->

| Behavior | Regression check | Task |
|---|---|---|
| {{CONTINUE_TO_SENTENCE}} ({{REQ-ID}}) | {{TEST_NAME_OR_COMMAND}} | {{T-ID_OR_TBD}} |

## Impact

<!-- guide: A change has no plan.md, so the design lives here. Tag codebase facts with [VERIFIED: path:line] or [ASSUMED]. tasks.json "files" must stay within the Files table. -->

- **Design notes:** {{NOTES}}
- **Interfaces and stored data:** {{INTERFACES_DATA_OR_none}}
- **Target plan.md rows affected:** {{SECTION_AND_ROW_OR_none}}

| Path | Action | Component |
|---|---|---|
| {{PATH}} | {{create|modify|delete}} | {{COMPONENT}} |

<!-- tiers: M, L -->
## Merge Plan

<!-- guide: Filled by sdd-change just before merging. Apply in this order for every ID type: removed, then modified, then added. -->

- [ ] verify-report verdict is `passed`
- [ ] Baseline body hash still matches the target spec
- [ ] No ID appears in two operations; every modified or removed ID exists in the target
- [ ] Target spec sections updated: requirements, Other Spec Changes rows, Change History
- [ ] Target plan.md rows listed under Impact marked `(superseded by <this folder>)` or updated; target plan and tasks hashes refreshed
- [ ] Diff shown to the user: not yet

## Merge Record

<!-- guide: Filled by sdd-change after the user approves the merge. Write "Not merged" until then. -->

| Merged on | IDs merged | Approved by | Target |
|---|---|---|---|
| {{YYYY-MM-DD}} | {{IDS}} | {{USER_ANSWER}} | `{{TARGET}}/spec.md#change-history` |
