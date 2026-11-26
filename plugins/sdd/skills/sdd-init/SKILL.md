---
name: sdd-init
description: Set up Spec Driven Development in a project. Creates docs/sdd/ with the project constitution (principles, each tied to how it is enforced) and the feature index. Use when a project starts using SDD, or when the user asks to create or amend the project constitution or SDD principles.
license: MIT
metadata:
  version: 0.1.0
  part-of: sdd-skills
---

# sdd-init

Create or amend `docs/sdd/constitution.md` and the feature index `docs/sdd/README.md` in the current project, on the `sdd/constitution` branch.

Paths below that start with `assets/`, `references/`, or `scripts/` are inside this skill's folder (the folder that contains this SKILL.md). Read `references/conventions.md` before starting; it overrides anything here that seems to conflict.

This skill does one step of the workflow. When it is done, report and name the next step, then stop: do not start another sdd-* skill unless the user asks for it in a new request.

## When to use

- The project has no `docs/sdd/constitution.md` yet.
- The user wants to change project principles (amendment).

## Steps

1. **Check the current state.** If `docs/sdd/constitution.md` exists on the base branch, this is an amendment: go to step 6. Either way, work in a worktree (conventions §1): run `sh scripts/worktree.sh create constitution` from the main checkout (if it prints `RUN ...`, ask the user to run that command and stop until they have), and continue inside the worktree it prints.
2. **Learn the project.** Read the README, build files, CI configuration, lint and test configuration, and the top-level folder layout. Record each fact you use with `[VERIFIED: path:line]`. Anything you could not confirm is `[ASSUMED]`.
3. **Find existing enforcement.** List the checks the project already runs (linters, type checkers, test suites, CI jobs). Principles backed by these checks come first.
4. **Propose principles.** Draft 5 to 9 principles. A mechanism counts as enforcement only if it actually blocks a violation: "every command has a test" is not enforced by a passing test suite (missing tests do not fail), so it is `review` unless a coverage gate exists. For each principle, name exactly one main enforcement mechanism (`lint`, `typecheck`, `test`, `CI`, `review`, or `prose-only`) and the command or rule in Check. Prefer principles that a tool already enforces. Present the list to the user as one question with options: accept, edit, or add/remove items. Do not write the file before the user answers.
5. **Write the files.**
   - Copy `assets/constitution-template.md` to `docs/sdd/constitution.md` and fill it. Every `review` or `prose-only` principle also appears under Non-Automated Principles with a plan to automate it.
   - Run `sh scripts/index.sh docs/sdd` to create or refresh the feature index.
   - Go to step 7.
6. **Amend.** Show the user the principle rows that would change and why. After approval, edit the Principles table, bump `version` (MAJOR: principle removed or redefined; MINOR: principle added; PATCH: wording), set `updated`, and append an Amendment Log row naming the feature folders whose plans now need a re-check (search `docs/sdd/*/plan.md` Constitution Check tables for the changed IDs).
7. **Validate.** Run `sh scripts/validate.sh docs/sdd/constitution.md`. Fix every FAIL. If the script cannot run, check the template rules by hand and say so.
8. **Report.** Tell the user what was created or changed and how many principles are enforced by tools versus by review or prose. Ask them to commit and merge the `sdd/constitution` branch into the base branch (pull request or merge) and remove the worktree, because every feature branch starts from the base branch and needs the constitution there. After that, the next step is `sdd-specify` (new feature) or `sdd-change` (change to an existing feature).

## Rules

- Keep the constitution short. A long constitution is ignored by agents; a principle without enforcement is a wish.
- Never invent commands. A Check value must be a command or file that exists, or the row is marked `[ASSUMED]` and listed under Non-Automated Principles.
- Do not create feature folders here.
