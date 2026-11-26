---
template: spec@1.0.0
feature: 0001-bookmark-tags
size: M
status: implementing
created: 2026-11-03
updated: 2026-11-24
---

# Bookmark Tags

## Summary

Users can attach short text tags to bookmarks, remove them, and list only the bookmarks that carry a given tag. Today the only way to find a bookmark is to scroll the full list, which stops working once a collection grows past a few hundred entries.

## Problem & Goals

- **Problem:** Users with collections of several hundred bookmarks cannot group them, so finding one means scanning the whole `bm list` output, several times a day for active users.
- **Evidence:** Issue tracker requests #12 ("tags or folders?") and #19 ("grep on titles misses untitled bookmarks"); the maintainer's own collection has about 400 bookmarks (user answer, D-01).
- **If we do nothing:** Users keep piping `bm list` through `grep` on titles, which misses every bookmark saved without a title; reporters of #12 and #19 said they would switch tools.
- **Goals:** Let a user group bookmarks with tags and list one group at a time, in one command each.

## Users & Scenarios

### US-1: Tag a bookmark and find it again (Priority: P1)

A user adds tags to a bookmark they just saved, then later lists only the bookmarks with one of those tags.

- **Independent check:** Add a bookmark, tag it `work`, run `bm list --tag work`, and see only that bookmark.

### US-2: Remove a tag that no longer fits (Priority: P2)

A user removes a tag from a bookmark; the bookmark no longer appears when filtering by that tag.

- **Independent check:** Tag a bookmark `todo`, untag it, and confirm `bm list --tag todo` no longer shows it.

## Requirements

### REQ-001: Add tags to a bookmark

- **Statement:** When the user runs `bm tag <id> <tag>...`, the bookmark manager shall attach every given tag that the bookmark does not already carry to the bookmark with that id.
- **Priority:** P1
- **Scenarios:**
  - Given bookmark 5 has no tags, when the user runs `bm tag 5 work python`, then `bm list` shows bookmark 5 with tags `python, work`.
  - Given bookmark 5 has tag `work`, when the user runs `bm tag 5 work work`, then bookmark 5 still has tag `work` exactly once and the exit status is 0.

### REQ-002: Remove tags from a bookmark

- **Statement:** When the user runs `bm untag <id> <tag>...`, the bookmark manager shall detach every given tag from the bookmark with that id.
- **Priority:** P1
- **Scenarios:**
  - Given bookmark 5 has tags `python, work`, when the user runs `bm untag 5 work`, then bookmark 5 has only tag `python`.

### REQ-003: Filter the list by tag

- **Statement:** When the user runs `bm list --tag <tag>`, the bookmark manager shall list only the bookmarks that carry that tag.
- **Priority:** P1
- **Scenarios:**
  - Given bookmarks 1 and 2 are tagged `work` and bookmark 3 is not, when the user runs `bm list --tag work`, then the output lists bookmarks 1 and 2 only.
  - Given no bookmark is tagged `zzz`, when the user runs `bm list --tag zzz`, then stdout shows `No bookmarks tagged 'zzz'.` and the exit status is 0.

### REQ-004: Show tags in the list

- **Statement:** When `bm list` prints a bookmark that has tags, the bookmark manager shall print the tags after the title, sorted alphabetically and separated by `, `.
- **Priority:** P2
- **Scenarios:**
  - Given bookmark 5 has tags `work` and `python`, when the user runs `bm list`, then bookmark 5's line ends with `[python, work]`.
  - Given bookmark 6 has no tags, when the user runs `bm list`, then bookmark 6's line has no brackets.

### REQ-005: Unknown bookmark id

- **Statement:** If the user runs `bm tag` or `bm untag` with an id that does not exist, then the bookmark manager shall print an error to stderr, exit with status 1, and change no data.
- **Priority:** P1
- **Scenarios:**
  - Given no bookmark 99 exists, when the user runs `bm tag 99 work`, then stderr shows `bm: no bookmark with id 99`, the exit status is 1, and no tag is stored.

