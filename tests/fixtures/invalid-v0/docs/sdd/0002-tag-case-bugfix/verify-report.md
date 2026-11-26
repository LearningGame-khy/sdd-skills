---
template: verify-report@1.0.0
feature: 0002-tag-case-bugfix
verdict: passed
run_at: 2026-11-23 10:05
created: 2026-11-23
updated: 2026-11-23
---

# Verify Report: 0002-tag-case-bugfix

## Scope

| Item | Value |
|---|---|
| Source document | change.md (sha256 unknown — change.md is still edited at merge time) |
| Plan | N/A for changes |
| Tasks | tasks.json (sha256 234d393757057282b4316d05361d3967e80edec0818c3ea3fde5b2ffb4f99f15) |
| Code range | 9b84d0e..c71e5a2 [ASSUMED] |

## Verdict

- **Status:** passed
- **Requirements verified:** 1 / 1
- **Reason:** Modified REQ-009 and added MN-03 pass; all five protected behaviors stay green.

## Deterministic Checks

| Check | Command | Exit code | Result | Notes |
|---|---|---|---|---|
| Artifact validation | `python3 -I -c "import json,jsonschema;…validate(json.load(open('docs/sdd/0002-tag-case-bugfix/tasks.json')))"` | 0 | PASS | tasks.json only |
| Tests | `pytest -q` | 0 | PASS | `150 passed, 1 deselected in 3.97s` |
| Lint | `ruff check . && ruff format --check .` | 0 | PASS | `All checks passed!` |
| Type check | `mypy --strict src` | 0 | PASS | `Success: no issues found in 9 source files` |

## Requirement Coverage

| REQ-ID | Statement (short) | Tasks | Method | Evidence | Result |
|---|---|---|---|---|---|
| REQ-009 | Lowercase every tag before storing or comparing | T001, T002, T003 | test | `tests/test_store_tags.py::test_tag_identity_ignores_case PASSED`, `tests/test_store_tags.py::test_filter_any_case PASSED`, `tests/test_migration.py::test_upgrade_v2_to_v3_merges_case_variants PASSED` | PASS |

## Must Not Checks

| MN-ID | Statement (short) | Check | Evidence | Result |
|---|---|---|---|---|
| MN-03 | Merging case variants drops no link | test | `tests/test_migration.py::test_upgrade_v2_to_v3_merges_case_variants PASSED` (asserts 2 links before and after) | PASS |
| MN-02 | Upgrade needs no manual step (protected) | test | `tests/test_migration.py::test_upgrade_v1_to_v2 PASSED`, `::test_upgrade_v1_to_v3 PASSED` | PASS |

## Edge Case Coverage

N/A — change.md has no edge case table; the case-variant collision in stored data is covered by MN-03 and REQ-009's third scenario.

## Success Metrics

N/A — a bugfix change defines no success metrics.

## Constitution Compliance

| Principle | Check | Evidence | Result |
|---|---|---|---|
| P-01 | `pytest -q` | T001 test failed before T002 (`1 failed` at 2026-11-21 09:12), passes now | PASS |
| P-02 | `mypy --strict src` | exit 0 | PASS |
| P-03 | `ruff check . && ruff format --check .` | exit 0 | PASS |
| P-04 | `tests/test_packaging.py::test_no_runtime_dependencies` | PASSED | PASS |
| P-05 | migration v3 + upgrade test | `tests/test_migration.py::test_upgrade_v2_to_v3_merges_case_variants PASSED`; migration runs in one transaction | PASS |
| P-06 | `tests/test_cli_contract.py` | PASSED | PASS |

## Traceability

- **Spec → Plan:** N/A — changes have no plan.md
- **Plan → Tasks:** None
- **Tasks → Code:** None
- **Reuse check:** None

## Scope Drift

- **Files changed outside the File Plan:** None — compared with change.md Impact (no File Plan for changes): `src/bm/tags.py`, `src/bm/migrations.py`, `tests/test_store_tags.py`, `tests/test_tags.py`, `tests/test_migration.py`.
- **Behavior built that the spec puts out of scope:** None

## Human Verification Needed

None

## Accepted Deviations

None

## Gaps

None
