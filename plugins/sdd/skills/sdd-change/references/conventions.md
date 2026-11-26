# SDD Conventions

This file is the single source of rules that every `sdd-*` skill follows.
Each skill ships an identical copy. Do not edit the copy inside a skill folder; edit `shared/references/conventions.md` and run `tools/sync-shared.sh`.

## 1. Output location

All artifacts live in the target project under `docs/sdd/`.

```
docs/sdd/
├── README.md              # feature index (maintained by the skills)
├── constitution.md        # project-wide principles (sdd-init)
└── NNNN-<summary>/        # one folder per feature or change
    ├── spec.md            # new feature only
    ├── change.md          # change to an existing feature only
    ├── spec-review.md     # optional, sdd-review of spec.md
    ├── plan-review.md     # optional, sdd-review of plan.md
    ├── change-review.md   # optional, sdd-review of change.md
    ├── plan.md            # new feature only
    ├── data-model.md      # optional, split out of plan.md when large
    ├── contracts/         # optional, split out of plan.md when large
    ├── tasks.json
    └── verify-report.md
```

- `NNNN` is a 4-digit, zero-padded sequence number starting at `0001`. The next number is the highest existing `NNNN-*` folder number plus one. Numbers are never reused, even if a folder is deleted.
- `<summary>` is lowercase English kebab-case, 2 to 5 words, describing the feature or change (for example `user-login`, `login-2fa`).
- File names inside the folder are the document type only. Never prefix them with the number or summary.
- A folder holds either `spec.md` + `plan.md` (new feature) or `change.md` (change to an existing feature), never both. A change has no `plan.md`; its design notes go in `change.md` under Impact.

## 2. Templates

- Every artifact starts as a copy of its template in this skill's `assets/` folder. Never write an artifact from memory.
- **Level-2 headings (`##`) are fixed.** Keep every one, in the template's order, with the same text. Do not add, remove, rename, or reorder them. Extra detail goes inside an existing section.
- **Sections for larger sizes** are marked `<!-- tiers: M, L -->` (or similar) on the line above their heading. Leave such a section out entirely when the document's size is not listed: no heading, no `N/A`. If one becomes relevant later (for example, a manual check in a size `S` feature needs Human Verification sections), add it with the exact template heading, in template order. Unmarked sections are required for every size. Delete the marker lines together with the guide comments.
- **Repeatable blocks** are marked `<!-- repeat: ... -->` in the template. Repeat the block below the marker once per item (requirements, scenarios, clarification sessions, review rounds). When there are no items, delete the example block and write `None` under the `##` heading.
- **Empty sections** use exactly one of two forms, written as the only content under the heading (delete the example table too):
  - `None` — the section applies, but has no items.
  - `N/A — <reason>` — the section does not apply to this work.
- The feature index (`docs/sdd/README.md`) is the exception to the `None` rule: it keeps its table header even before the first row.
- Placeholders look like `{{NAME}}`. Replace every placeholder. A finished artifact contains no `{{`.
- Guidance comments look like `<!-- guide: ... -->`. Delete them once the section is filled. A finished artifact contains no `<!-- guide:`. Repeat markers (`<!-- repeat: ... -->`) may stay.
- Keep the YAML frontmatter keys from the template. Update `updated` (ISO date `YYYY-MM-DD`) on every edit.

## 3. Identifiers

| Prefix | Meaning | Defined in | Format |
|---|---|---|---|
| `US-` | User scenario | spec.md | `US-1` |
| `REQ-` | Requirement | spec.md / change.md | `REQ-001` (3+ digits) |
| `MN-` | Must Not (forbidden behavior) | spec.md / change.md | `MN-01` |
| `EC-` | Edge case | spec.md / change.md | `EC-01` |
| `SC-` | Success metric | spec.md | `SC-01` |
| `P-` | Constitution principle | constitution.md | `P-01` |
| `T` | Task | tasks.json | `T001` |
| `R<n>-F<m>` | Review finding (round n) | *-review.md | `R1-F3` |
| `D-` | Review decision | *-review.md | `D-01` |
| `G-` | Verification gap | verify-report.md | `G-01` |

- IDs are permanent. Never renumber, reorder, or reuse an ID. New items take the highest existing number plus one.
- A change issues every new `REQ-`, `MN-`, and `EC-` ID after the highest ID of that prefix in the target `spec.md`, so IDs stay unique after merging.
- When a reference lists IDs, list IDs only (`REQ-001, REQ-004`), with no extra words, so scripts can parse them.

