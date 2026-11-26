# Example: bm

A complete run of the skills on `bm`, a small command-line bookmark manager written in Python with only the standard library.

These are the documents the skills wrote. They pass the validator, and the test suite uses them as its reference example.

| Folder | What happened |
|---|---|
| [constitution.md](docs/sdd/constitution.md) | `sdd-init`: project principles, each tied to its enforcement |
| [0001-tag-bookmarks](docs/sdd/0001-tag-bookmarks/) | Size `M` feature — `bm tag`, `bm untag`, `bm list --tag` |
| [0002-untag-ignore-case](docs/sdd/0002-untag-ignore-case/) | Size `XS` change — fixes the gap verification found in 0001, then merged back |

Feature 0001 went through:

- **`sdd-specify`:** 11 requirements, must-nots, and edge cases.
- **`sdd-review`:** spec review with the product, ux, and qa lenses.
- **`sdd-plan`:** the plan, plus its own review.
- **`sdd-tasks`:** 6 tasks. Verification later added a seventh for its gap, then skipped it when the gap became change 0002.
- **`sdd-implement`:** the code, after an understanding check.
- **`sdd-verify`.**

Verification found a real bug that all 18 tests missed: `bm untag` compared tags case-sensitively. The fix went through `sdd-change` as 0002:

1. Write the change, build it, and verify it.
2. Merge it into 0001's spec (see its Change History).
3. Re-verify 0001, which then `passed`.

The `bm` source code itself is not included; the documents reference it as it was during the run.
