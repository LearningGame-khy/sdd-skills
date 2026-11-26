---
template: verify-report@1.0.0
feature: 0001-tag-bookmarks
verdict: passed
run_at: 2026-11-26 20:50
created: 2026-11-26
updated: 2026-11-26
---

# Verify Report: 0001-tag-bookmarks

## Scope

| Item | Value |
|---|---|
| Source | spec.md (body sha256 1e0d997f44271a482cfd80f9954394386ff493e3c4ebc06a1590bf95e2fb04da) |
| Plan | plan.md (body sha256 8cfb912437e7d6fcacd1d7b37c39015942953b8c2e9a6c9bbb6c2b8806e5e8dc) |
| Tasks | tasks.json (6/7 done, T007 skipped: fixed by change 0002) |
| Code range | abb5520..e063999 (includes change 0002) |

## Verdict

- **Verdict:** passed
- **Requirements verified:** 11 / 11
- **Reason:** Re-run after change 0002 fixed G-01; every REQ, MN, and EC has passing evidence and SC-01 passed by human check.

## Deterministic Checks

| Check | Command | Exit code | Result | Notes |
|---|---|---|---|---|
| Artifact validation | `sh scripts/validate.sh docs/sdd/0001-tag-bookmarks` | 0 | PASS | fail=0 warn=2 (source-hash: plan.md and tasks.json predate the 0002 merge into spec.md) |
| Test suite (P-01; T001, T004 ref) | `python3 -m unittest discover -s tests -v` | 0 | PASS | 19 tests, OK |
| Type check (P-02; T002, T003 ref) | `mypy src` | 0 | PASS | "Success: no issues found in 4 source files" |
| Lint | – | – | N/A | Constitution: no linter in the project |
| T005 ref (review) | read `README.md` Usage | – | PASS | Shows `bm tag 2 python docs`, `bm untag 2 docs`, `bm list --tag python` |

## Requirement Coverage

| REQ-ID | Statement (short) | Tasks | Method | Evidence | Result |
|---|---|---|---|---|---|
| REQ-001 | `bm tag` attaches all tags, silent, exit 0 | T003, T004 | test | `TagTest.test_tag_attaches_tags` ok | PASS |
| REQ-002 | Re-tagging keeps one copy | T002, T004 | test | `TagTest.test_retag_keeps_one_copy` ok | PASS |
| REQ-003 | `list --tag` filters, same format | T003, T004 | test | `TagTest.test_list_tag_filters`, `test_list_tag_no_match_empty` ok | PASS |
| REQ-004 | `bm untag` removes given tags only | T002, T004 | test | `TagTest.test_untag_removes_only_given`, `test_untag_missing_tag_ok` ok | PASS |
| REQ-005 | Unknown id → message, exit 1, no change | T003, T004 | test | `TagTest.test_unknown_id_fails` ok (tag and untag) | PASS |
| REQ-006 | Invalid tag → message, exit 1, no change | T003, T004 | test | `TagTest.test_invalid_tags_rejected` ok (empty, space, 32/33 chars) | PASS |
| REQ-007 | Plain `bm list` format unchanged | T003, T004 | test | `TagTest.test_plain_list_unchanged` ok; `CliTest.test_list_shows_added` ok | PASS |
| REQ-008 | Old data survives upgrade | T001, T004 | test | `TagTest.test_old_database_upgrades` ok | PASS |
| REQ-009 | `bm rm` removes the bookmark's tags | T002, T004 | test | `TagTest.test_rm_removes_tags` ok | PASS |
| REQ-010 | Missing tag → usage error, exit 2 | T003, T004 | test | `TagTest.test_missing_tag_usage_error` ok | PASS |
| REQ-011 | Letter case ignored in tag, untag, list --tag | T002, T004, 0002/T001-T002 | test | `test_case_insensitive` ok, `test_untag_ignores_case` ok (added by change 0002) | PASS |

## Must Not Checks

| MN-ID | Statement (short) | Check | Evidence | Result |
|---|---|---|---|---|
| MN-01 | Never touches other bookmarks' tags | test | `TagTest.test_other_bookmarks_untouched` ok | PASS |
| MN-02 | Failed command changes no tags | test | `TagTest.test_invalid_tags_rejected` (`ok` not attached when `""` invalid), `test_unknown_id_fails` ok; all tags validated before any write (src/bm/cli.py `invalid_tag` loop precedes `add_tags`) | PASS |
| MN-03 | Old bookmarks never lost on first open | test | `TagTest.test_old_database_upgrades` ok | PASS |

