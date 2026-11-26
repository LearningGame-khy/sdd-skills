---
template: change@1.0.0
feature: 0002-untag-ignore-case
target: 0001-tag-bookmarks
change_type: bugfix
size: XS
size_reason: One-line fix in one module (store); no interface or stored-data change because stored tags are already case-folded
status: merged
created: 2026-11-26
updated: 2026-11-26
---

# Change: `bm untag` ignores letter case

## Intent

Make `bm untag` ignore letter case like `bm tag` and `bm list --tag` already do, so `bm untag 1 Work` removes the tag `work` as REQ-011 requires.

## Baseline

| Item | Value |
|---|---|
| Target spec | `docs/sdd/0001-tag-bookmarks/spec.md` |
| Target body SHA-256 | fef411c57470099866ca61fc1d87cd3aa92d53ca4e5f1181bb0cbb3e263f28e6 |
| Highest IDs in target | REQ-011, MN-03, EC-09 |
| IDs involved | REQ-011, EC-07 |

## Behavior Analysis

- **Reproduce:** Given `bm add https://a.example` and `bm tag 1 work`, when the user runs `bm untag 1 Work`, then today the command exits 0 but `bm list --tag work` still prints `1	https://a.example` (found by 0001 verify, G-01).
- **Expected:** REQ-011
- **Fault:** code does not match spec

## Added Requirements

None

## Modified Requirements

<!-- repeat: one block per modified requirement -->

### REQ-011: Letter case does not matter

- **Statement:** The bm shall treat tags that differ only in letter case as the same tag in `bm tag`, `bm untag`, and `bm list --tag`.
- **Previous:** The bm shall treat tags that differ only in letter case as the same tag in `bm tag`, `bm untag`, and `bm list --tag`.
- **Reason:** Statement unchanged; adds the missing `bm untag` scenario so the defect found in 0001 verify (G-01) is covered by a test.
- **Serves:** US-1, US-2, US-3
- **Priority:** P2
- **Verification:** automated test
- **Scenarios:**
  - Given bookmark 1 tagged `Work`, when the user runs `bm list --tag work`, then the output is the line for bookmark 1.
  - Given bookmark 1 tagged `work`, when the user runs `bm tag 1 WORK`, then bookmark 1 appears once in `bm list --tag work`.
  - Given bookmark 1 tagged `work`, when the user runs `bm untag 1 Work`, then `bm list --tag work` is empty.

## Removed Requirements

None

## Other Spec Changes

None

## Protected Behavior

| Behavior | Regression check | Task |
|---|---|---|
| The bm shall continue to remove only the given tags and keep the bookmark's other tags (REQ-004) | `TagTest.test_untag_removes_only_given` | T003 |
| The bm shall continue to exit 0 when untagging a tag the bookmark does not have (REQ-004) | `TagTest.test_untag_missing_tag_ok` | T004 |
| The bm shall continue to leave other bookmarks' tags unchanged (MN-01) | `TagTest.test_other_bookmarks_untouched` | T005 |

## Impact

- **Design notes:** `Store.remove_tags` passes tags to SQL without `normalize_tag` [VERIFIED: src/bm/store.py:78]; `add_tags` and `list` already call it [VERIFIED: src/bm/store.py:63] [VERIFIED: src/bm/store.py:71]. Call `normalize_tag` in `remove_tags`, matching the 0001 plan decision "one `normalize_tag` helper used by every Store method that takes a tag".
- **Interfaces and stored data:** none — stored tags are already case-folded by `add_tags`, so no data rewrite.
- **Target plan.md rows affected:** Requirements Traceability REQ-011 (add `test_untag_ignores_case`)

| Path | Action | Component |
|---|---|---|
| src/bm/store.py | modify | store |
| tests/test_cli.py | modify | tests |

## Merge Plan

- [x] verify-report verdict is `passed`
- [x] Baseline body hash still matches the target spec
- [x] No ID appears in two operations; every modified or removed ID exists in the target
- [x] Target spec sections updated: requirements, Other Spec Changes rows, Change History
- [x] Target plan.md rows listed under Impact marked `(superseded by 0002)` or updated
- [x] Diff shown to the user: `git diff docs/sdd/0001-tag-bookmarks` in the session (REQ-011 scenario, Change History row, plan traceability row)

## Merge Record

| Merged on | IDs merged | Approved by | Target |
|---|---|---|---|
| 2026-11-26 | REQ-011 | User: "1 — yes, merge it." | `0001-tag-bookmarks/spec.md#change-history` |
