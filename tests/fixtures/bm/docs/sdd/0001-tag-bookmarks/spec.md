---
template: spec@1.0.0
feature: 0001-tag-bookmarks
size: M
size_reason: Adds two commands and a list filter (interface change) and stores new per-bookmark data
status: verified
created: 2026-11-26
updated: 2026-11-26
---

# Tag bookmarks

## Summary

Bookmarks can only be found by scrolling the full `bm list` output.
Users can attach and detach short tags (`bm tag`, `bm untag`) and filter the list by one tag (`bm list --tag`).
Finding a group of related bookmarks takes one command instead of reading the whole list.

## Problem & Goals

- **Problem:** A user with more than a few dozen bookmarks cannot group them or show only the related ones; `bm list` always prints everything.
- **Evidence:** Feature request from the project owner (this session). For a single-user tool the owner's request is accepted as sufficient evidence; no usage data exists.
- **Existing workarounds:** Putting a keyword in the title and piping `bm list` through `grep`. Titles are optional and limited to one, so a bookmark cannot be in two groups, and `grep` also matches URLs.
- **If we do nothing:** Users keep grepping titles, and bookmarks without titles stay unfindable by topic.
- **Goals:** Attach several tags to a bookmark, remove them, and list only the bookmarks that carry a given tag, without breaking existing scripts that read `bm list`.

## Users & Scenarios

### US-1: Tag a bookmark (Priority: P1)

A user who has just added a bookmark attaches one or more tags to it, for example `bm tag 3 python docs`.

- **Independent check:** Run `bm tag` on an existing bookmark, then `bm list --tag python` shows it.

### US-2: List bookmarks with a tag (Priority: P1)

A user wants to see only the bookmarks about one topic and runs `bm list --tag python`.

- **Independent check:** With bookmarks tagged differently, `bm list --tag python` prints exactly the tagged ones, in the same line format as `bm list`.

### US-3: Remove a tag (Priority: P2)

A user tagged a bookmark by mistake and removes the tag with `bm untag 3 docs`.

- **Independent check:** After `bm untag`, `bm list --tag docs` no longer shows the bookmark and its other tags remain.

## Requirements

### REQ-001: Attach tags

- **Statement:** When the user runs `bm tag <id> <tag>...` for an existing bookmark, the bm shall attach every given tag to that bookmark, print nothing, and exit with status 0.
- **Serves:** US-1
- **Priority:** P1
- **Verification:** automated test
- **Scenarios:**
  - Given bookmark 1 has no tags, when the user runs `bm tag 1 python docs`, then the command prints nothing, `bm list --tag python` and `bm list --tag docs` both show bookmark 1, and the exit status is 0.

### REQ-002: Re-tagging is harmless

- **Statement:** When the user attaches a tag that the bookmark already has, the bm shall keep exactly one copy of that tag and exit with status 0.
- **Serves:** US-1
- **Priority:** P2
- **Verification:** automated test
- **Scenarios:**
  - Given bookmark 1 has tag `python`, when the user runs `bm tag 1 python python`, then bookmark 1 appears once in `bm list --tag python` and the exit status is 0.

### REQ-003: Filter the list by tag

- **Statement:** When the user runs `bm list --tag <tag>`, the bm shall print only the bookmarks that carry that tag, in the same order and line format as `bm list`.
- **Serves:** US-2
- **Priority:** P1
- **Verification:** automated test
- **Scenarios:**
  - Given bookmark 1 tagged `python` and bookmark 2 tagged `rust`, when the user runs `bm list --tag python`, then the output is exactly the line for bookmark 1.
  - Given no bookmark carries tag `go`, when the user runs `bm list --tag go`, then the output is empty and the exit status is 0.

### REQ-004: Detach tags

- **Statement:** When the user runs `bm untag <id> <tag>...` for an existing bookmark, the bm shall remove every given tag from that bookmark, keep its other tags, print nothing, and exit with status 0.
- **Serves:** US-3
- **Priority:** P2
- **Verification:** automated test
- **Scenarios:**
  - Given bookmark 1 has tags `python` and `docs`, when the user runs `bm untag 1 docs`, then the command prints nothing, `bm list --tag docs` does not show bookmark 1, and `bm list --tag python` still does.
  - Given bookmark 1 does not have tag `go`, when the user runs `bm untag 1 go`, then nothing changes and the exit status is 0.

