---
template: review@1.0.0
feature: 0001-bookmark-tags
target: spec.md
target_sha256: 9aa934439c9b9f174e3168ce29de5a52aad2619620d2cb5efb0d21c5dd4fd329
lenses: [product, qa]
scope_mode: hold
execution: sequential
max_rounds: 3
created: 2026-11-04
updated: 2026-11-05
---

# Review: 0001-bookmark-tags / spec.md

## Round 1 (2026-11-04)

### Structural Pre-check

| Check | Result | Notes |
|---|---|---|
| Required template sections | NOT-RUN | No validate script installed in this project; manual read found all 15 sections present. |
| ID format and uniqueness | FAIL | Must Not MN-01 "Related REQ" cites `REQ-1` (not 3-digit format). |
| Open [NEEDS CLARIFICATION] markers | 1 | REQ-002 scenario |
| Leftover placeholders or guide comments | FAIL | Edge Cases rows EC-04 and EC-08 have empty Case, Related REQ, Status, and Resolution cells. |

### Premises

| # | Premise | Evidence in document | Status |
|---|---|---|---|
| 1 | Users need a way to group bookmarks. | "Users have asked for tags." | unsupported |
| 2 | Flat tags (not folders) are the right grouping. | "[ASSUMED] Users want tags rather than folders." | unsupported |
| 3 | Filtering by a single tag is enough. | none | unsupported |
| 4 | Collections stay below 10,000 bookmarks. | "[ASSUMED] Collections stay below 10,000 bookmarks." | unsupported |

### Findings

- **F1** [MAJOR] (confidence: 8/10) `spec.md#Problem & Goals` — The evidence line states a belief, not a source; premises 1 and 2 have no support. → Cite the requests (issue numbers, counts) or record the premise as an accepted risk. [ASK]
  - Lens: product
  - Evidence: "Users have asked for tags."
- **F2** [MAJOR] (confidence: 9/10) `spec.md#SC-01` — Success is not measurable: no metric, no threshold, no date. Premise 4 is untested. → Replace with a timed filter on a 10,000-bookmark collection and a post-release confirmation from the requesters, with a date. [ASK]
  - Lens: product
  - Evidence: "Users find bookmarks faster. | Faster than today | After release"
- **F3** [MINOR] (confidence: 7/10) `spec.md#Scope` — Out of Scope omits things a reader will expect from "tags": filtering by several tags, renaming a tag, listing all tags, tagging at `bm add`. Premise 3 is unstated. (scope_mode hold: this records cuts the spec already implies; it adds nothing.) → List them with reasons. [ASK]
  - Lens: product
  - Evidence: "Out of scope: Tag colors — not needed for a terminal tool."
- **F4** [MAJOR] (confidence: 9/10) `spec.md#REQ-004` — "in a readable way" is not observable; a tester cannot decide pass or fail. → State format and order; put terminal-width behavior in its own REQ, verified manually because it depends on the real terminal. [ASK]
  - Lens: qa
  - Evidence: "shall show each bookmark's tags in the `bm list` output in a readable way."
- **F5** [MAJOR] (confidence: 9/10) `spec.md#REQ-002` — The error path of untag is open (clarification marker); only the happy path has a scenario. → Decide the outcome for a tag the bookmark does not carry and add a REQ with a scenario. [ASK]
  - Lens: qa
  - Evidence: "[NEEDS CLARIFICATION: what happens when the tag is not on the bookmark?]"
- **F6** [MAJOR] (confidence: 8/10) `spec.md#EC-05` — Unresolved edge case blocks a P1 scenario: re-tagging with an existing tag and removing a tagged bookmark have no defined outcome. → Make re-tagging a no-op inside REQ-001; add a REQ that removing a bookmark detaches its tags. [ASK]
  - Lens: qa
  - Evidence: "Tagging a bookmark with a tag it already has; deleting a bookmark that has tags. | REQ-001 | unresolved | Not decided."
- **F7** [MAJOR] (confidence: 8/10) `spec.md#EC-08` — Letter case and non-ASCII tags are not decided; `bm tag 5 Work` after `work` has no defined result. → Decide. Options: 1. treat tags case-insensitively and store lowercase (recommended); 2. keep exact match including case. Add a REQ either way. [ASK]
  - Lens: qa
  - Evidence: "| EC-08 | encoding, locale, precision | | | | |"
- **F8** [MINOR] (confidence: 7/10) `spec.md#EC-04` — Concurrency row is blank. → Dismiss with a reason (single-user local tool) or add a REQ. [ASK]
  - Lens: qa
  - Evidence: "| EC-04 | concurrency | | | | |"
