---
name: sdd-implement
description: Implement an SDD feature or change by working through its tasks.json in dependency order, keeping task status up to date and staying inside the planned files. For tier M and L work it first summarizes its understanding of the spec and plan and asks the user to confirm. Use after sdd-tasks, or when the user asks to implement, build, or continue an SDD feature.
license: MIT
metadata:
  version: 0.1.0
  part-of: sdd-skills
---

# sdd-implement

Write the code for `docs/sdd/NNNN-<summary>/tasks.json`, task by task.

Paths below that start with `assets/`, `references/`, or `scripts/` are inside this skill's folder (the folder that contains this SKILL.md). Read `references/conventions.md` before starting; it overrides anything here that seems to conflict.

This skill does one step of the workflow. When it is done, report and name the next step, then stop: do not start another sdd-* skill unless the user asks for it in a new request.

## Check readiness

- `tasks.json` exists and passes `sh scripts/validate.sh docs/sdd/NNNN-<summary>` (no FAIL).
- If validate warns that the source document changed after `tasks.json` was written, tell the user and offer `sdd-tasks` to update the list first.

## Work in the feature worktree

Run `sh scripts/worktree.sh check <NNNN-summary>` for the target folder (conventions §1). If it does not print `OK`, tell the user the worktree path it prints (or that the worktree is missing) and stop; never do this step on the base branch.

## Understanding check

Run it when the tier is M or L, or when the latest review file in the folder does not end with `Gate: PASS`. Skip it for XS and S with a passed (or no) review.

1. Write a short summary in this shape:
   - Goal (one line)
   - Will build: the REQ IDs with a few words each
   - Must not: the MN items
   - Reuse: existing code from the plan's Reuse table (or the change's Impact)
   - Will touch: the planned files
   - Order: the task waves
   - Not doing: Out of Scope items
2. Ask: 1. Yes, start implementing (recommended) · 2. Something is wrong · 3. Stop.
3. If something is wrong, find where: a wrong document is fixed first (spec, plan, or change — through the matching skill, with the user), a wrong understanding is fixed by re-reading and summarizing again.
4. Record the result in `tasks.json` as `understandingCheck` (`date`, `result`: `confirmed`, `corrected`, or `stopped`, optional `note`).

## Work loop

Repeat until no `todo` task is left whose dependencies are all `done`:

1. Pick the next task whose `dependsOn` are all `done` (lowest wave first, then lowest ID). Set it to `in_progress` and save `tasks.json`.
2. Re-read the requirements it serves and the related plan sections.
3. Implement it, touching only the files listed for the task. If another file must change, stop and ask the user; if approved, add the file to the plan's File Plan (or the change's Impact table) and to the task.
4. Run the task's verification (`verification.ref`). For `test` tasks written before the code, the expected result is the test failing for the right reason.
5. When `doneWhen` holds, set `status: done`. If blocked, set `status: blocked` with a `note` saying what is needed, and move to another available task.
6. `checkpoint` tasks with method `manual` stay `todo`; `sdd-verify` completes them.

When work starts, update `tasks.json` `updated` and the spec or change `status: implementing`, then run `sh scripts/index.sh docs/sdd`.

## Finish

Run the project's full test, lint, and type-check commands (from the constitution's Project Context). Ask the user whether to commit the work to the feature branch now (recommended: yes); commit only with their consent. Stage only the files the tasks touched and this folder under `docs/sdd/` (never `git add -A`); list any other changed files in the worktree and leave them for the user. Never commit to, or merge into, the base branch. Report the tasks done, blocked, and left, the commands run with results, and the next step: `sdd-verify`.

## Rules

- The documents are the source of truth. If the code cannot meet a requirement as written, stop and raise it; do not silently implement something else.
- Reuse existing code named in the plan; do not create a parallel version of something that exists.
- Do not add features, options, or refactors that no task asks for.
- Do not write explanatory comments that justify working around a rule; fix the cause or raise it.
