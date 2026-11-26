---
template: verify-report@1.0.0
feature: 0001-todo-due-dates
verdict: passed
run_at: 2026-11-26 22:41
created: 2026-11-26
updated: 2026-11-26
---

# Verify Report: 0001-todo-due-dates

## Scope

| Item | Value |
|---|---|
| Source | spec.md (body sha256 4c57576cbd506d71b1155d536226030964b87a1a359e6a576d7445bf146efc10) |
| Plan | plan.md (body sha256 55081d6133d917a5ab65273ff6b5cb99f953da08796c65d94ebd029d7da4ec2b) |
| Tasks | tasks.json (5/7 done; 2 skipped after re-verification) |
| Code range | 3648a78fe080ff04e42f315dcb1b58d726eab774..HEAD |

## Verdict

- **Verdict:** passed
- **Requirements verified:** 6 / 6
- **Reason:** All requirements, must-not rules, edge cases, and deterministic checks pass; earlier scope gaps no longer apply under current scope-drift rules.

## Deterministic Checks

| Check | Command | Exit code | Result | Notes |
|---|---|---:|---|---|
| Artifact validation (initial) | `sh .agents/skills/sdd-verify/scripts/validate.sh docs/sdd/0001-todo-due-dates` | 0 | PASS | fail=0, warn=2, pass=8, not-run=0; warnings concern T006 parallel metadata and T007's tasks.json planned-file check. |
| Unit tests | `PYTHONPATH=src python3 -m unittest discover -s tests` | 0 | PASS | 12 tests ran; OK. |
| Type check | `mypy src` | 0 | PASS | Success: no issues found in 4 source files. |
| T001/T002 test verification | `PYTHONPATH=src python3 -m unittest discover -s tests` | 0 | PASS | Test suite exercises due-date persistence, legacy rows, validation, display, help, overdue boundaries, and no-match behavior. |
| T003/T004 command verification | `PYTHONPATH=src python3 -m unittest discover -s tests` | 0 | PASS | Suite passed against current persistence and CLI implementation. |
| T005 review verification | Review `README.md`, `docs/sdd/0001-todo-due-dates/spec.md`, and `docs/sdd/README.md` | 0 | PASS | Examples document `--due`, `--overdue`, and `--today`; feature/index statuses are consistent with the verification result. |
| Artifact validation (final) | `sh .agents/skills/sdd-verify/scripts/validate.sh docs/sdd/0001-todo-due-dates` | 0 | PASS | fail=0; validator warnings remain as noted above; no blocking issues. |

## Requirement Coverage

| REQ-ID | Statement (short) | Tasks | Method | Evidence | Result |
|---|---|---|---|---|---|
| REQ-001 | Add an item with a valid optional date | T001, T003, T004 | automated test | `test_add_with_due_date_persists` passes and asserts stored date is `2026-11-20`. | PASS |
| REQ-002 | Add without a due date | T001, T003, T004 | automated test | `test_add_without_due_date_persists` and `test_load_older_row_without_due_date` pass. | PASS |
| REQ-003 | Show a set date in ordinary list | T002, T004 | automated test | `test_list_shows_due_date_and_no_match_feedback` asserts ISO rendering and undated output. | PASS |
| REQ-004 | Filter overdue items using supplied date or local date | T002, T004; 0002 T001/T002 | automated test | `test_overdue_filter_uses_supplied_today` checks before/on/after, completed, and undated rows against `2026-11-26`; `test_overdue_filter_boundaries_and_repeat_list_non_mutation` verifies local `date.today()` and yesterday/today/tomorrow boundaries. Both pass. | PASS |
| REQ-005 | Reject invalid due/comparison dates without mutation | T002, T004; 0002 T001/T002 | automated test | `test_invalid_due_date_is_rejected_without_saving` checks malformed and impossible values, expected format, exit 2, and no item creation. `test_invalid_today_is_rejected_without_mutation` checks the same invalid classes, exit 2, expected format, and byte-identical storage. Both pass. | PASS |
| REQ-006 | Report when no items match | T002, T004 | automated test | `test_list_shows_due_date_and_no_match_feedback` and `test_overdue_filter_boundaries_and_repeat_list_non_mutation` assert empty/no-match feedback. | PASS |

## Must Not Checks

