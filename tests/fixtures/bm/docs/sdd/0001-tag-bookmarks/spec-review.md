---
template: review@1.0.0
feature: 0001-tag-bookmarks
target: spec.md
lenses: [product, ux, qa]
scope_mode: hold
execution: sequential
max_rounds: 3
created: 2026-11-26
updated: 2026-11-26
---

# Review: 0001-tag-bookmarks / spec.md

<!-- repeat: one block per round (at most 3) -->

## Round 1 (2026-11-26)

- **Target body SHA-256:** 4aa4b00a35e9570ec8301a01cf2428f7b3714d530f6d59e8bcccb635145a6882

### Structural Pre-check

| Check | Result | Details |
|---|---|---|
| Required headings, no placeholders or guide comments | PASS | validate.sh: `PASS structure docs/sdd/0001-tag-bookmarks/spec.md` |
| ID format and uniqueness | PASS | validate.sh reported no ID findings; US-1..3, REQ-001..011, MN-01..03, EC-01..09, SC-01 |
| Requirement shape (EARS, Serves, Verification, scenario) | PASS | validate.sh reported no `ears` WARN after clarify |
| Open [NEEDS CLARIFICATION] markers and unresolved edge cases | PASS | 0 markers, 0 unresolved edge cases |
| Implementation details in spec (technology test) | PASS | No technology WARN; only user-visible command syntax and messages appear |

### Premises

| # | Premise | Evidence in document | Status |
|---|---|---|---|
| 1 | Users have enough bookmarks that grouping is worth building | "Feature request from the project owner (this session); no usage data exists" | unsupported |
| 2 | Scripts read `bm list` output, so its format must not change | "continue to print `bm list` without `--tag` in the existing format" (constitution P-03: "Shell scripts depend on exact output") | supported |
| 3 | Filtering by one tag at a time is enough | "one tag covers the requested use" | supported |
| 4 | Users remember which tags they attached, so they can filter and untag | none | unsupported |

### Lens Checklist

| Lens | Passed | Findings | Not applicable |
|---|---|---|---|
| product | 3, 4, 5, 6, 8, 9, 10 | 1 → dropped (taste), 2 → R1-F1 | 7 (round 1) |
| ux | 1, 4, 8, 10 | 2 → R1-F3, 3 → R1-F4, premise 4 → R1-F2 | 5, 6, 7, 9 |
| qa | 2, 3, 4, 5, 6 | 1 → R1-F6, 7 → R1-F5 | 8, 9, 10 |

### Findings

<!-- repeat: one entry per finding -->

- **R1-F1** [MAJOR] (confidence: 6/10) `spec.md#Problem & Goals` — The only evidence for the core premise is the owner's request; there is no data on how many bookmarks users keep. → Accept the owner's request as sufficient evidence for a personal tool and say so, or collect a bookmark count first. [ASK]
  - Lens: product
  - Evidence: "Feature request from the project owner (this session); no usage data exists for a personal CLI tool."
- **R1-F2** [MAJOR] (confidence: 8/10) `spec.md#US-3` — Nothing shows which tags a bookmark has (`bm list` stays tagless by REQ-007), so a user who "tagged a bookmark by mistake" must remember the tag to remove it. → Either add a way to show a bookmark's tags, or list it under Out of Scope with the reason. [ASK]
  - Lens: ux
  - Evidence: "A user tagged a bookmark by mistake and removes the tag with `bm untag 3 docs`."
- **R1-F3** [MAJOR] (confidence: 7/10) `spec.md#REQ-001` — The success output of `bm tag` and `bm untag` is not defined; scripts cannot rely on it. → State that both print nothing on success (as `bm rm` does today). [ASK]
  - Lens: ux
  - Evidence: "the bm shall attach every given tag to that bookmark and exit with status 0."
- **R1-F4** [MINOR] (confidence: 7/10) `spec.md#REQ-006` — The invalid-tag message says what happened but not what a valid tag is. → Use `bm: invalid tag '<tag>': use 1 to 32 characters without spaces`. [ASK]
  - Lens: ux
  - Evidence: "print `bm: invalid tag '<tag>'` to standard error"
- **R1-F5** [MINOR] (confidence: 7/10) `spec.md#REQ-011` — The statement covers `bm tag`, `bm untag`, and `bm list --tag`, and EC-07 includes non-ASCII letters, but the scenarios only cover `bm list --tag` and `bm tag` with ASCII letters. → Add scenarios for `bm untag 1 WORK` and for a non-ASCII pair such as `Äpfel`/`äpfel`. [ASK]
  - Lens: qa
  - Evidence: "in `bm tag`, `bm untag`, and `bm list --tag`"
- **R1-F6** [MINOR] (confidence: 6/10) `spec.md#SC-01` — "the developer laptop" is not a reproducible environment for someone other than the author. → Measure on the machine that runs verification and record it in the verify report. [ASK]
  - Lens: qa
  - Evidence: "with 10,000 bookmarks and 1,000 tags on the developer laptop"

### Dropped

| Lens | Finding | Reason |
|---|---|---|
| product | Problem does not say how often the user hits it (checklist 1) | taste only — personal tool with one user; frequency would not change any requirement |
| qa | No edge case for a data file that cannot be written | out of scope — existing `bm add`/`bm rm` behavior, not changed by this feature |

### Not Judged

- Whether tag lookups meet SC-01 with the chosen storage — engineering lens at plan review.
- How the stored data is upgraded for REQ-008 — plan.

### Applied Changes

| Finding | Change made | Approval |
|---|---|---|
| R1-F1 | Evidence line now states the owner's request is accepted as sufficient evidence for a single-user tool | D-01 |
| R1-F2 | Out of Scope gains "Showing which tags a bookmark has" with reason | D-02 |
| R1-F3 | REQ-001 and REQ-004 statements now say "print nothing"; scenarios check empty output | D-03 |
| R1-F4 | REQ-006 message changed to `bm: invalid tag '<tag>': use 1 to 32 characters without spaces` | D-04 |
| R1-F6 | SC-01 now measured on the machine that runs verification, recorded in the verify report | D-06 |

## Decision Ledger

| ID | Findings | Decision | Proposed by | Status | Answer | Applied in |
|---|---|---|---|---|---|---|
| D-01 | R1-F1 | Accept the owner's request as the evidence and state it | product | approved | "1 — fine, it's my own tool; say that." | 1 |
| D-02 | R1-F2 | Put "show a bookmark's tags" under Out of Scope (hold mode) rather than adding a command | ux | approved | "1 — out of scope for now, I'll do `bm tags` later." | 1 |
| D-03 | R1-F3 | `bm tag`/`bm untag` print nothing on success | ux | approved | "1 — silent, like rm." | 1 |
| D-04 | R1-F4 | Extend the invalid-tag message with the rule | ux | approved | "1 — yes." | 1 |
| D-05 | R1-F5 | Add REQ-011 scenarios for untag and non-ASCII | qa | deferred | "3 — defer; the statement already says all three commands, don't bloat the spec." | – |
| D-06 | R1-F6 | Measure SC-01 on the verification machine and record it | qa | approved | "1 — ok." | 1 |

## Summary

- Rounds run: 1 / 3 (stop reason: converged)
- Open findings: BLOCKER 0 · MAJOR 0 · MINOR 0
- Deferred decisions: D-05

Gate: PASS
