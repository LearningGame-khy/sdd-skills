---
template: verify-report@1.0.0
feature: 0002-overdue-date-override
verdict: passed
run_at: 2026-11-26 13:22 UTC
created: 2026-11-26
updated: 2026-11-26
---

# Verify Report: 0002-overdue-date-override

## Scope

| Item | Value |
|---|---|
| Source | change.md (body sha256 0734504b94f500470b3eae22b243f6a88ad83fa27240ed90925a727d00880dde) |
| Plan | N/A — change |
| Tasks | tasks.json (3/3 done) |
| Code range | 84a91f5766dd80e0df54d1ff3364a4d80c35950f..84a91f5766dd80e0df54d1ff3364a4d80c35950f; implementation remains uncommitted because `.git/index` is read-only, and the working-tree diff was checked separately. |

## Verdict

- **Verdict:** passed
- **Requirements verified:** 4 / 4
- **Reason:** Both modified requirements, both protected behaviors, the comparison boundary, and invalid-date handling pass automated checks; the working-tree files match the change Impact table.

## Deterministic Checks

| Check | Command | Exit code | Result | Notes |
|---|---|---|---|---|
| Artifact validation | `sh .agents/skills/sdd-verify/scripts/validate.sh docs/sdd/0002-overdue-date-override` | 0 | PASS | 4 passes, 0 warnings, 0 failures. |
| Focused CLI suite (T001) | `PYTHONPATH=src python3 -m unittest discover -s tests -p test_cli.py` | 0 | PASS | 12 tests passed after implementation. Before implementation, the new assertions failed because `--today` was not recognized or shown in help. |
| Project test suite (T002) | `PYTHONPATH=src python3 -m unittest discover -s tests` | 0 | PASS | 12 tests passed. |
| Type check | `mypy src` | 0 | PASS | No issues found in 4 source files. |
| Lint | N/A — no lint command is listed in the Project Context. | - | N/A | The Project Context lists unittest and mypy. |
| README command review (T003) | `rg -n -- '--today' README.md; rg -n -- 'local calendar date' README.md` | 0 | PASS | README.md:9 shows the fixed-date command; README.md:12 documents the local-date default. |

## Requirement Coverage

| REQ-ID | Statement (short) | Tasks | Method | Evidence | Result |
|---|---|---|---|---|---|
| REQ-004 | A supplied valid `--today` controls strict-before filtering; omission uses the local date. | T001, T002 | automated test | `CliTest.test_overdue_filter_uses_supplied_today` passes with before/on/after, completed, and undated rows; `CliTest.test_overdue_filter_boundaries_and_repeat_list_non_mutation` passes using `date.today()`. | PASS |
| REQ-005 | Invalid `--due` or `--today` values are rejected with the expected format and without changing stored items. | T001, T002 | automated test | `CliTest.test_invalid_today_is_rejected_without_mutation` covers malformed and impossible values, error text, exit 2, and byte-identical storage; `CliTest.test_invalid_due_date_is_rejected_without_saving` passes. | PASS |
| REQ-004 | Protected behavior: omission of `--today` continues to use the local calendar date. | T001 | regression test | `CliTest.test_overdue_filter_boundaries_and_repeat_list_non_mutation` passes with due dates derived from `date.today()`. | PASS |
| REQ-005 | Protected behavior: invalid `--due` continues to create no item. | T001 | regression test | `CliTest.test_invalid_due_date_is_rejected_without_saving` passes for malformed and impossible dates. | PASS |

## Must Not Checks

| MN-ID | Statement (short) | Check | Evidence | Result |
|---|---|---|---|---|
| MN-02 | An item due on the effective comparison date is not shown as overdue. | Fixed-date boundary test | `CliTest.test_overdue_filter_uses_supplied_today` returns only the item due 2026-11-25 when the comparison date is 2026-11-26; the item due 2026-11-26 is absent. | PASS |

## Edge Case Coverage

| EC-ID | Spec status | Evidence | Result |
|---|---|---|---|
| EC-03 | covered | `CliTest.test_overdue_filter_uses_supplied_today` tests an equal cutoff; `CliTest.test_overdue_filter_boundaries_and_repeat_list_non_mutation` tests the local-date fallback. | PASS |
| EC-07 | added | `CliTest.test_invalid_today_is_rejected_without_mutation` tests malformed and impossible values and confirms stored bytes are unchanged. | PASS |

## Success Metrics

N/A — this change adds no success metric; the target feature's metrics are not applicable to this local CLI behavior.

## Constitution Compliance

| Principle | Check | Evidence | Result |
|---|---|---|---|
| P-01 | Add/list/done workflows pass the automated suite. | `PYTHONPATH=src python3 -m unittest discover -s tests`: 12 tests passed. | PASS |
| P-02 | Python source passes the type check. | `mypy src`: no issues found in 4 source files. | PASS |
| P-03 | Runtime dependencies remain in the standard library. | The change uses existing `datetime.date` and adds no dependency; changed file list contains no dependency configuration. | PASS |
| P-04 | Persisted item data remains unchanged. | The change modifies only CLI behavior, tests, and README; no storage code or data format changed. | N/A |
| P-05 | User-facing command examples match the CLI. | README.md:9 documents `list --overdue --today`; CLI help test checks `--today YYYY-MM-DD`. | PASS |

## Traceability

- **Spec → Plan:** N/A — change
- **Plan → Tasks:** N/A — change
- **Tasks → Code:** None
- **Reuse check:** None

## Scope Drift

- **Files changed outside the planned list:** None. Worktree changes are `README.md`, `src/todo/cli.py`, and `tests/test_cli.py`, all listed in the Impact table; SDD documents are excluded by the verifier rules.
- **Behavior built that the spec puts out of scope:** None

## Human Verification Needed

None

## Human Verification Results

None

## Accepted Deviations

None

## Gaps

None
