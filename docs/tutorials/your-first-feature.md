# Your first feature

This walkthrough takes one feature from a request to verified code. It follows the run recorded in [examples/bm](../examples/bm/): adding tags to `bm`, a small Python bookmark manager. Open the files there to see what each step produces.

**Before you start:** [install](../how-to/install.md) the skills and open your agent in the project folder. The project must be a git repository.

**Branches and worktrees.** SDD work never happens on `main`. Each feature or change gets its own worktree at `.worktrees/NNNN-summary/` on a branch `sdd/NNNN-summary`, created by the skill that starts it, so several features can move forward in parallel. You merge each branch into `main` yourself, usually through a pull request.

You can call each skill by name (`/sdd-specify`) or just ask ("write a spec for tagging bookmarks"); the agent picks the skill. Each skill does one step, tells you the next one, and stops. Run every step after `sdd-specify` inside the feature's worktree; a skill started elsewhere tells you where the worktree is.

## 1. Set up the project — `sdd-init`

```
/sdd-init
```

The agent reads your README, build files, CI, and test setup, then proposes 5 to 9 principles. Each principle names the tool that enforces it (a lint rule, the type checker, the test suite, CI) or is marked `review` / `prose-only`. Accept or edit the list.

**Result:** `docs/sdd/constitution.md` and the feature index `docs/sdd/README.md`, on the branch `sdd/constitution` in `.worktrees/constitution/`. See the example [constitution](../examples/bm/docs/sdd/constitution.md).

Commit the branch and merge it into `main` before starting features: every feature branch starts from `main` and needs the constitution there.

## 2. Write the spec — `sdd-specify`

```
/sdd-specify Let users tag bookmarks: bm tag <id> <tag>..., bm untag, and bm list --tag <tag>.
```

The agent picks a size tier (it asks if unsure; this example is `M`), creates the worktree `.worktrees/0001-tag-bookmarks/` on the branch `sdd/0001-tag-bookmarks`, and writes `docs/sdd/0001-tag-bookmarks/spec.md` there: scenarios, requirements, must-nots, edge cases, success metrics, and scope. Each requirement is one EARS sentence with a scenario and a verification method, for example:

> When the user runs `bm list --tag <tag>`, the bm shall print only the bookmarks that carry that tag, in the same order and line format as `bm list`.

The spec says what and why, never how: no frameworks, libraries, or file paths. Where the agent would have to guess, it writes `[NEEDS CLARIFICATION: ...]`.

## 3. Answer open questions — `sdd-clarify`

```
/sdd-clarify
```

The agent asks the open questions one at a time, each with a recommended answer, and writes your answers back into the spec. Skip this step when nothing is open.

## 4. Review the spec — `sdd-review`

```
/sdd-review spec
```

For size `M` the spec is reviewed through the `product` and `qa` lenses (plus `ux` here, because the work changes a CLI). Reviewers only report; you approve or reject each proposed change, and every decision is recorded. The file ends with `Gate: PASS` or `Gate: BLOCKED (n open)`.

**Result:** `spec-review.md`.

## 5. Plan — `sdd-plan`, then review it

```
/sdd-plan
/sdd-review plan
```

The agent searches the codebase first and lists what it will reuse, then designs the change. The Requirements Traceability table maps every requirement, must-not, and edge case to the test or check that will prove it. The plan review uses the `engineering` and `qa` lenses (plus `ux` here, for the CLI).

**Result:** `plan.md`, `plan-review.md`.

## 6. Break it into tasks — `sdd-tasks`

```
/sdd-tasks
```

**Result:** `tasks.json` with dependency-ordered tasks. Each task names the requirements it serves, the files it may touch, and an observable done condition. The validator checks that every requirement has a task and that there are no dependency cycles.

## 7. Implement — `sdd-implement`

```
/sdd-implement
```

For sizes `M` and `L` the agent first summarizes its understanding (goal, requirements, reuse, files, order, what it will not do) and waits for your confirmation. Then it works task by task, staying inside the planned files and updating `tasks.json`. At the end it asks whether to commit.

## 8. Verify — `sdd-verify`

```
/sdd-verify
```

The agent runs the validator, your tests, lint, and type checks, then works backward from each requirement to find evidence for every clause. Passing tests alone are not enough. In the example, all 18 tests passed, but verification found that `bm untag` ignored the case-insensitive rule (gap `G-01`).

**Result:** `verify-report.md` with a verdict:

- `passed` — every requirement has evidence.
- `gaps-found` — each gap becomes a new task (or, as in the example, a separate change).
- `needs-human` — steps for you to check by hand; report the results and the agent records them.

## 9. Merge the branch

When verification passes, the agent tells you how to finish; it does not touch `main` itself:

```bash
git push -u origin sdd/0001-tag-bookmarks     # then open a pull request
git worktree remove .worktrees/0001-tag-bookmarks
git branch -d sdd/0001-tag-bookmarks           # after the merge
```

If two branches picked the same number, decide during review which one to renumber; after merging, `validate.sh` warns about folders that share a number. If `docs/sdd/README.md` conflicts, run `scripts/index.sh docs/sdd` instead of merging it by hand.

## Next

- Fix or change the feature later: [Change an existing feature](../how-to/change-an-existing-feature.md).
- See every file the skills write: [Artifacts](../reference/artifacts.md).