| MN-ID | Statement (short) | Check | Evidence | Result |
|---|---|---|---|---|
| MN-01 | Exclude completed items from overdue results | Automated boundary tests | `test_overdue_filter_boundaries_and_repeat_list_non_mutation` and `test_overdue_filter_uses_supplied_today` exclude completed past-due rows. | PASS |
| MN-02 | Exclude items due on effective comparison date | Automated boundary tests | Those tests assert due-today and supplied-date-equality rows are absent. | PASS |

## Edge Case Coverage

| EC-ID | Spec status | Evidence | Result |
|---|---|---|---|
| EC-01 | covered | `test_overdue_filter_boundaries_and_repeat_list_non_mutation`: yesterday included and today excluded. | PASS |
| EC-02 | covered | Undated persistence, legacy-row loading, and overdue exclusion assertions pass. | PASS |
| EC-03 | covered | `test_overdue_filter_uses_supplied_today` verifies explicit override; boundary test verifies local-date fallback and equality boundary. | PASS |
| EC-04 | covered | Repeated overdue output is identical and stored rows remain unchanged. | PASS |
| EC-05 | covered | Valid ISO date is persisted/displayed; malformed and impossible date inputs are rejected. | PASS |
| EC-06 | covered | Ordinary empty list and overdue no-match output are asserted. | PASS |
| EC-07 | covered | `test_invalid_today_is_rejected_without_mutation` verifies invalid comparison date rejection and unchanged bytes. | PASS |

## Success Metrics

N/A — this feature defines no post-release metric.

## Constitution Compliance

| Principle | Check | Evidence | Result |
|---|---|---|---|
| P-01 | Run add/list/done regression suite | `PYTHONPATH=src python3 -m unittest discover -s tests`: 12 tests, OK, including add/list/done tests. | PASS |
| P-02 | Run repository type check | `mypy src`: success, no issues found in 4 source files. | PASS |
| P-03 | Review dependency changes | `git diff 3648a78fe080ff04e42f315dcb1b58d726eab774..HEAD -- src/todo/cli.py src/todo/store.py` shows imports only from the standard library and project package. | PASS |
| P-04 | Preserve stored identity, text, and completion state | `test_load_older_row_without_due_date` passes; repeated listing preserves stored rows; `src/todo/store.py` retains `id`, `text`, and `done`. | PASS |
| P-05 | Check command examples against CLI | README examples match parser options; `test_help_lists_due_date_and_overdue_options` passes. | PASS |

## Traceability

- **Spec → Plan:** None
- **Plan → Tasks:** None
- **Tasks → Code:** None
- **Reuse check:** None — implementation extends the planned item, store, CLI, and test fixture; no duplicate implementation observed.

## Scope Drift

- **Files changed outside the planned list:** None. Files under `docs/sdd/` are excluded from drift by the current instructions; the only non-document feature files in range (`README.md`, `src/todo/cli.py`, `src/todo/store.py`, `tests/test_cli.py`) are in the File Plan.
- **Unrelated changes in the range (not gaps):** `.agents/skills/**` changes are SDD skill maintenance. The `0002-overdue-date-override` change separately introduced the `--today` behavior and its tests/docs in shared `README.md`, `src/todo/cli.py`, and `tests/test_cli.py`; it is a distinct change recorded in `docs/sdd/0002-overdue-date-override/` and is not treated as a 0001 scope gap. The current target spec includes its merged behavior, which was verified above.
- **Behavior built that the spec puts out of scope:** None

## Human Verification Needed

None

## Human Verification Results

None

## Accepted Deviations

None

## Gaps

| ID | Type | Related ID | Expected | Observed | Follow-up task |
|---|---|---|---|---|---|
| G-01 | unrequested | plan File Plan | The plan accounts for every changed file in the implementation range. | The earlier report counted `docs/sdd/0001-todo-due-dates/tasks.json` as drift; current instructions exclude SDD documents from drift. | T006 (skipped: gap withdrawn on re-verify) |
| G-02 | unrequested | Plan File Plan / task code range | Changes in the verification code range are within the feature File Plan, or the range isolates feature changes. | The earlier report counted SDD skill-maintenance files as drift; current instructions classify installed skill/tooling updates as unrelated changes. | T007 (skipped: gap withdrawn on re-verify) |
