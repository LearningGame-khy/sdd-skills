---
template: verify-report@1.1.0
feature: {{NNNN-summary}}
verdict: {{passed|gaps-found|needs-human}}
run_at: {{YYYY-MM-DD HH:MM}}
created: {{YYYY-MM-DD}}
updated: {{YYYY-MM-DD}}
---

# Verify Report: {{NNNN-summary}}

<!-- guide: A result counts only with evidence: a command and its exit code, a test name and its outcome, a file path, or a screenshot path. "The file exists" is not evidence that a behavior works. For change folders, rows cover the added and modified IDs plus Protected Behavior; sections about spec-only content (Success Metrics, Spec → Plan) are N/A. -->

## Scope

| Item | Value |
|---|---|
| Source | {{spec.md|change.md}} (body sha256 {{HASH}}) |
| Plan | {{plan.md (body sha256 HASH)|N/A — change}} |
| Tasks | tasks.json ({{DONE}}/{{TOTAL}} done) |
| Code range | {{BASE..HEAD|N/A — not a git repository}} |

## Verdict

<!-- guide: Results are PASS, FAIL, NEEDS-HUMAN, NOT-RUN, or N/A. N/A is only for rows that do not apply (for example a dismissed check). The verdict is the strictest that applies:
gaps-found — any FAIL, or any NOT-RUN on a REQ, MN, or deterministic check.
needs-human — no gaps, but a NEEDS-HUMAN row without a recorded Human Verification Result.
passed — everything else. A Success Metric measured after release may be NOT-RUN with its planned date and does not block passed.
Keep this line and the frontmatter verdict identical. -->

- **Verdict:** {{passed|gaps-found|needs-human}}
- **Requirements verified:** {{N}} / {{TOTAL}}
- **Reason:** {{ONE_LINE}}

## Deterministic Checks

<!-- guide: Every script and tool run: validate.sh, linter, type checker, test suite. NOT-RUN with a reason if a tool could not run. -->

| Check | Command | Exit code | Result | Notes |
|---|---|---|---|---|
| Artifact validation | {{COMMAND}} | {{CODE}} | {{RESULT}} | {{NOTES}} |

## Requirement Coverage

<!-- guide: One row per REQ (for a change: added, modified, and protected ones). NEEDS-HUMAN only when a recorded marker calls for it (manual verification method, unresolved edge case, leftover [NEEDS CLARIFICATION]); never just because the verifier is unsure. -->

| REQ-ID | Statement (short) | Tasks | Method | Evidence | Result |
|---|---|---|---|---|---|
| REQ-001 | {{SHORT}} | {{T-IDS}} | {{METHOD}} | {{EVIDENCE}} | {{RESULT}} |

<!-- tiers: S, M, L -->
## Must Not Checks

| MN-ID | Statement (short) | Check | Evidence | Result |
|---|---|---|---|---|
| MN-01 | {{SHORT}} | {{CHECK}} | {{EVIDENCE}} | {{RESULT}} |

<!-- tiers: S, M, L -->
## Edge Case Coverage

<!-- guide: Covered cases need evidence. Unresolved cases are NEEDS-HUMAN. -->

| EC-ID | Spec status | Evidence | Result |
|---|---|---|---|
| EC-01 | {{covered|unresolved}} | {{EVIDENCE}} | {{RESULT}} |

<!-- tiers: M, L -->
## Success Metrics

| SC-ID | Target | Evidence | Result |
|---|---|---|---|
| SC-01 | {{TARGET}} | {{EVIDENCE_OR_PLANNED_DATE}} | {{RESULT}} |

<!-- tiers: S, M, L -->
## Constitution Compliance

| Principle | Check | Evidence | Result |
|---|---|---|---|
| {{P-ID}} | {{CHECK}} | {{EVIDENCE}} | {{RESULT}} |

<!-- tiers: S, M, L -->
## Traceability

<!-- guide: Missing links between documents and code. Write None on a line with nothing missing. -->

- **Spec → Plan:** {{IDS_NOT_IN_PLAN_OR_None}}
- **Plan → Tasks:** {{IDS_WITHOUT_TASKS_OR_None}}
- **Tasks → Code:** {{DONE_TASKS_WITHOUT_WORKING_CODE_OR_None}}
- **Reuse check:** {{DUPLICATED_EXISTING_CODE_OR_None}}

## Scope Drift

<!-- guide: Compare changed files with plan.md File Plan (features) or the change.md Impact table (changes). Files under docs/sdd/ (the SDD documents themselves) never count as drift. -->

- **Files changed outside the planned list:** {{PATHS_OR_None}}
- **Unrelated changes in the range (not gaps):** {{PATHS_AND_REASON_OR_None}}
- **Behavior built that the spec puts out of scope:** {{ITEMS_OR_None}}

<!-- tiers: M, L -->
## Human Verification Needed

<!-- guide: Numbered steps a person can follow, with the expected result. Write None if empty. -->

1. {{WHAT_TO_CHECK}} — expected: {{EXPECTED}} — why not automated: {{REASON}}

<!-- tiers: M, L -->
## Human Verification Results

<!-- guide: Filled when the user reports back. When every step has a PASS result, update the matching rows above, the verdict (here and in frontmatter), mark related checkpoint tasks done, and set the spec/change status to verified. Write None until results arrive. -->

| Step | Checked by | Date | Result | Evidence or note |
|---|---|---|---|---|
| {{N}} | {{USER}} | {{YYYY-MM-DD}} | {{PASS|FAIL}} | {{NOTE}} |

<!-- tiers: M, L -->
## Accepted Deviations

<!-- guide: Only deviations the user explicitly accepted. Write None if empty. -->

| ID | Deviation | Reason | Accepted by | Date |
|---|---|---|---|---|
| {{ID}} | {{DEVIATION}} | {{REASON}} | {{USER_ANSWER}} | {{YYYY-MM-DD}} |

## Gaps

<!-- guide: One row per FAIL or missing item. Type: missing, partial, contradicts, unrequested. Each gap becomes a task in tasks.json with origin "verify", gapType, and sourceRef, unless the user decides to handle it as a separate change (then write "change NNNN" and mark any task created for it skipped with that note). Write None if empty. -->

| ID | Type | Related ID | Expected | Observed | Follow-up task |
|---|---|---|---|---|---|
| G-01 | {{TYPE}} | {{ID}} | {{EXPECTED}} | {{OBSERVED}} | {{T-ID_OR_change NNNN}} |