- **F9** [MINOR] (confidence: 10/10) `spec.md#MN-01` — Malformed ID in Related REQ. → Change `REQ-1` to `REQ-001`. [AUTO-FIX]
  - Lens: qa
  - Evidence: "REQ-1, REQ-002"

### Dropped

| Lens | Finding | Reason |
|---|---|---|
| product | Propose tag colors or emoji tags for quicker scanning. | Out of scope; scope_mode is hold and the spec already rules out colors. |
| qa | REQ-002 has no error scenario. | Duplicate of F5. |

### Not Judged

- CLI help text, exit-code table, and machine-readable output for the new commands — belongs to the plan review (engineering and ux lenses are not in the spec lens set for size M).
- How tags are stored and how the upgrade works — implementation detail for plan.md; MN-02 states the observable requirement.

### Applied Changes

| Finding | Change made | Approval |
|---|---|---|
| F1 | Problem & Goals: Problem adds frequency; Evidence cites issues #12, #19 and the maintainer's collection; do-nothing outcome made specific. | D-01 |
| F2 | SC-01 rewritten (10,000 bookmarks, at most 1 s, measured during verify); SC-02 added (requester confirmation, 2026-12-31). | D-02 |
| F3 | Out of scope gains four items with reasons. | D-03 |
| F4 | REQ-004 rewritten (sorted, comma-separated, after title); REQ-010 added (fit terminal width, P3). | D-04 |
| F5 | Marker removed from REQ-002; REQ-007 added; EC-10 added. | D-05 |
| F6 | REQ-001 statement and second scenario cover re-tagging; REQ-008 added; EC-05 covered; EC-09 added. | D-06 |
| F7 | REQ-009 added (exact match including case); EC-08 covered. | D-07 |
| F8 | EC-04 dismissed with reason. | D-08 |
| F9 | MN-01 Related REQ changed to `REQ-001, REQ-002`. | AUTO-FIX |

## Round 2 (2026-11-05)

### Structural Pre-check

| Check | Result | Notes |
|---|---|---|
| Required template sections | NOT-RUN | No validate script installed; manual read found all 15 sections present. |
| ID format and uniqueness | PASS | REQ-001 to REQ-010, MN-01 to MN-02, EC-01 to EC-10, SC-01 to SC-02; no duplicates. |
| Open [NEEDS CLARIFICATION] markers | 0 | |
| Leftover placeholders or guide comments | PASS | |

### Premises

N/A — premises are checked in round 1 only.

### Findings

NO FINDINGS

Both lenses re-ran their checklists against the updated spec. product: every SC has metric, target, and date; Out of Scope lists the expected-but-missing items. qa: every REQ has an observable outcome, REQ-010 is the only manual check, and every edge-case row has a status.

### Dropped

None

### Not Judged

None

### Applied Changes

N/A — no findings left to apply in round 2.

## Decision Ledger

| ID | Findings | Decision | Proposed by | Status | Answer | Applied in |
|---|---|---|---|---|---|---|
| D-01 | F1 | Cite issues #12 and #19 and the maintainer's collection as evidence. | product | approved | "Use #12 and #19, and say I have about 400 bookmarks myself." | Round 1 |
| D-02 | F2 | SC-01 = filter 10,000 bookmarks within 1 s at verify; SC-02 = both requesters confirm 30 days after release. | product | approved | "1 (recommended) is fine." | Round 1 |
| D-03 | F3 | Put multi-tag filter, rename, tag listing, and tagging at add time out of scope. | product | approved | "Yes, all four out for now." | Round 1 |
| D-04 | F4 | Tags sorted, comma-separated in brackets after the title; separate P3 REQ for terminal width, verified manually. | qa | approved | "Approve. Manual check for the width is OK." | Round 1 |
| D-05 | F5 | Untag of a missing tag: notice on stderr, other tags still removed, exit 0. | qa | approved | "Option 1." | Round 1 |
| D-06 | F6 | Re-tagging is a no-op; removing a bookmark detaches its tags. | qa | approved | "Approve both." | Round 1 |
| D-07 | F7 | Tag identity: exact match including case. | qa | approved | "2 — exact match. Keep it simple for now." | Round 1 |
| D-08 | F8 | Dismiss concurrency: single-user local tool, each command all-or-nothing. | qa | approved | "Dismiss." | Round 1 |

## Summary

- Rounds run: 2 / 3 (stop reason: converged)
- Open findings: BLOCKER 0 · MAJOR 0 · MINOR 0
- Deferred decisions: none

Gate: PASS
