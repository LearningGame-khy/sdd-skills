---
name: sdd-tasks
description: Break an SDD plan.md (or a change.md) into an ordered, dependency-aware task list in tasks.json, where every task names the requirements it serves, the files it touches, and how its completion is verified. Use after sdd-plan (or after sdd-change for changes), or when the user asks for tasks or an implementation checklist.
license: MIT
metadata:
  version: 0.1.0
  part-of: sdd-skills
---

# sdd-tasks

Produce `docs/sdd/NNNN-<summary>/tasks.json`, valid against `assets/tasks.schema.json`.

Paths below that start with `assets/`, `references/`, or `scripts/` are inside this skill's folder (the folder that contains this SKILL.md). Read `references/conventions.md` before starting; it overrides anything here that seems to conflict.

This skill does one step of the workflow. When it is done, report and name the next step, then stop: do not start another sdd-* skill unless the user asks for it in a new request.

## Check readiness

- **Feature folder:** `plan.md` must exist. For tiers M and L, `plan-review.md` should end with `Gate: PASS`; if not, tell the user and continue only if they choose to.
- **Change folder:** `change.md` must exist, with its Impact table filled. For tiers M and L, `change-review.md` should end with `Gate: PASS`.
- If `tasks.json` already exists, this is an update: keep every existing task and ID, append new tasks, and never renumber.

## Work in the feature worktree

Run `sh scripts/worktree.sh check <NNNN-summary>` for the target folder (conventions §1). If it does not print `OK`, tell the user the worktree path it prints (or that the worktree is missing) and stop; never do this step on the base branch.

## Steps

1. **Read** the source (`spec.md` + `plan.md`, or `change.md` + the target spec) and `docs/sdd/constitution.md`.
2. **Copy** `assets/tasks-template.json` to `tasks.json`. Set `source.document` (`spec.md` or `change.md`); the hash is recorded in step 4.
3. **Write tasks** in this order of phases: `setup` → `foundation` (work every requirement needs) → `core` (requirement work) → `integration` → `polish`.
   - One task = one coherent, reviewable step that ends in an observable state; prefer tasks a reviewer could check in a few minutes. Size `XS` work usually needs one to three tasks (for example: regression test, fix, docs).
   - `requirements`: the REQ/MN/EC/SC IDs the task serves (IDs only). Required for `core` and `integration`. Every REQ in the source must be served by at least one task. For a change, cover every added and modified REQ, and add regression work for the Protected Behavior rows: one task may cover several rows, and a row already guarded by an existing test only needs that test as the task's `verification.ref`. Fill each row's Task column in `change.md`. Set `"origin": "change"` on tasks in a change folder.
   - `files`: paths from the plan's File Plan (or the change's Impact table) only. `boundary`: the component name from the same table.
   - `kind: test` tasks come before or with the code they test when the project practices test-first; make the code task depend on the test task.
   - `verification`: method, the test file or command, and `doneWhen` — what is observably true when the task is finished, and that the method can actually confirm. A code task checked only by `typecheck` cannot claim behavior; pair it with a test task.
   - Deferred review decisions in the source's Open Questions (or the plan's Risks) either get a task or stay listed; mention them in the report.
   - Requirements verified by `manual check` get a `kind: checkpoint` task with `verification.method: manual`; it is completed by `sdd-verify` when the human result is recorded.
   - `dependsOn`: only real prerequisites; omit the field when there are none. Omit `parallel`: `validate.sh` computes the waves and prints them on its `PASS waves` line (shown without `--quiet`); report that line.
   - `optional: true` only for supporting work that can be deferred without failing verification. Omit fields that keep their defaults (`optional`, `origin`, `note`) unless needed, and write short arrays on one line (`"files": ["src/a.py"]`).
4. **Hash and validate.** Now that the source is final for this step, set `source.bodySha256` from `sh scripts/hash.sh <source>`. Run `sh scripts/validate.sh docs/sdd/NNNN-<summary>`. Fix every FAIL (schema, unknown IDs, uncovered requirements, cycles) and any `parallel` WARN (only possible if you wrote `parallel`).
5. **Status.** Set the spec or change `status: tasked`, then run `sh scripts/index.sh docs/sdd`.
6. **Report.** Number of tasks per phase, the waves that can run in parallel, checkpoints that need a human, and the next step: `sdd-implement`.

## Rules

- Never renumber or reuse task IDs. Removed work stays in the list with `status: skipped` and a `note`.
- Do not add work that no requirement or plan item asks for. If something is missing from the plan, stop and propose a plan update instead.
