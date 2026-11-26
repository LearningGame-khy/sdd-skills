# Change an existing feature

Use `sdd-change` when the behavior you want to fix or change is already described by a spec in `docs/sdd/`. The change is written as a delta in its own folder and merged back into the original spec after it passes verification, so the original spec keeps describing what the code does.

The example [0002-untag-ignore-case](../examples/bm/docs/sdd/0002-untag-ignore-case/) fixes a bug found while verifying feature `0001`.

## 1. Write the change

```
/sdd-change bm untag should ignore case, like bm tag does.
```

The agent finds the target spec (`0001-tag-bookmarks`, which must already be merged into `main`), picks a size tier, creates the worktree `.worktrees/0002-untag-ignore-case/` on the branch `sdd/0002-untag-ignore-case`, and writes `change.md` there:

- **Baseline** — the target spec's hash and highest IDs when the change was written.
- **Behavior Analysis** (bug fixes) — how to reproduce, what happens today, which requirement should hold, and whether the spec or the code is wrong.
- **Added / Modified / Removed Requirements** — only the requirements that change. New IDs continue after the target's highest ID.
- **Protected Behavior** — existing behavior that must keep working, with the test that guards it.
- **Impact** — design notes and the files the change may touch (a change has no `plan.md`).

For sizes `M` and `L`, review it with `/sdd-review change`.

## 2. Build and verify it

```
/sdd-tasks
/sdd-implement
/sdd-verify
```

The same skills as for a new feature. Protected Behavior rows get regression checks.

## 3. Merge it into the original spec

```
/sdd-change merge 0002
```

Merging requires a `passed` verification and a target spec that has not changed since the Baseline. The agent prepares the edit of the target spec (removed, then modified, then added requirements), marks obsolete clarifications, edge cases, and plan rows `(superseded by 0002)`, and adds a Change History row. It shows you the diff and writes only after you approve.

After merging, the change's status is `merged`, and the feature index shows `changed by 0002` on the target. The edits to the target spec live on the change's branch: merge that branch into `main` (pull request) and remove the worktree. The change's own verify report is the evidence for the changed requirements; the target's report is not re-run.

## Tips

- One change targets one feature. Split a request that touches several features.
- A change that breaks existing use of an interface or migrates stored data is at least size `M`. Adding an option or changing a message is not.
- If verification of the change finds that another change was merged first (Baseline mismatch), re-check the change against the current spec before merging.