### REQ-006: Invalid tag text

- **Statement:** If a `bm tag` or `bm untag` command has no tag argument, or any tag that is not 1 to 32 characters of letters, digits, `-` or `_`, then the bookmark manager shall reject the whole command with exit status 2 and change no data.
- **Priority:** P1
- **Scenarios:**
  - Given bookmark 5 exists, when the user runs `bm tag 5 ok "bad tag"`, then the exit status is 2 and bookmark 5 gains neither tag.
  - Given bookmark 5 exists, when the user runs `bm tag 5`, then the exit status is 2 and stderr shows the usage line.

### REQ-007: Remove a tag the bookmark does not have

- **Statement:** If the user runs `bm untag <id> <tag>` and the bookmark does not carry that tag, then the bookmark manager shall print a notice to stderr, still detach the other given tags, and exit with status 0.
- **Priority:** P2
- **Scenarios:**
  - Given bookmark 5 has tag `python` only, when the user runs `bm untag 5 work python`, then stderr shows `bm: bookmark 5 has no tag 'work'`, bookmark 5 has no tags, and the exit status is 0.

### REQ-008: Removing a bookmark removes its tags

- **Statement:** When the user removes a bookmark with `bm rm <id>`, the bookmark manager shall detach all of that bookmark's tags.
- **Priority:** P1
- **Scenarios:**
  - Given bookmark 5 is the only bookmark tagged `work`, when the user runs `bm rm 5`, then `bm list --tag work` shows `No bookmarks tagged 'work'.`

### REQ-009: Tag identity

- **Statement:** The bookmark manager shall convert every tag to lowercase before storing or comparing it.
- **Priority:** P1
- **Scenarios:**
  - Given bookmark 5 has tag `work`, when the user runs `bm tag 5 Work`, then bookmark 5 has exactly one tag, `work`.
  - Given bookmark 5 has tag `work`, when the user runs `bm list --tag WORK`, then bookmark 5 is listed.
  - Given a collection stored before this change with tags `Work` on bookmark 1 and `work` on bookmark 2, when the user runs any `bm` command, then both bookmarks carry the single tag `work`.

### REQ-010: List lines fit the terminal

- **Statement:** While stdout is a terminal, when `bm list` prints a bookmark line longer than the terminal width, the bookmark manager shall shorten the title so that the line, including its tags, fits the terminal width.
- **Priority:** P3
- **Scenarios:**
  - Given an 80-column terminal and a bookmark with a 100-character title and tags `python, work`, when the user runs `bm list`, then the line is at most 80 characters, ends with `[python, work]`, and the title ends with `…`.

## Must Not

| ID | Statement | Related REQ | Verification |
|---|---|---|---|
| MN-01 | The bookmark manager shall not change a bookmark's URL or title when tags are added or removed. | REQ-001, REQ-002 | test |
| MN-02 | The bookmark manager shall not require any manual step from a user to keep existing bookmarks usable after upgrading. | REQ-001 | test |
| MN-03 | The bookmark manager shall not drop any bookmark-to-tag link when it merges tags that differ only in letter case. | REQ-009 | test |

## Edge Cases

| ID | Category | Case | Related REQ | Status | Resolution or reason |
|---|---|---|---|---|---|
| EC-01 | boundary | A tag of exactly 32 characters is accepted; 33 is rejected. | REQ-006 | covered | REQ-006 sets the limit. |
| EC-02 | empty or missing input | `bm tag 5` with no tag. | REQ-006 | covered | Rejected as a usage error. |
| EC-03 | ordering and timing | Order in which tags are shown. | REQ-004 | covered | Sorted alphabetically. |
| EC-04 | concurrency | Two `bm` commands change the same bookmark at the same moment. | – | dismissed | Single-user local tool; each command is all-or-nothing (D-08). |
| EC-05 | repetition and idempotency | Tagging a bookmark with a tag it already has, or the same tag twice in one command. | REQ-001 | covered | The tag is kept once; exit status 0. |
| EC-06 | failure and timeout | The collection file cannot be written. | – | dismissed | Existing storage error handling applies unchanged; not specific to tags. |
| EC-07 | permission and access | Another user's collection. | – | dismissed | Single-user local tool; access is governed by file permissions. |
| EC-08 | encoding, locale, precision | `Work` and `work`; non-ASCII letters such as `café`. | REQ-009, REQ-006 | covered | Case-insensitive, stored lowercase (0002-tag-case-bugfix, replaces D-07); only ASCII letters, digits, `-`, `_` allowed. |
| EC-09 | repetition and idempotency | A bookmark that carries tags is removed. | REQ-008 | covered | Its tags are detached (D-06). |
| EC-10 | empty or missing input | `bm untag` with a tag the bookmark does not carry. | REQ-007 | covered | Notice on stderr, exit 0 (D-05). |