## 4. Requirements (EARS)

Write every requirement as one EARS sentence. Use the product or component name users know as the system (for example `bm`, `the checkout page`). Drop "the" before a proper name (`When ..., bm shall ...`).

| Pattern | Form |
|---|---|
| Ubiquitous | `The <system> shall <response>.` |
| State-driven | `While <state>, the <system> shall <response>.` |
| Event-driven | `When <trigger>, the <system> shall <response>.` |
| Optional feature | `Where <feature or setting is present>, the <system> shall <response>.` |
| Unwanted behavior | `If <unwanted condition>, then the <system> shall <response>.` |
| Complex | `While <state>, when <trigger>, the <system> shall <response>.` |

- One requirement, one verifiable behavior. If two parts need different checks, split them.
- Errors, failures, and timeouts use the Unwanted behavior pattern.
- Must Not items use `The <system> shall not <behavior>.`
- Behavior that must keep working after a change uses `The <system> shall continue to <behavior>.`
- Replace vague words ("fast", "secure", "user-friendly", "appropriate") with numbers or observable outcomes.
- Every requirement names how it will be verified, in technology-neutral terms: `automated test`, `manual check`, or `metric after release`.

## 5. Spec versus plan

- **The technology test:** if a sentence stays true when the implementation technology changes, it belongs in `spec.md`. Otherwise it belongs in `plan.md`.
- `spec.md` says WHAT and WHY. It names no programming languages, frameworks, libraries, databases, source file paths, or class names.
- Exception: the interface users see is part of WHAT. Command syntax, screen labels, public API shapes, and user-visible messages may appear in `spec.md`.
- **Out of Scope** means "not built this time". **Must Not** means "the built feature must never do this".

## 6. Size tiers

Record the tier and a one-line reason in the `size` and `size_reason` frontmatter keys of `spec.md` or `change.md`. Ask the user when the tier is unclear; when still unsure, pick the larger tier.

| Tier | Typical work | Interfaces and stored data | Flow |
|---|---|---|---|
| `XS` | Bug fix or small tweak to an existing feature in one module | No new commands or options and no data migration; changed messages, output text, or exit codes of a fix are fine | `sdd-change` → `sdd-tasks` → `sdd-implement` → `sdd-verify` |
| `S` | Small new feature, or a contained change | May add commands, options, or fields that keep existing use working (backward compatible); no data migration | Feature: `sdd-specify` → `sdd-plan` → `sdd-tasks` → `sdd-implement` → `sdd-verify`. Change: same as `XS`. |
| `M` | New feature of normal size, or a change that spans several modules | Changes or removes existing interfaces (existing use breaks), or migrates stored data | `S` flow + `sdd-clarify` (when markers remain) + `sdd-review` of each spec/plan/change + understanding check before implementation |
| `L` | Multi-module or multi-week work, or anything affecting security, money, or personal data | Yes | `M` flow with the larger lens sets |

- Smaller sizes also write shorter documents: sections marked for larger sizes are left out (§2).
- Trivial edits (typo, comment, config value with no behavior change) do not need SDD artifacts.
- **Lens sets** for `sdd-review`:

  | Target | `M` | `L` |
  |---|---|---|
  | spec.md / change.md | `product, qa` | `product, qa, ux` |
  | plan.md | `engineering, qa` | `engineering, qa, security` |

  Add `ux` at `M` when the work changes a user interface, CLI, or public API. Add `security` at any tier when the work touches authentication, authorization, money, personal data, or data that crosses a trust boundary (network requests, uploaded files, third-party responses). The user may override with an explicit lens list.