## Edge Case Coverage

| EC-ID | Spec status | Evidence | Result |
|---|---|---|---|
| EC-01 | covered | `test_retag_keeps_one_copy` ok | PASS |
| EC-02 | covered | `test_missing_tag_usage_error` ok | PASS |
| EC-03 | covered | `test_invalid_tags_rejected` ok | PASS |
| EC-04 | covered | `test_list_tag_no_match_empty` ok | PASS |
| EC-05 | covered | `test_untag_missing_tag_ok` ok | PASS |
| EC-06 | covered | `test_unknown_id_fails` ok | PASS |
| EC-07 | covered | `test_case_insensitive`, `test_untag_ignores_case` ok | PASS |
| EC-08 | covered | `test_rm_removes_tags` ok; ids never reused (`AUTOINCREMENT`, src/bm/store.py) | PASS |
| EC-09 | covered | `test_invalid_tags_rejected` (32 → exit 0, 33 → exit 1) ok | PASS |

## Success Metrics

| SC-ID | Target | Evidence | Result |
|---|---|---|---|
| SC-01 | `bm list --tag` under 1 s with 10,000 bookmarks / 1,000 tags | human check, step 1 (re-run 2026-11-26 20:50): `real 0m0.065s`, 10 lines, aarch64 | PASS |

## Constitution Compliance

| Principle | Check | Evidence | Result |
|---|---|---|---|
| P-01 | `python3 -m unittest discover -s tests` | exit 0, 18 tests | PASS |
| P-02 | `mypy src` | exit 0 | PASS |
| P-03 | Every user-visible behavior has a CLI test | Each REQ/MN/EC row above names a passing `TagTest` test | PASS |
| P-04 | Imports in `src/` are standard library | `grep -n "^import\|^from" src/bm/*.py`: os, sqlite3, dataclasses, typing, argparse, sys, bm.* | PASS |
| P-05 | Additive schema, applied on open | `CREATE TABLE IF NOT EXISTS tags`, `CREATE INDEX IF NOT EXISTS` in `Store.__init__`; `test_old_database_upgrades` ok | PASS |
| P-06 | Errors `bm: <message>` on stderr | `bm:` messages for REQ-005/006; usage errors keep argparse format (plan Complexity Justification, accepted deviation AD-01) | PASS |

## Traceability

- **Spec → Plan:** None
- **Plan → Tasks:** None
- **Tasks → Code:** None (T002's `remove_tags` gap fixed by change 0002)
- **Reuse check:** None

## Scope Drift

- **Files changed outside the planned list:** None (`git diff --name-only 614d905..HEAD` outside docs: README.md, src/bm/cli.py, src/bm/store.py, tests/test_cli.py — all in File Plan)
- **Behavior built that the spec puts out of scope:** None

## Human Verification Needed

1. Seed a database and time the tag filter: `PYTHONPATH=src python3 -c "from bm.store import Store; s=Store('/tmp/bm-perf.sqlite3'); [s.add_tags(s.add(f'https://e{i}.example'), [f't{i % 1000}']) for i in range(10000)]"`, then `time PYTHONPATH=src python3 -m bm --db /tmp/bm-perf.sqlite3 list --tag t1` — expected: 10 lines printed, `real` under 1 second; record the machine — why not automated: plan keeps timing out of the unit suite (SC-01).

## Human Verification Results

| Step | Checked by | Date | Result | Evidence or note |
|---|---|---|---|---|
| 1 | project owner (simulated) | 2026-11-26 | PASS | "Re-ran after the 0002 fix on my Raspberry Pi (aarch64): 10 lines, real 0m0.065s." |

## Accepted Deviations

| ID | Deviation | Reason | Accepted by | Date |
|---|---|---|---|---|
| AD-01 | P-06: usage errors (REQ-010) use argparse's `usage:`/`bm tag: error:` format, not `bm: <message>` | Same as every existing command; spec REQ-010 asks for it | User at sdd-plan step 8: "1 — approve the exception" | 2026-11-26 |

## Gaps

None