### REQ-005: Unknown bookmark

- **Statement:** If the user runs `bm tag` or `bm untag` with an id that no bookmark has, then the bm shall print `bm: no bookmark with id <id>` to standard error, change no tags, and exit with status 1.
- **Serves:** US-1, US-3
- **Priority:** P1
- **Verification:** automated test
- **Scenarios:**
  - Given no bookmark 42 exists, when the user runs `bm tag 42 python`, then standard error contains `bm: no bookmark with id 42`, the exit status is 1, and `bm list --tag python` is empty.

### REQ-006: Invalid tag

- **Statement:** If any given tag is empty, is longer than 32 characters, or contains a whitespace character, then the bm shall print `bm: invalid tag '<tag>': use 1 to 32 characters without spaces` to standard error, change no tags, and exit with status 1.
- **Serves:** US-1
- **Priority:** P2
- **Verification:** automated test
- **Scenarios:**
  - Given bookmark 1 exists, when the user runs `bm tag 1 ok ""`, then standard error contains `bm: invalid tag ''`, the exit status is 1, and `bm list --tag ok` is empty.
  - Given bookmark 1 exists, when the user runs `bm tag 1` with a 33-character tag, then the exit status is 1; with a 32-character tag, the exit status is 0.
  - Given bookmark 1 exists, when the user runs `bm tag 1 "two words"`, then standard error contains `bm: invalid tag 'two words'` and the exit status is 1.

### REQ-007: Plain list output stays the same

- **Statement:** The bm shall continue to print `bm list` without `--tag` in the existing format of one `<id><TAB><url><TAB><title>` line per bookmark, without tags.
- **Serves:** US-2
- **Priority:** P1
- **Verification:** automated test
- **Scenarios:**
  - Given bookmark 1 `https://a.example` with title `A` and tag `python`, when the user runs `bm list`, then the output is exactly `1<TAB>https://a.example<TAB>A`.

### REQ-008: Existing bookmarks survive the upgrade

- **Statement:** When the bm opens bookmark data created by a version without tags, the bm shall keep every existing bookmark and allow tagging it.
- **Serves:** US-1
- **Priority:** P1
- **Verification:** automated test
- **Scenarios:**
  - Given bookmark data with two bookmarks written by the previous version, when the user runs `bm tag 2 python`, then `bm list` shows both bookmarks unchanged and `bm list --tag python` shows bookmark 2.

### REQ-009: Removing a bookmark removes its tags

- **Statement:** When the user removes a bookmark with `bm rm <id>`, the bm shall also remove all of that bookmark's tags.
- **Serves:** US-2
- **Priority:** P2
- **Verification:** automated test
- **Scenarios:**
  - Given bookmark 1 tagged `python`, when the user runs `bm rm 1`, then `bm list --tag python` is empty.

### REQ-010: Missing tag argument

- **Statement:** If the user runs `bm tag <id>` or `bm untag <id>` without any tag, then the bm shall print a usage message to standard error, change no tags, and exit with status 2, as for other usage errors.
- **Serves:** US-1, US-3
- **Priority:** P3
- **Verification:** automated test
- **Scenarios:**
  - Given bookmark 1 exists, when the user runs `bm tag 1`, then standard error contains `usage:` and the exit status is 2.

### REQ-011: Letter case does not matter

- **Statement:** The bm shall treat tags that differ only in letter case as the same tag in `bm tag`, `bm untag`, and `bm list --tag`.
- **Serves:** US-1, US-2, US-3
- **Priority:** P2
- **Verification:** automated test
- **Scenarios:**
  - Given bookmark 1 tagged `Work`, when the user runs `bm list --tag work`, then the output is the line for bookmark 1.
  - Given bookmark 1 tagged `work`, when the user runs `bm tag 1 WORK`, then bookmark 1 appears once in `bm list --tag work`.
  - Given bookmark 1 tagged `work`, when the user runs `bm untag 1 Work`, then `bm list --tag work` is empty.

## Must Not

