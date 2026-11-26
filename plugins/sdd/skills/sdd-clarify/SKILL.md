---
name: sdd-clarify
description: Resolve open questions in an SDD spec by asking the user targeted questions one at a time and writing the answers back into spec.md (Clarifications section and the affected requirements). Use after sdd-specify when the spec has [NEEDS CLARIFICATION] markers, unresolved edge cases, Readiness gaps, or [ASSUMED] items the user should confirm, or when the user asks to clarify a spec.
license: MIT
metadata:
  version: 0.1.0
  part-of: sdd-skills
---

# sdd-clarify

Reduce ambiguity in `docs/sdd/NNNN-<summary>/spec.md` (or `change.md`) before planning.

Paths below that start with `assets/`, `references/`, or `scripts/` are inside this skill's folder (the folder that contains this SKILL.md). Read `references/conventions.md` before starting; it overrides anything here that seems to conflict.

This skill does one step of the workflow. When it is done, report and name the next step, then stop: do not start another sdd-* skill unless the user asks for it in a new request.

## Choose the target

Use the folder the user names. Otherwise pick the most recent folder whose spec or change has status `draft`; confirm it with the user only when more than one folder qualifies.

## Work in the feature worktree

Run `sh scripts/worktree.sh check <NNNN-summary>` for the target folder (conventions §1). If it does not print `OK`, tell the user the worktree path it prints (or that the worktree is missing) and stop; never do this step on the base branch.

## Steps

1. **Collect candidates.** From the target document, list:
   - every `[NEEDS CLARIFICATION: ...]` marker,
   - every edge case with status `unresolved`,
   - every Readiness row that is not `Clear`,
   - `[ASSUMED]` items whose answer would change a requirement.
2. **Rank them** by impact: questions that change scope or a P1 requirement first, then security or data questions, then the rest. Keep at most 5 questions for this session. If nothing is left, tell the user the spec is ready and stop.
3. **Ask one question at a time.** For each:
   - Give a numbered list of 2 to 4 concrete answers, the recommended one first with `(recommended)` and a one-line reason, plus "other".
   - Wait for the answer. Never answer on the user's behalf.
4. **Record each answer before asking the next question** (the spec text may be updated in one pass at the end of the session):
   - Append `- Q: ... → A: ... (updated: <section or ID>)` under a `### Session YYYY-MM-DD` block in Clarifications (one block per session; replace `None` if this is the first).
   - Change the affected text: rewrite the requirement or edge case, remove the marker, delete a confirmed item from Assumptions, update Open Questions and Readiness.
   - New requirements or edge cases take new IDs (highest + 1). Never renumber.
5. **Validate.** Run `sh scripts/validate.sh <folder>`. Fix every FAIL.
6. **Update status.** If no markers and no unresolved edge cases remain (and, for tiers M and L, every Readiness row is Clear), set `status: clarified` and update `updated` in frontmatter, then run `sh scripts/index.sh docs/sdd`.
7. **Report.** List what changed and what remains open. Next step: `sdd-review` (tiers M and L) or `sdd-plan`.

## Rules

- Questions are about WHAT and WHY. Questions about technology belong to `sdd-plan`.
- Do not copy review decisions here; review decisions stay in the review file (conventions §11).
- If the user's answer contradicts the constitution, say so and ask whether to amend the constitution or change the answer.
