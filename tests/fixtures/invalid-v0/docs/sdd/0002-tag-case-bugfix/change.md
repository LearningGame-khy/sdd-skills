---
template: change@1.0.0
feature: 0002-tag-case-bugfix
target: 0001-bookmark-tags
change_type: bugfix
size: XS
status: merged
created: 2026-11-20
updated: 2026-11-24
---

# Change: Compare tags case-insensitively and store them lowercase

## Intent

Make `Work` and `work` the same tag by storing every tag in lowercase, because users end up with split tag groups that `bm list --tag` cannot combine.

## Baseline

| Item | Value |
|---|---|
| Target spec | `docs/sdd/0001-bookmark-tags/spec.md` |
| Target `updated` | 2026-11-12 |
| Target SHA-256 | ae3e31938b66a89f2540333ce3e4c9434212a6372b434e454724d92e05db593b |
| Highest REQ-ID in target | REQ-010 |
| Requirements involved | REQ-009, REQ-001, REQ-003 |

## Behavior Analysis

- **Current (wrong) behavior:** When the user runs `bm tag 5 Work` while bookmark 5 carries `work`, the bookmark manager shall store `Work` as a second, separate tag.
- **Expected behavior:** The bookmark manager shall convert every tag to lowercase before storing or comparing it.
- **Unchanged behavior:**
  - When the user runs `bm list --tag <tag>`, the bookmark manager shall list only the bookmarks that carry that tag (REQ-003).
  - If a tag is not 1 to 32 characters of letters, digits, `-` or `_`, then the bookmark manager shall reject the whole command with exit status 2 (REQ-006).
  - If the user runs `bm untag <id> <tag>` and the bookmark does not carry that tag, then the bookmark manager shall print a notice and exit with status 0 (REQ-007).
  - When the user removes a bookmark, the bookmark manager shall detach all of its tags (REQ-008).
- **Spec or code at fault:** spec is wrong

## Added Requirements

None

## Modified Requirements

### REQ-009: Tag identity

- **Statement:** The bookmark manager shall convert every tag to lowercase before storing or comparing it.
- **Previous:** The bookmark manager shall treat two tags as the same tag only when their text is identical, including letter case.
- **Reason:** D-07 in 0001 chose exact match "for now"; in use, `Work` and `work` became two tags and `bm list --tag work` missed half of the bookmarks (user report, 2026-11-19).
- **Scenarios:**
  - Given bookmark 5 has tag `work`, when the user runs `bm tag 5 Work`, then bookmark 5 has exactly one tag, `work`.
  - Given bookmark 5 has tag `work`, when the user runs `bm list --tag WORK`, then bookmark 5 is listed.
  - Given a collection stored before this change with tags `Work` on bookmark 1 and `work` on bookmark 2, when the user runs any `bm` command, then both bookmarks carry the single tag `work`.

## Removed Requirements

None

## Must Not Changes

| Operation | ID | Statement | Verification |
|---|---|---|---|
| added | MN-03 | The bookmark manager shall not drop any bookmark-to-tag link when it merges tags that differ only in letter case. | test |

## Protected Behavior

| Requirement or behavior | Regression check | Task |
|---|---|---|
| REQ-003 | `tests/test_list_cli.py::test_list_filter_by_tag` | T004 |
| REQ-006 | `tests/test_tags.py::test_invalid_tags_rejected` | T004 |
| REQ-007 | `tests/test_tags_cli.py::test_untag_missing_tag_notice` | T004 |
| REQ-008 | `tests/test_store_tags.py::test_rm_cascades_tags` | T004 |
| MN-02 | `tests/test_migration.py::test_upgrade_v1_to_v2` | T004 |

## Impact

- **Code:** `src/bm/tags.py` `parse_tags()` lowercases each tag; `src/bm/migrations.py` adds `migrate_v3`; `tests/test_store_tags.py` replaces `test_tag_identity_is_case_sensitive`; `tests/test_tags.py` and `tests/test_migration.py` gain cases [ASSUMED].
- **Interfaces and data:** No CLI change. Stored data changes: migration v3 lowercases `tags.name` and merges rows that collide, moving their links to the surviving row (schema version 2 → 3) [ASSUMED]. Tier kept at XS by user decision on 2026-11-20 ("XS — only I have run 0001 so far") although stored data changes.
- **Design notes:** N/A — size XS; the only design choice is ASCII-only `str.lower()`, which is safe because REQ-006 allows only ASCII letters.

## Merge Plan

- **Preconditions:** verify-report status `passed`; Baseline still matches the target spec.
- **Conflict check:** Target `updated` is still 2026-11-12 and SHA-256 still ae3e31938b66a89f2540333ce3e4c9434212a6372b434e454724d92e05db593b on 2026-11-24; no other change targets 0001.
- **Preview:** Unified diff of `0001-bookmark-tags/spec.md` (REQ-009, Must Not, EC-08, Change History) printed in the terminal on 2026-11-24.

## Merge Record

| Merged on | Requirements merged | Approved by | Target Change History row |
|---|---|---|---|
| 2026-11-24 | REQ-009, MN-03 | User: "Looks right, merge it." | [0001 spec Change History](../0001-bookmark-tags/spec.md#change-history) |