| ID | Statement | Related REQ | Verification |
|---|---|---|---|
| MN-01 | The bm shall not add, remove, or change tags of any bookmark other than the one named in the command. | REQ-001, REQ-004 | automated test |
| MN-02 | The bm shall not apply some of the given tags when the command fails; a failed `bm tag` or `bm untag` leaves all tags unchanged. | REQ-005, REQ-006 | automated test |
| MN-03 | The bm shall not lose or alter existing bookmarks when it first opens data created before tags existed. | REQ-008 | automated test |

## Edge Cases

| ID | Category | Case | Related REQ | Status |
|---|---|---|---|---|
| EC-01 | repetition and idempotency | The same tag is given twice in one command, or a tag already present is added again | REQ-002 | covered |
| EC-02 | empty or missing input | `bm tag 1` with no tag at all | REQ-010 | covered |
| EC-03 | empty or missing input | An empty string or whitespace-only tag | REQ-006 | covered |
| EC-04 | boundary | `bm list --tag` for a tag no bookmark carries | REQ-003 | covered |
| EC-05 | empty or missing input | `bm untag` of a tag the bookmark does not have | REQ-004 | covered |
| EC-06 | failure and timeout | The id in `bm tag`/`bm untag` does not exist | REQ-005 | covered |
| EC-07 | encoding/locale/precision | Tags that differ only in letter case (`Work` and `work`) or use non-ASCII letters | REQ-011 | covered |
| EC-08 | repetition and idempotency | A tagged bookmark is removed and its id is never reused | REQ-009 | covered |
| EC-09 | boundary | Tags of exactly 32 and 33 characters | REQ-006 | covered |

- **Dismissed categories:** ordering and timing — each command is a single short operation with no scheduling; concurrency — single-user local tool, concurrent runs are already not handled by `bm add`/`bm rm` and are out of scope; permission and access — the data file belongs to the user and no new access path is added.

## Key Entities

| Entity | Meaning | Relationships |
|---|---|---|
| Bookmark | A saved URL with an optional title and a numeric id | Has zero or more tags |
| Tag | A short label the user attaches to bookmarks to group them | Attached to zero or more bookmarks; exists only while attached to at least one |

## Success Metrics

| ID | Metric | Target | When measured |
|---|---|---|---|
| SC-01 | Time for `bm list --tag <tag>` with 10,000 bookmarks and 1,000 tags, on the machine that runs verification (recorded in the verify report) | Under 1 second | before release |

## Scope

- **In scope:** US-1 to US-3.
- **Out of scope:**
  - Filtering by several tags at once (AND/OR) — one tag covers the requested use; can be added later.
  - Renaming a tag across all bookmarks — not requested.
  - Listing all existing tags with counts — not requested.
  - Tagging at `bm add` time — keeps `bm add` unchanged this time.
  - Showing which tags a bookmark has — `bm list` keeps its format (REQ-007); a separate command is a planned follow-up.
- **Adjacent expectations:**
  - `bm add`, `bm rm`, and the database location options keep working as today.

## Assumptions

- `bm untag` of a tag the bookmark does not have is not an error (REQ-004); confirmed in Clarifications.
- [ASSUMED] Non-ASCII letters are allowed in tags and their case is folded the same way as ASCII letters (REQ-011).

## Readiness

| Dimension | Rating | Gap |
|---|---|---|
| Goal | Clear | - |
| Scope | Clear | - |
| Constraints | Clear | - |
| Acceptance | Clear | - |

## Clarifications

### Session 2026-11-26

- Q: Should `bm list` also show each bookmark's tags, changing its output format? → A: No; `bm list` output stays exactly as today, tags are only used for filtering. (updated: REQ-007)
- Q: Which characters and what maximum length are allowed in a tag? → A: 1 to 32 characters, no whitespace; any other character is allowed. (updated: REQ-006, EC-09)
- Q: What should `bm tag 1` with no tag do? → A: Usage error to standard error with exit status 2, like other missing arguments. (updated: REQ-010, EC-02)
- Q: Are `Work` and `work` the same tag? → A: Yes, letter case is ignored everywhere. (updated: REQ-011, EC-07, Assumptions)
- Q: Is `bm untag` of a tag the bookmark does not have an error? → A: No, it is silently ignored with exit status 0. (updated: REQ-004, Assumptions)

## Open Questions

None

## Change History

| Change | Merged | Type | IDs affected |
|---|---|---|---|
| 0002-untag-ignore-case | 2026-11-26 | bugfix | REQ-011 |
