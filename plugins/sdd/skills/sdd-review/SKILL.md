---
name: sdd-review
description: Review an SDD spec.md, plan.md, or change.md from several angles (product, engineering, qa, security, ux lenses) and record findings, decisions, and a pass/blocked gate in spec-review.md, plan-review.md, or change-review.md. Reviewing is read-only; approved fixes are applied afterwards with the user's consent. Use for tier M and L features before planning and before task breakdown, or whenever the user asks to review a spec, plan, or change.
license: MIT
metadata:
  version: 0.1.0
  part-of: sdd-skills
---

# sdd-review

Multi-lens review of one SDD document, in at most 3 rounds.

Paths below that start with `assets/`, `references/`, or `scripts/` are inside this skill's folder (the folder that contains this SKILL.md). Read `references/conventions.md` before starting; it overrides anything here that seems to conflict.

This skill does one step of the workflow. When it is done, report and name the next step, then stop: do not start another sdd-* skill unless the user asks for it in a new request.

## Work in the feature worktree

Run `sh scripts/worktree.sh check <NNNN-summary>` for the target folder (conventions §1). If it does not print `OK`, tell the user the worktree path it prints (or that the worktree is missing) and stop; never do this step on the base branch.

## Setup

1. **Target.** The user names `spec`, `plan`, or `change` and a folder; otherwise choose the document that the folder's status points to (`draft`/`clarified` → spec or change, `planned` → plan) and confirm. The review file is `spec-review.md`, `plan-review.md`, or `change-review.md` in the same folder.
2. **Lenses.** Use the lens list the user gives. Otherwise use the tier's set from conventions §6, adding `ux` or `security` when their conditions apply. Each lens is described in `references/lenses/<lens>.md`.
3. **Scope mode** for the product lens: `hold` unless the user asks for `expand` or `reduce`.
4. **Existing review file.** If it exists and its last line is `Gate: BLOCKED`, continue with the next round (at most 3 in total). If it ends with `Gate: PASS` and the target's body hash differs from the Summary's final hash, start a new round; otherwise tell the user the review already passed.
5. **Create the file** from `assets/review-template.md` when it does not exist. Fill the frontmatter.

## One round

### A. Structural pre-check (deterministic, always first)

Run `sh scripts/validate.sh docs/sdd/NNNN-<summary>` and summarize the results for the target document in the Structural Pre-check table (one row per check name reported). Record the target body hash before this round from `sh scripts/hash.sh <target>`. A FAIL here becomes a finding (BLOCKER if it breaks a later step, otherwise MAJOR) with the script output as evidence.

### B. Lens reviews (read-only)

Give each lens only: the target path, `docs/sdd/constitution.md`, the lens file, the related documents named in the lens file, the Decision Ledger so far (decided items are not reopened), and — for a plan review — the Decision Ledger of `spec-review.md`, so deferred spec decisions are seen. Do not pass your conversation history.

- **If you can start subagents** (for example a Task or Agent tool), run one subagent per lens in parallel and set `execution: parallel`.
- **Otherwise** run the lenses one after another in a fixed order — spec/change: `product`, `ux`, `security`, `qa`; plan: `engineering`, `security`, `ux`, `qa` (skip lenses not selected). Before each lens, re-read the target and the lens file, and judge only by that lens's checklist, not by earlier lenses' findings. Set `execution: sequential`.

Each lens goes through its checklist and returns:
- findings in the exact format of the template's Findings entry, with Evidence quoting the document (no quote → confidence at most 5);
- a Lens Checklist row (passed items, items with findings, items not applicable);
- items it saw but leaves to another lens (Not Judged).

In round 1 also list 3 to 5 premises the document takes for granted (Premises table).

### C. Merge

Merge all lens results once: remove duplicates, drop taste-only or out-of-scope findings and findings that contradict the constitution, and record every dropped one with its reason under Dropped. Number the remaining findings `R<round>-F1`, `R<round>-F2`, ... Write the round into the review file (before the Decision Ledger). Until now nothing but the review file has changed.

### D. Decide and apply (with the user)

1. Show the user a short summary: counts per severity and the BLOCKER and MAJOR findings.
2. **AUTO-FIX** findings (mechanical only: typos, broken links, ID format, missing `None`): list them all and ask once for approval to apply them together.
3. **ASK** findings: add a Decision Ledger row (`open`), then ask one question at a time, recommended option first. Record the user's actual answer and set the status (`approved`, `rejected`, or `deferred`; a BLOCKER cannot be deferred). Copy every deferred decision into the target's Open Questions (spec or change) or Risks & Trade-offs (plan) as `deferred in <review file> D-NN: <what>`, so later steps see it.
4. Apply approved changes to the target document, record them under Applied Changes, update the target's `updated`.
5. Run `sh scripts/validate.sh` again.

### E. Stop or continue

Count open findings as defined in the template Summary guide. Stop when nothing BLOCKER/MAJOR is open (converged), when that count did not go down from the previous round (stalled), or after round 3 (max-rounds). Otherwise start the next round from A.

## Finish

1. Fill Summary, including the final target body hash (`sh scripts/hash.sh <target>`, after all approved changes), and write the last line: `Gate: PASS` or `Gate: BLOCKED (<n> open)`.
2. If the gate passed, set the status in `spec.md` (or `change.md`; plan.md has no status): `spec-reviewed` after a spec or change review, `plan-reviewed` after a plan review. Run `sh scripts/index.sh docs/sdd`.
3. Report: rounds run, stop reason, decisions taken, anything deferred or still open, and the next step (`sdd-plan` after a spec review, `sdd-tasks` after a plan or change review). If blocked, say exactly what the user must decide.

## Rules

- Reviewers never edit the target document; only step D does, and only for approved items.
- A recommendation is not approval. If no one can answer (unattended run), leave ASK items `open` and end with `Gate: BLOCKED`.
- Choosing a status, reason, or scope for the user is always ASK, never AUTO-FIX.
- Do not score documents with numbers; the gate is based on open findings.