- **Lens execution:** `parallel` means each lens runs in its own fresh-context subagent and the results are merged once. `sequential` means one agent runs the lenses one after another, re-reading the inputs for each lens, judging each lens only by its own checklist (not by earlier lenses' findings), with `qa` last. Sequential runs are more prone to anchoring; record which one was used in the review frontmatter.
- **Understanding check:** `sdd-implement` summarizes its understanding and asks the user to confirm before writing code, for tiers `M` and `L`, and for any tier whose latest review file does not end with `Gate: PASS`. The result is recorded in `tasks.json` under `understandingCheck`.

## 7. Status values

`spec.md` and `change.md` carry `status` in frontmatter. The value names the last step completed:

| Status | Set by | Meaning |
|---|---|---|
| `draft` | sdd-specify / sdd-change | Document written |
| `clarified` | sdd-clarify | Clarification session finished, no open markers |
| `spec-reviewed` | sdd-review | spec or change review ended with `Gate: PASS` |
| `planned` | sdd-plan | plan.md written (features only) |
| `plan-reviewed` | sdd-review | plan review ended with `Gate: PASS` |
| `tasked` | sdd-tasks | tasks.json written |
| `implementing` | sdd-implement | At least one task started; also set when verify finds gaps |
| `needs-human` | sdd-verify | Verdict `needs-human`; waiting for Human Verification Results |
| `verified` | sdd-verify | Verdict `passed` |
| `merged` | sdd-change | Change merged into its target spec (changes only) |

- Steps that the tier skips are simply not visited; each skill checks that its input files exist rather than checking the status order.
- When a change merges into a target spec, the target's status does not change; its Change History gains a row.

## 8. Feature index

`docs/sdd/README.md` lists every feature folder. A skill that creates a folder or changes a status updates the matching row.

- Columns: No., Folder, Type, Size, Status, Updated, Notes.
- Type is `feature` for a spec folder and `change → NNNN` for a change folder (NNNN = target number).
- Updated is the latest `updated` date of any file in the folder.
- Append new rows at the bottom; never reorder or delete rows. When a change merges, also update the target row's Updated and Notes (`changed by NNNN`).

## 9. Evidence and assumptions

- Any claim about the existing codebase, a library, or an external system carries a tag: `[VERIFIED: <path:line>]`, `[VERIFIED: <URL>]`, or `[VERIFIED: command: <command>]` (for command output, directory listings, or the absence of something) when checked in this session; `[ASSUMED]` or `[ASSUMED: <reason>]` when not. Never write `[VERIFIED]` for something not actually checked.
- A verification result counts only with evidence: a command and its outcome, a test name, a file path, or a screenshot path.

## 10. Content hashes

Documents point at the exact version of the document they were built from (plan → spec, tasks → spec or change, review → target, verify → all).

- The hash is the SHA-256 of the file **body only**: the bytes after the closing `---` of the YAML frontmatter. Frontmatter changes (status, updated) therefore do not change the hash.
- Use `scripts/hash.sh <file>` when available. If the hash cannot be computed, write `unknown`.
- Record a hash after the last edit of the source in that step (for example, sdd-tasks fills the change's Protected Behavior Task column first, then records the hash; sdd-review records the final hash after applying approved changes).
- A hash that no longer matches means the source changed after the dependent document was written; the dependent skill reports it and asks whether to update. A merge refreshes the target's plan and tasks hashes, because the merge itself records what changed.

## 11. Decisions and clarifications

- `sdd-clarify` answers go in the spec's Clarifications section, and the spec text is updated.
- `sdd-review` decisions go only in that review file's Decision Ledger; the approved change is applied to the target document. Do not copy them into Clarifications.
- When a merged change makes an earlier clarification, edge case, or plan decision obsolete, keep the text and append `(superseded by NNNN)`.
- A **deferred** review decision is not forgotten: sdd-review copies it to the target's Open Questions (spec or change) or Risks & Trade-offs (plan) as `deferred in <review file> D-NN`. Later reviews, sdd-tasks, and sdd-verify read those entries.

## 12. Asking the user

- **One step per request.** Each skill finishes its own step, reports the next step, and stops. It never runs the next skill on its own, even when the user pre-approved answers to the questions inside a step; approving answers is not a request to continue the workflow.
- Ask one question at a time. Offer numbered options with the recommended option first and marked `(recommended)`.
- If the agent has no question tool, print the numbered options as text and stop until the user answers.
- Never treat a recommendation as approval. Record the user's actual answer.
- Choosing a status, a reason, or a scope for the user is always a question (ASK), never an automatic fix.

## 13. Scripts

Skills that need them ship these in their `scripts/` folder (POSIX `sh`; Python 3 is used when present):

| Script | Purpose |
|---|---|
| `next-number.sh` | Prints the next `NNNN` for `docs/sdd/` |
| `hash.sh` | Prints the body hash of a document (§10) |
| `validate.sh` | Checks headings, placeholders, ID formats, EARS shape, traceability, and `tasks.json` schema |

If a script cannot run (no shell access), follow the same rule by hand and record the check as `NOT-RUN` with the reason.
