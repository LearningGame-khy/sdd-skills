---
name: sdd-change
description: Change an existing SDD feature — bug fix, behavior change, removal, or refactor — by writing change.md in a new docs/sdd/NNNN-summary/ folder with only the added, modified, and removed requirements and the behavior to protect, then, after verification passes, merge the change back into the original spec so specs stay current. Use when the user wants to fix or change something that an existing spec.md already describes, or asks to merge a verified change.
license: MIT
metadata:
  version: 0.1.0
  part-of: sdd-skills
---

# sdd-change

Two modes: **write** a change (default) and **merge** a verified change.

Paths below that start with `assets/`, `references/`, or `scripts/` are inside this skill's folder (the folder that contains this SKILL.md). Read `references/conventions.md` before starting; it overrides anything here that seems to conflict.

This skill does one step of the workflow. When it is done, report and name the next step, then stop: do not start another sdd-* skill unless the user asks for it in a new request.

## Write a change

1. **Find the target feature.** Search `docs/sdd/*/spec.md` on the base branch for the feature the request changes and confirm it with the user. The target must already be merged into the base branch; a feature still on its own branch cannot be changed yet. If no spec covers it, suggest `sdd-specify` instead. If the request touches several features, write one change per target.
2. **Size tier** (conventions §6) with `size_reason`; ask when unclear. Only a change that breaks existing use of an interface or migrates stored data is at least M; new options and changed messages are not.
3. **Create the worktree and the folder** (conventions §1): in the main checkout, `sh scripts/next-number.sh docs/sdd` and a kebab-case summary; then `sh scripts/worktree.sh create NNNN-<summary>` (if it prints `RUN ...`, ask the user to run that command and stop until they have). Work only inside that worktree from here on: create the folder and copy `assets/change-template.md` to `change.md`. For sizes `XS` and `S`, delete the sections marked `<!-- tiers: M, L -->` and keep only the Added, Modified, or Removed Requirements sections this change actually uses.
4. **Baseline.** Record the target spec's body hash (`sh scripts/hash.sh <target>/spec.md`), its highest REQ, MN, and EC IDs, and the IDs this change involves.
5. **Fill the change:**
   - Intent in one sentence (split the change if one sentence is not enough).
   - Bugfix: reproduction steps and the observed result, the expected requirement, and whether the spec or the code is at fault. Other types: `N/A — <type>`.
   - Added requirements take IDs after the target's highest; modified requirements repeat the full block with Previous and Reason; removed ones need Reason and Migration. Use `None` for empty sections.
   - Other Spec Changes: every Must Not, edge case, key entity, scope item, or clarification the change adds, alters, removes, or makes obsolete.
   - Protected Behavior: existing behavior that must keep working (`The <system> shall continue to ...`) with the regression check; Task stays `TBD` for `sdd-tasks`.
   - Impact: design notes (a change has no plan.md), interfaces and stored data, target plan rows affected, and the Files table that bounds the work.
6. **Validate** (`sh scripts/validate.sh docs/sdd/NNNN-<summary>`), run `sh scripts/index.sh docs/sdd`, and report the worktree path and branch. Next: `sdd-review` of the change for tiers M and L, otherwise `sdd-tasks`.

## Merge a verified change

Run this in the change's worktree (`sh scripts/worktree.sh check <NNNN-summary>` must print `OK`); the merge edits the target spec on this branch. Afterwards, tell the user to open a pull request (or merge) from `sdd/<NNNN-summary>` into the base branch and to remove the worktree; do not merge into the base branch yourself.


1. **Preconditions** (fill the Merge Plan checklist for sizes `M` and `L`; for `XS` and `S`, check the same items and state the result in your report): `verify-report.md` verdict is `passed`; the target spec's body hash still equals the Baseline (if not, another change was merged first: show the user what differs and re-check the change before continuing); no ID appears in two operations; every modified or removed ID exists in the target.
2. **Prepare the edit** of the target `spec.md`, in this order for every ID type: removed, then modified, then added.
   - Removed requirements: delete the block, but keep the ID out of reuse (it remains in Change History).
   - Modified: replace the whole block with the new one (without Previous and Reason). A scenario-only change keeps the statement and adds or replaces the scenarios.
   - Added: append the blocks after the last requirement.
   - Apply Other Spec Changes rows; obsolete clarifications and edge cases keep their text with `(superseded by NNNN)`.
   - Append a Change History row (this folder, today, change type, IDs affected).
   - In the target `plan.md`, mark each row listed under Impact → "Target plan.md rows affected" with `(superseded by NNNN)` or update it, and add the new IDs to Requirements Traceability.
3. **Show the diff** to the user and ask for approval. You may prepare the edit in the working tree and show `git diff`; if the user declines, restore the target files exactly (for example `git checkout -- <files>`).
4. **Write** the target files, set the target's `updated` (status unchanged), refresh the target `plan.md` `spec_body_sha256` and the target `tasks.json` `source.bodySha256` with `sh scripts/hash.sh <target>/spec.md`, fill this change's Merge Record with the user's answer, set this change's `status: merged`, and run `sh scripts/index.sh docs/sdd`.
5. **Validate** the target folder and this folder. Report what was merged. Do not re-run `sdd-verify` on the target: this change's own `verify-report.md` is the evidence for the added, modified, and protected requirements, and the target's report stays as the record of its original verification. If the merged requirements changed text that the target's `plan.md` design sections quote (a message, an option), update that text in the target plan as part of the merge and say so.

## Rules

- Never edit the target spec before the merge step, even for small fixes.
- Never renumber IDs in the target; removed IDs are never reused.
- One change targets one feature.
