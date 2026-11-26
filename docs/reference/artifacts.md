# Artifacts

Everything the skills write lives under `docs/sdd/` in your project.

```
docs/sdd/
├── README.md              feature index (one row per folder, kept current by the skills)
├── constitution.md        project principles
└── NNNN-<summary>/        one folder per feature or change
    ├── spec.md            new feature: what and why
    ├── change.md          change to an existing feature: the delta
    ├── spec-review.md     review of spec.md
    ├── plan-review.md     review of plan.md
    ├── change-review.md   review of change.md
    ├── plan.md            new feature: how
    ├── data-model.md      optional, split from plan.md
    ├── contracts/         optional, split from plan.md
    ├── tasks.json         tasks (JSON Schema: tasks.schema.json)
    └── verify-report.md   evidence and verdict
```

- `NNNN` is a four-digit number from `0001`, never reused. `<summary>` is 2 to 5 lowercase English words in kebab-case.
- File names are the document type only, never prefixed with the number.
- A folder holds a feature (`spec.md` + `plan.md`) or a change (`change.md`), never both.

## Templates

Every document starts as a copy of a template from the skill's `assets/` folder and keeps its `##` headings in order. Sections marked `<!-- tiers: M, L -->` in a template are left out for smaller sizes, so `XS` and `S` work gets shorter documents; they can be added back with the same heading when needed. Empty sections say `None` (applies, nothing to list) or `N/A — <reason>` (does not apply). Each document records its template version in frontmatter, for example `template: spec@1.1.0`.

### Sections left out for smaller sizes

| Template | Left out |
|---|---|
| `spec` (S) | Key Entities, Success Metrics, Readiness, Clarifications |
| `plan` (S) | Boundaries, Decisions, Data Model, Interfaces & Contracts, Error Handling, Rollout & Migration, Risks & Trade-offs, Complexity Justification |
| `change` (XS, S) | Merge Plan, Other Spec Changes, and whichever of Added / Modified / Removed Requirements the change does not use |
| `verify-report` (XS) | Must Not, Edge Case, Success Metrics, Constitution, Traceability, Human Verification, Accepted Deviations (S keeps all but Success Metrics, Human Verification, Accepted Deviations) |

### Sections per template

| Template | Key sections |
|---|---|
| `constitution` | Project Context, Principles (each with enforcement and check), Non-Automated Principles, Quality Gates |
| `spec` | Summary, Problem & Goals, Users & Scenarios, Requirements, Must Not, Edge Cases, Success Metrics, Scope, Readiness, Clarifications, Open Questions, Change History |
| `change` | Intent, Baseline, Behavior Analysis, Added / Modified / Removed Requirements, Other Spec Changes, Protected Behavior, Impact, Merge Plan, Merge Record |
| `plan` | Technical Context, Spec Gaps, Constitution Check, Reuse / Existing Code, Architecture, Boundaries, Decisions, File Plan, Requirements Traceability, Test Strategy, Complexity Justification |
| `review` | per round: Structural Pre-check, Premises, Lens Checklist, Findings, Dropped, Applied Changes; Decision Ledger; final `Gate:` line |
| `tasks.json` | tasks with phase, kind, requirements, files, verification, status, and (when needed) dependencies |
| `verify-report` | Verdict, Deterministic Checks, Requirement / Must Not / Edge Case coverage, Traceability, Scope Drift, Human Verification, Gaps |

## IDs

| Prefix | Meaning | Prefix | Meaning |
|---|---|---|---|
| `US-1` | user scenario | `P-01` | constitution principle |
| `REQ-001` | requirement | `T001` | task |
| `MN-01` | must-not | `R1-F1` | review finding (round 1) |
| `EC-01` | edge case | `D-01` | review decision |
| `SC-01` | success metric | `G-01` | verification gap |

IDs are permanent: never renumbered or reused. A change numbers new IDs after the target spec's highest.

## Status values

`draft` → `clarified` → `spec-reviewed` → `planned` → `plan-reviewed` → `tasked` → `implementing` → `needs-human` → `verified` → `merged` (changes only). Steps a size skips are not visited.

## Evidence tags

Claims about the codebase or outside systems carry `[VERIFIED: path:line]`, `[VERIFIED: URL]`, `[VERIFIED: command: ...]`, or `[ASSUMED]`.

## Content hashes

Dependent documents record the SHA-256 of their source's body (frontmatter excluded), so the validator can tell when a spec changed after its plan or tasks were written.
