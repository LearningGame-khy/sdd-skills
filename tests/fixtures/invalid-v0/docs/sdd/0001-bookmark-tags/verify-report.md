---
template: verify-report@1.0.0
feature: 0001-bookmark-tags
verdict: needs-human
run_at: 2026-11-12 14:30
created: 2026-11-12
updated: 2026-11-12
---

# Verify Report: 0001-bookmark-tags

## Scope

| Item | Value |
|---|---|
| Source document | spec.md (sha256 ae3e31938b66a89f2540333ce3e4c9434212a6372b434e454724d92e05db593b) |
| Plan | plan.md (sha256 18aa2609c1aa9cecab15c6e3dca415a4085e646f7db257ba8ceb02e521000df6) |
| Tasks | tasks.json (sha256 87be2592aa28d4a093813995def4a5d710e8ca523d7875f8e5a2b4b2d27f8f41) |
| Code range | 3f2c1a7..9b84d0e [ASSUMED] |

## Verdict

- **Status:** needs-human
- **Requirements verified:** 9 / 10
- **Reason:** Every automated check passes; REQ-010 (line width in a real terminal) uses the manual method and waits for the maintainer.

## Deterministic Checks

| Check | Command | Exit code | Result | Notes |
|---|---|---|---|---|
| Artifact validation | `python3 -I -c "import json,jsonschema;…validate(json.load(open('docs/sdd/0001-bookmark-tags/tasks.json')))"` | 0 | PASS | tasks.json only; no validate script for the Markdown artifacts in this project. |
| Tests | `pytest -q` | 0 | PASS | `147 passed, 1 deselected in 3.84s` (slow marker deselected) |
| Slow tests | `pytest -q -m slow` | 0 | PASS | `1 passed, 147 deselected in 2.91s` |
| Lint | `ruff check . && ruff format --check .` | 0 | PASS | `All checks passed!`; `31 files already formatted` |
| Type check | `mypy --strict src` | 0 | PASS | `Success: no issues found in 9 source files` |

## Requirement Coverage

| REQ-ID | Statement (short) | Tasks | Method | Evidence | Result |
|---|---|---|---|---|---|
| REQ-001 | Add tags to a bookmark | T003, T004 | test | `tests/test_tags_cli.py::test_tag_adds_tags PASSED`, `::test_tag_existing_is_noop PASSED` | PASS |
| REQ-002 | Remove tags from a bookmark | T003, T004 | test | `tests/test_tags_cli.py::test_untag_removes_tag PASSED` | PASS |
| REQ-003 | Filter the list by tag | T006 | test | `tests/test_list_cli.py::test_list_filter_by_tag PASSED`, `::test_list_filter_empty_message PASSED` | PASS |
| REQ-004 | Show sorted tags in the list | T005 | test | `tests/test_render.py::test_row_shows_sorted_tags PASSED` | PASS |
| REQ-005 | Unknown id → stderr, exit 1, no change | T004 | test | `tests/test_tags_cli.py::test_unknown_id_exit_1 PASSED` | PASS |
| REQ-006 | Invalid tag → exit 2, no change | T002, T004 | test | `tests/test_tags.py::test_invalid_tags_rejected PASSED`, `tests/test_tags_cli.py::test_invalid_tag_changes_nothing PASSED` | PASS |
| REQ-007 | Untag of a missing tag → notice, exit 0 | T004 | test | `tests/test_tags_cli.py::test_untag_missing_tag_notice PASSED` | PASS |
| REQ-008 | Removing a bookmark detaches its tags | T001, T003 | test | `tests/test_store_tags.py::test_rm_cascades_tags PASSED` | PASS |
| REQ-009 | Tag identity is exact, including case | T003 | test | `tests/test_store_tags.py::test_tag_identity_is_case_sensitive PASSED` | PASS |
| REQ-010 | List lines fit the terminal width | T005, T008 | manual | `tests/test_render.py::test_row_fits_width PASSED` covers the pure function only; T008 blocked (real terminal needed) | NEEDS-HUMAN |

## Must Not Checks

| MN-ID | Statement (short) | Check | Evidence | Result |
|---|---|---|---|---|
| MN-01 | Tagging never changes URL or title | test | `tests/test_store_tags.py::test_tagging_keeps_url_and_title PASSED` | PASS |
| MN-02 | Upgrade needs no manual step | test | `tests/test_migration.py::test_upgrade_v1_to_v2 PASSED` | PASS |

## Edge Case Coverage

| EC-ID | Spec status | Evidence | Result |
|---|---|---|---|
| EC-01 | covered | `tests/test_tags.py::test_length_boundary PASSED` | PASS |
| EC-02 | covered | `tests/test_tags_cli.py::test_tag_without_tags_is_usage_error PASSED` | PASS |
| EC-03 | covered | `tests/test_render.py::test_row_shows_sorted_tags PASSED` | PASS |
| EC-04 | dismissed | Dismissed in spec (D-08); no check required | N/A |
| EC-05 | covered | `tests/test_tags_cli.py::test_tag_existing_is_noop PASSED` | PASS |
| EC-06 | dismissed | Dismissed in spec; existing storage error handling unchanged | N/A |
| EC-07 | dismissed | Dismissed in spec; file permissions | N/A |
| EC-08 | covered | `tests/test_store_tags.py::test_tag_identity_is_case_sensitive PASSED`, `tests/test_tags.py::test_invalid_tags_rejected PASSED` | PASS |
| EC-09 | covered | `tests/test_store_tags.py::test_rm_cascades_tags PASSED` | PASS |
| EC-10 | covered | `tests/test_tags_cli.py::test_untag_missing_tag_notice PASSED` | PASS |

## Success Metrics

| SC-ID | Target | Evidence | Result |
|---|---|---|---|
| SC-01 | At most 1 s for 10,000 bookmarks | `tests/test_perf.py::test_filter_10k_under_1s PASSED` (measured 0.21 s) | PASS |
| SC-02 | Requesters of #12 and #19 confirm | Planned measurement 2026-12-31 (30 days after release) | NOT-RUN |

## Constitution Compliance

| Principle | Check | Evidence | Result |
|---|---|---|---|
| P-01 | `pytest -q` | exit 0, 147 passed; each new behavior has a test listed above | PASS |
| P-02 | `mypy --strict src` | exit 0 | PASS |
| P-03 | `ruff check . && ruff format --check .` | exit 0 | PASS |
| P-04 | `tests/test_packaging.py::test_no_runtime_dependencies` | PASSED | PASS |
| P-05 | migration test + transaction review | `tests/test_migration.py::test_upgrade_v1_to_v2 PASSED`; `src/bm/cli.py` tag/untag handlers call `store.transaction()` [ASSUMED line numbers not recorded] | PASS |
| P-06 | `tests/test_cli_contract.py` | PASSED (11 tests, including new tag/untag cases) | PASS |

## Traceability

- **Spec → Plan:** None
- **Plan → Tasks:** None
- **Tasks → Code:** None
- **Reuse check:** None

## Scope Drift

- **Files changed outside the File Plan:** None
- **Behavior built that the spec puts out of scope:** None

## Human Verification Needed

1. In GNOME Terminal, iTerm2, and tmux, resize to 80 columns, add a bookmark with a 100-character title, tag it `python work`, and run `bm list` — expected: the line does not wrap, ends with `[python, work]`, and the title ends with `…` — why not automated: terminal width detection (`shutil.get_terminal_size`) behaves differently per terminal and cannot be reproduced under pytest's captured stdout.

## Accepted Deviations

None

## Gaps

None
