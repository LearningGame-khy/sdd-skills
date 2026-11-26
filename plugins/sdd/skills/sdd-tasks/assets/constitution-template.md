---
template: constitution@1.0.0
version: 1.0.0
ratified: {{YYYY-MM-DD}}
updated: {{YYYY-MM-DD}}
---

# Project Constitution

## Purpose

<!-- guide: One short paragraph. State that these principles apply to every feature under docs/sdd/ and take priority over any single spec or plan. -->
{{PURPOSE}}

## Project Context

<!-- guide: Facts an agent needs before writing any spec or plan. Keep each line short. Tag facts about the codebase with [VERIFIED: path] or [ASSUMED]. -->

| Item | Value |
|---|---|
| Product purpose | {{PRODUCT_PURPOSE}} |
| Primary users | {{PRIMARY_USERS}} |
| Languages and frameworks | {{STACK}} |
| Repository layout | {{LAYOUT}} |
| Build, test, lint commands | {{COMMANDS}} |
| Shared vocabulary | {{VOCABULARY_OR_LINK}} |

## Principles

<!-- guide: Keep this list short (about 5 to 9 rows). Level is MUST (a violation blocks) or SHOULD (a violation needs a recorded reason). Enforcement is the one main mechanism: lint, typecheck, test, CI, review, or prose-only; name any secondary mechanism in Check. Prefer a deterministic check over prose. Check is the command, rule name, or file that enforces it. -->

| ID | Principle | Level | Rationale | Enforcement | Check |
|---|---|---|---|---|---|
| P-01 | {{RULE}} | {{MUST|SHOULD}} | {{WHY}} | {{lint|typecheck|test|CI|review|prose-only}} | {{COMMAND_OR_PATH}} |

## Non-Automated Principles

<!-- guide: List every principle above whose Enforcement is review or prose-only. For each, say how it could become a deterministic check later. Write None if every principle is enforced by a tool. -->

| ID | Why it is not automated yet | Plan to automate |
|---|---|---|
| {{P-ID}} | {{REASON}} | {{PLAN}} |

## Quality Gates

<!-- guide: The conditions each step must meet before the next step starts. Adjust to the project, but keep the rows. -->

| Gate | Condition |
|---|---|
| Spec ready | No open `[NEEDS CLARIFICATION]` markers; every REQ has a scenario and a verification method |
| Review passed | `spec-review.md`, `plan-review.md`, or `change-review.md` ends with `Gate: PASS` (tiers M and L) |
| Plan ready | Constitution Check has no unexplained FAIL; every REQ appears in Requirements Traceability |
| Done | `verify-report.md` verdict is `passed` (after any Human Verification Results are recorded) |

## Exceptions Policy

<!-- guide: How a plan may break a principle. Default: record the violation, the reason, and the simpler alternative that was rejected in plan.md "Complexity Justification", and get user approval. -->
{{EXCEPTIONS_POLICY}}

## Amendment Log

<!-- guide: Append one row per change to this file. MAJOR = principle removed or redefined, MINOR = principle added, PATCH = wording. -->

| Version | Date | Type | Change | Affected features |
|---|---|---|---|---|
| 1.0.0 | {{YYYY-MM-DD}} | MAJOR | Initial version | – |
