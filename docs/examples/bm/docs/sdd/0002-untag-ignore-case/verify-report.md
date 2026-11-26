---
template: verify-report@1.0.0
feature: 0002-untag-ignore-case
verdict: passed
run_at: 2026-11-26 20:49
created: 2026-11-26
updated: 2026-11-26
---

# Verify Report: 0002-untag-ignore-case

## Scope

| Item | Value |
|---|---|
| Source | change.md (body sha256 0f8ad2afc59dc2b1b3e74e94b4bb497b4840ddbbdcca44654fa6c895a144a7fa) |
| Plan | N/A — change |
| Tasks | tasks.json (5/5 done) |
| Code range | bd3a2d3..ce466d2 |

## Verdict

- **Verdict:** passed
- **Requirements verified:** 1 / 1
- **Reason:** `bm untag` now ignores letter case (REQ-011) and all three protected behaviors still pass.

## Deterministic Checks

| Check | Command | Exit code | Result | Notes |
|---|---|---|---|---|
| Artifact validation | `sh scripts/validate.sh docs/sdd/0002-untag-ignore-case` | 0 | PASS | fail=0 warn=0 |
| Test suite (P-01) | `python3 -m unittest discover -s tests` | 0 | PASS | 19 tests, OK |
| Type check (P-02) | `mypy src` | 0 | PASS | no issues in 4 source files |
| Lint | – | – | N/A | No linter in the project (constitution) |
| T001/T002 ref | `python3 -m unittest tests.test_cli.TagTest.test_untag_ignores_case` | 0 | PASS | failed before T002 (`AssertionError: '1\thttps://a.example\tA\n' != ''`), passes after |
| T003–T005 refs | `python3 -m unittest tests.test_cli.TagTest.<name>` ×3 | 0 | PASS | each OK |

## Requirement Coverage

| REQ-ID | Statement (short) | Tasks | Method | Evidence | Result |
|---|---|---|---|---|---|
| REQ-011 | Letter case ignored in tag, untag, list --tag | T001, T002 | test | `test_untag_ignores_case` ok, `test_case_insensitive` ok; `Store.remove_tags` now calls `normalize_tag` (src/bm/store.py:78); manual repro `bm tag 1 work; bm untag 1 Work` → exit 0, `bm list --tag work` prints 0 lines | PASS |
| REQ-004 (protected) | untag removes only given tags; missing tag exits 0 | T003, T004 | test | `test_untag_removes_only_given` ok, `test_untag_missing_tag_ok` ok | PASS |

## Must Not Checks

| MN-ID | Statement (short) | Check | Evidence | Result |
|---|---|---|---|---|
| MN-01 | Never touches other bookmarks' tags (protected) | test | `test_other_bookmarks_untouched` ok (T005) | PASS |

## Edge Case Coverage

| EC-ID | Spec status | Evidence | Result |
|---|---|---|---|
| EC-07 | covered | `test_untag_ignores_case` and `test_case_insensitive` ok | PASS |

## Success Metrics

N/A — change

## Constitution Compliance

| Principle | Check | Evidence | Result |
|---|---|---|---|
| P-01 | unittest suite | exit 0, 19 tests | PASS |
| P-02 | `mypy src` | exit 0 | PASS |
| P-03 | CLI test for the behavior | `test_untag_ignores_case` drives `bm.cli.main` | PASS |
| P-04 | stdlib only | no import changes in `git diff bd3a2d3..ce466d2` | PASS |
| P-05 | additive schema | no schema change | N/A |
| P-06 | error format | no new messages | N/A |

## Traceability

- **Spec → Plan:** N/A — change
- **Plan → Tasks:** None
- **Tasks → Code:** None
- **Reuse check:** None — fix reuses `normalize_tag`

## Scope Drift

- **Files changed outside the planned list:** None (`git diff --name-only bd3a2d3..ce466d2` outside docs: src/bm/store.py, tests/test_cli.py — both in the Impact table)
- **Behavior built that the spec puts out of scope:** None

## Human Verification Needed

None

## Human Verification Results

None

## Accepted Deviations

None

## Gaps

None