## Key Entities

| Entity | Meaning | Relationships |
|---|---|---|
| Bookmark | A saved URL with an id and optional title. | Has zero or more tags. |
| Tag | A short label a user attaches to bookmarks. | Attached to zero or more bookmarks; exists only while at least one bookmark carries it. |

## Success Metrics

| ID | Metric | Target | When measured |
|---|---|---|---|
| SC-01 | Time for `bm list --tag <tag>` on a collection of 10,000 bookmarks with 5 tags each | At most 1 second on the CI runner | During sdd-verify |
| SC-02 | Requesters of issues #12 and #19 confirm tags solve their problem | Both confirm | 30 days after release (2026-12-31) |

## Scope

- **In scope:** Adding and removing tags on one bookmark per command; filtering `bm list` by one tag; showing tags in `bm list`; detaching tags when a bookmark is removed.
- **Out of scope:**
  - Tag colors — not needed for a terminal tool.
  - Filtering by several tags at once (AND / OR) — one tag covers both requests in #12 and #19 (D-03).
  - Renaming a tag across all bookmarks — can be done with untag and tag; revisit if requested (D-03).
  - A command that lists all tags with counts — not requested yet (D-03).
  - Tagging at `bm add` time — keeps `bm add` unchanged in this feature (D-03).
- **Adjacent expectations:**
  - The existing `bm add`, `bm list`, and `bm rm` commands keep working as today, apart from REQ-004, REQ-008, and REQ-010.

## Assumptions

- [ASSUMED] Collections stay below 10,000 bookmarks; SC-01 checks that size.
- [ASSUMED] Users want flat tags rather than nested folders; neither #12 nor #19 asks for nesting.

## Readiness

| Dimension | Rating | Gap |
|---|---|---|
| Goal | Clear | |
| Scope | Clear | |
| Constraints | Clear | |
| Acceptance | Clear | |

## Clarifications

### Session 2026-11-05

- Q: What evidence supports the need for tags? → A: Issues #12 and #19; maintainer's own collection of about 400 bookmarks. (updated: Problem & Goals)
- Q: How is success measured? → A: 10,000-bookmark filter within 1 second, plus confirmation from #12 and #19 requesters. (updated: SC-01, SC-02)
- Q: Which expected features are out of scope? → A: Multi-tag filter, rename, tag listing, tagging at add time. (updated: Scope)
- Q: What does "readable" mean for tags in the list? → A: Sorted, comma-separated in brackets after the title; long lines shortened to the terminal width. (updated: REQ-004, REQ-010)
- Q: What happens when untagging a tag the bookmark does not carry? → A: Notice on stderr, exit 0. (updated: REQ-007, EC-10)
- Q: What happens to tags when a bookmark is removed? → A: They are detached. (updated: REQ-008, EC-09)
- Q: Are `Work` and `work` the same tag? → A: No, keep exact match for now. (updated: REQ-009, EC-08)
- Q: Can two commands run at once? → A: Dismiss; single user. (updated: EC-04)

## Open Questions

None

## Change History

| Change | Merged | Type | Requirements affected |
|---|---|---|---|
| 0002-tag-case-bugfix | 2026-11-24 | bugfix | REQ-009, MN-03 |
