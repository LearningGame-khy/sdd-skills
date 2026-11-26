---
name: sdd-specify
description: Write the specification (spec.md) for a new feature under docs/sdd/NNNN-summary/ — what and why, EARS requirements with scenarios, must-not rules, edge cases, success metrics, and scope. Use when the user describes a new feature to build with Spec Driven Development, or asks to write or start a spec. For changes to a feature that already has a spec, use sdd-change instead.
license: MIT
metadata:
  version: 0.1.0
  part-of: sdd-skills
---

# sdd-specify

Turn a feature request into `docs/sdd/NNNN-<summary>/spec.md`.

Paths below that start with `assets/`, `references/`, or `scripts/` are inside this skill's folder (the folder that contains this SKILL.md). Read `references/conventions.md` before starting; it overrides anything here that seems to conflict.

This skill does one step of the workflow. When it is done, report and name the next step, then stop: do not start another sdd-* skill unless the user asks for it in a new request.

## Before you start

- If `docs/sdd/constitution.md` is missing on the base branch, tell the user and suggest running `sdd-init` (and merging it) first. Continue only if they want to.
- If the request changes behavior that an existing spec already describes, stop and suggest `sdd-change`. Search `docs/sdd/*/spec.md` titles and summaries to decide.

## Steps

1. **Understand the request.** Read the user's description, `docs/sdd/constitution.md` (Project Context), and any related existing specs. Do not design the implementation; the spec is WHAT and WHY only (conventions §5).
2. **Pick the size tier** (conventions §6). If it is unclear, ask the user with the options and your recommendation. Record `size` and `size_reason`.
3. **Create the worktree and the folder** (conventions §1).
   - In the main checkout on the base branch, get the number: `sh scripts/next-number.sh docs/sdd`.
   - Choose a 2-to-5-word kebab-case summary and run `sh scripts/worktree.sh create NNNN-<summary>`. If it prints `RUN ...` (git could not write), show that command to the user, ask them to run it, and stop until they have. If it notes that `.worktrees/` is not ignored, ask the user before adding it to `.gitignore`.
   - From here on, work only inside the worktree it printed. Create `docs/sdd/NNNN-<summary>/` there.
   - Copy `assets/spec-template.md` to `spec.md` in that folder. For size `S`, delete the sections marked `<!-- tiers: M, L -->` (conventions §2).
4. **Fill the spec,** section by section, following each guide comment, then delete the guide comments.
   - Scenarios first (`US-1`, `US-2`, ...), highest priority first.
   - One `REQ-NNN` block per verifiable behavior. Statement in EARS (conventions §4), `Serves` pointing at scenarios, `Verification` as `automated test`, `manual check`, or `metric after release`, and at least one Given/When/Then scenario.
   - Errors and failures use the Unwanted behavior pattern (`If ..., then ...`).
   - Must Not rows are things the feature must never do, each checkable.
   - Go through every edge-case category. Real cases get an EC row (covered or unresolved); the rest go on the Dismissed categories line with reasons.
   - Where you would have to guess, write `[NEEDS CLARIFICATION: question]` (at most 3; unresolved edge cases are counted separately) and list it under Open Questions. An edge case whose answer depends on an open question is `unresolved`, not dismissed. Reasonable defaults go under Assumptions with `[ASSUMED]`.
   - Fill Readiness honestly.
5. **Validate.** Run `sh scripts/validate.sh docs/sdd/NNNN-<summary>`. Fix every FAIL. Review each WARN: fix it, or tell the user why it is acceptable (for example, a technology word that names a user-facing concept).
6. **Update the index.** Run `sh scripts/index.sh docs/sdd` in the worktree.
7. **Report.** Give the worktree path and branch, the folder path, the number of scenarios, requirements, must-nots, and edge cases, the open questions, and the next steps for this tier, in order:
   1. Open markers, unresolved edge cases, or Readiness not all Clear → `sdd-clarify`.
   2. Then, for tier M or L → `sdd-review` of the spec.
   3. Then → `sdd-plan`.

## Rules

- Never name languages, frameworks, libraries, databases, source paths, or classes in the spec. User-visible commands, labels, messages, and public API shapes are allowed.
- Never renumber IDs. Never skip a template section; use `None` or `N/A — <reason>`.
- Ask at most one question at a time, and only when the answer changes the spec. Prefer recording an assumption over asking about minor details.
