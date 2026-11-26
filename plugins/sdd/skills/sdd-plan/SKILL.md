---
name: sdd-plan
description: Write the technical plan (plan.md) for an SDD feature from its spec.md — architecture, reuse of existing code, boundaries, decisions, data model, interfaces, file plan, and a traceability table that maps every requirement to how it will be verified. Use after the spec is ready (and reviewed for tiers M and L), or when the user asks to plan or design a specified feature.
license: MIT
metadata:
  version: 0.1.0
  part-of: sdd-skills
---

# sdd-plan

Design HOW to build a specified feature, in `docs/sdd/NNNN-<summary>/plan.md`.

Paths below that start with `assets/`, `references/`, or `scripts/` are inside this skill's folder (the folder that contains this SKILL.md). Read `references/conventions.md` before starting; it overrides anything here that seems to conflict.

This skill does one step of the workflow. When it is done, report and name the next step, then stop: do not start another sdd-* skill unless the user asks for it in a new request.

Changes (`change.md` folders) have no plan; their design notes live in `change.md` Impact. Use `sdd-tasks` next for those.

## Check readiness

Pick the folder the user names, or the most recent feature with status `clarified` or `spec-reviewed` (or `draft` for tier S), and confirm. Stop and tell the user if:
- the spec still has `[NEEDS CLARIFICATION]` markers or unresolved edge cases (tiers M and L) → `sdd-clarify`;
- the tier is M or L and `spec-review.md` does not end with `Gate: PASS` → `sdd-review`.
The user may choose to continue anyway; record that choice in the plan's Risks & Trade-offs.

## Work in the feature worktree

Run `sh scripts/worktree.sh check <NNNN-summary>` for the target folder (conventions §1). If it does not print `OK`, tell the user the worktree path it prints (or that the worktree is missing) and stop; never do this step on the base branch.

## Steps

1. **Read** `spec.md`, `docs/sdd/constitution.md`, and the parts of the codebase the feature touches. Search for existing modules, helpers, and patterns that do part of the job. Tag every codebase fact `[VERIFIED: path:line]` only if you read it now; otherwise `[ASSUMED]`.
2. **Copy** `assets/plan-template.md` to `plan.md` (for size `S`, delete the sections marked `<!-- tiers: M, L -->`; add one back only if this feature needs it) and set `spec_body_sha256` from `sh scripts/hash.sh docs/sdd/NNNN-<summary>/spec.md`.
3. **Constitution Check (before designing).** Go through every principle and note which ones constrain this feature.
4. **Reuse first.** Fill Reuse / Existing Code before Architecture. Reusing existing code is the default; not reusing something that fits needs a reason.
5. **Spec gaps.** Whenever the design needs behavior the spec does not define, add a row to Spec Gaps instead of deciding it in the plan. Before finishing, resolve each gap in the spec with the user (sdd-clarify, or an approved spec edit followed by re-hashing), and fill the Resolved column.
6. **Design.** Fill Technical Context, Architecture, Boundaries, Decisions (each with a rejected alternative), Data Model, Interfaces & Contracts, Error Handling & Failure Modes, Test Strategy, Rollout & Migration, Risks & Trade-offs. Prefer the simplest design that satisfies the spec; no abstraction without a second use. If Data Model or Interfaces get long, move them to `data-model.md` or `contracts/` and link them.
7. **File Plan.** List every file to create, modify, or delete, with its component. These component names are canonical.
8. **Requirements Traceability.** Add every REQ, MN, covered EC, and SC from the spec, each with a component, a verification method (`test`, `lint`, `typecheck`, `manual`, `review`, `metric`), and where the check will live. Requirements whose spec Verification is `manual check` use `manual`.
9. **Constitution Check (after designing).** Record PASS, FAIL, or N/A per principle. Every FAIL needs a Complexity Justification row with the user's approval quoted in Approved by.
10. **Unknowns.** Technical questions you cannot answer get `[NEEDS CLARIFICATION: ...]` in Technical Context; ask the user one at a time before finishing.
11. **Validate.** Run `sh scripts/validate.sh docs/sdd/NNNN-<summary>`. Fix every FAIL (traceability gaps included).
12. **Status.** Set the spec's `status: planned` and run `sh scripts/index.sh docs/sdd`.
13. **Report.** Summarize the approach, reused code, new dependencies, constitution exceptions, and the next step: `sdd-review` of the plan (tiers M and L) or `sdd-tasks`.

## Rules

- Do not change requirements in the plan. If the design shows a requirement is wrong, stop and propose the spec change to the user (then update spec.md and re-hash).
- Never mark code `[VERIFIED]` without reading it in this session.
- New third-party packages: confirm they exist and are maintained; otherwise tag `[ASSUMED]` and list them in Risks.
