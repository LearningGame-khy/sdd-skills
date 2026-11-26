---
template: review@1.0.0
feature: 0001-tag-bookmarks
target: plan.md
lenses: [engineering, ux, qa]
scope_mode: hold
execution: sequential
max_rounds: 3
created: 2026-11-26
updated: 2026-11-26
---

# Review: 0001-tag-bookmarks / plan.md

<!-- repeat: one block per round (at most 3) -->

## Round 1 (2026-11-26)

- **Target body SHA-256:** 4e229df43fd129a988cd55bbc80772b88466875df99fd3015ce94d22145814f7

### Structural Pre-check

| Check | Result | Details |
|---|---|---|
| Required headings, no placeholders or guide comments | PASS | validate.sh: `PASS structure docs/sdd/0001-tag-bookmarks/plan.md` |
| ID format and uniqueness | PASS | No ID findings |
| Requirement shape (EARS, Serves, Verification, scenario) | N/A | Target is a plan; spec.md PASS |
| Open [NEEDS CLARIFICATION] markers and unresolved edge cases | PASS | 0 markers in plan Technical Context |
| Implementation details in spec (technology test) | N/A | Target is a plan; `PASS traceability ... all 24 spec IDs are traced` |

### Premises

| # | Premise | Evidence in document | Status |
|---|---|---|---|
| 1 | The bundled sqlite3 is available wherever bm runs | "Any OS with Python 3 and its bundled sqlite3 [ASSUMED]" | supported |
| 2 | Tags are never displayed, so storing them case-folded loses nothing | "tags are never displayed (spec Out of Scope)" | supported |
| 3 | An index on `tag` keeps `list --tag` under 1 s at 10,000 bookmarks | "index on `tag` (SC-01)" | unsupported |
| 4 | Closing the connection without commit discards a half-written tag command | "no partial write because the transaction rolls back" | unsupported |

### Lens Checklist

| Lens | Passed | Findings | Not applicable |
|---|---|---|---|
| engineering | 1, 2, 3, 5, 6, 7, 8, 9, 10, 11 | 4 → R1-F1, Risks row → R1-F2 | - |
| ux | 3, 4, 10 | 7 → R1-F3 | 1, 5, 6, 8, 9 |
| qa | 1, 2, 6, 7, 8, 10 | 9 → R1-F4 | 3, 4, 5 |

### Findings

<!-- repeat: one entry per finding -->

- **R1-F1** [MINOR] (confidence: 6/10) `plan.md#Error Handling & Failure Modes` — All-or-nothing writes (MN-02) rely on an implicit transaction being discarded when the connection closes; the design should say how the transaction is bounded. → Wrap each multi-row write in `with self.conn:` (commit on success, rollback on error). [ASK]
  - Lens: engineering
  - Evidence: "no partial write because the transaction rolls back"
- **R1-F2** [MINOR] (confidence: 7/10) `plan.md#Risks & Trade-offs` — The mitigation for a Store method that forgets `normalize_tag` is "REQ-011 test", but the traced test (`test_case_insensitive`) follows the spec scenarios, which cover only `bm tag` and `bm list --tag`; the `bm untag` path is unguarded. → Add `test_untag_ignores_case` to the Test Strategy and traceability. [ASK]
  - Lens: engineering
  - Evidence: "| A Store method forgets `normalize_tag` | Case mismatch between commands (REQ-011) | Single helper; every tag-taking method calls it; REQ-011 test |"
- **R1-F3** [MINOR] (confidence: 7/10) `plan.md#Interfaces & Contracts` — Help text for `tag`, `untag`, and `list --tag` is not defined. → Add one-line help strings: "attach tags to a bookmark", "remove tags from a bookmark", "show only bookmarks with this tag". [ASK]
  - Lens: ux
  - Evidence: "| `bm tag <id> <tag>...` | no output, exit 0 |"
- **R1-F4** [MINOR] (confidence: 6/10) `plan.md#Requirements Traceability` — The SC-01 manual check says "seed 10,000 bookmarks and 1,000 tags" without saying how, so another person cannot repeat it. → Give the seeding command (a short `python3 -c` using `bm.store.Store`). [ASK]
  - Lens: qa
  - Evidence: "seed 10,000 bookmarks and 1,000 tags in a temp database"

### Dropped

| Lens | Finding | Reason |
|---|---|---|
| engineering | Premise 3 (index is fast enough) has no measurement | duplicate — SC-01 manual check measures exactly this before release |
| qa | `ß`/`ss` folding not tested | out of scope — accepted in Risks & Trade-offs and spec Assumptions |

### Not Judged

- Exact wording of README additions — left to implementation.

### Applied Changes

| Finding | Change made | Approval |
|---|---|---|
| R1-F1 | Decisions gains "writes run inside `with self.conn:`"; Error Handling row updated | D-01 |
| R1-F3 | Interfaces & Contracts gains a Help column | D-03 |
| R1-F4 | SC-01 check location gives the seeding command | D-04 |

## Decision Ledger

| ID | Findings | Decision | Proposed by | Status | Answer | Applied in |
|---|---|---|---|---|---|---|
| D-01 | R1-F1 | Bound writes with `with self.conn:` | engineering | approved | "1 — yes." | 1 |
| D-02 | R1-F2 | Add `test_untag_ignores_case` | engineering | rejected | "2 — no; we deferred extra REQ-011 scenarios in the spec review (D-05 there). The helper is enough." | – |
| D-03 | R1-F3 | Define help strings | ux | approved | "1 — ok." | 1 |
| D-04 | R1-F4 | Write down the seeding command for SC-01 | qa | approved | "1 — ok." | 1 |

## Summary

- Rounds run: 1 / 3 (stop reason: converged)
- Open findings: BLOCKER 0 · MAJOR 0 · MINOR 0
- Deferred decisions: None

Gate: PASS
