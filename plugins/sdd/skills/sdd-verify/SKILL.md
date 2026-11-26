---
name: sdd-verify
description: Verify an implemented SDD feature or change against its documents — run deterministic checks, prove each requirement, must-not, and edge case with evidence, detect traceability gaps and scope drift, and write verify-report.md with a passed, gaps-found, or needs-human verdict. Gaps become new tasks. Also records human verification results. Use after sdd-implement, or when the user asks to verify, check, or sign off an SDD feature.
license: MIT
metadata:
  version: 0.2.0
  part-of: sdd-skills
---

# sdd-verify

Decide, with evidence, whether `docs/sdd/NNNN-<summary>/` is done. Write `verify-report.md`.

Paths below that start with `assets/`, `references/`, or `scripts/` are inside this skill's folder (the folder that contains this SKILL.md). Read `references/conventions.md` before starting; it overrides anything here that seems to conflict.

This skill does one step of the workflow. When it is done, report and name the next step, then stop: do not start another sdd-* skill unless the user asks for it in a new request.

## Two modes

- **Verify run** (default): steps 1 to 9.
- **Record human results:** the user reports results of the Human Verification Needed steps. Go to "Recording human results".

## Verify run

1. **Create or refresh** `verify-report.md` from `assets/verify-report-template.md`, leaving out the sections whose `<!-- tiers: ... -->` marker does not include this work's size; add Human Verification sections whenever a row is `NEEDS-HUMAN`. When a report already exists, carry over its Human Verification Results and Accepted Deviations; ask for a human check again only if the code it covers changed since. Re-check each earlier gap: mark its task `done` if the gap is fixed, or `skipped` with the note `gap withdrawn on re-verify: <reason>` if it no longer applies, and keep the old gap row with that outcome in Follow-up. Fill Scope with body hashes (`sh scripts/hash.sh <file>`), the task count, and the code range (`baseCommit..HEAD` from `tasks.json`, or `N/A — not a git repository`).
2. **Deterministic checks first.** Run and record (command, exit code, result):
   - `sh scripts/validate.sh docs/sdd/NNNN-<summary>`;
   - the project's test, lint, and type-check commands (constitution Project Context);
   - each task's `verification.ref` that is a command or test.
   A check that cannot run is `NOT-RUN` with the reason.
3. **Requirement Coverage.** For each REQ (for a change: each added and modified REQ, plus every Protected Behavior row), work backward: what must exist, be connected, and behave for the statement to hold? Match evidence to every clause of the statement and every scenario (each command, condition, and input variant), not just to a test name. Evidence is a passing test that exercises that clause, a command output, or a reproducible observation. Presence of a file is not evidence of behavior. Also check each deferred item listed in the spec's Open Questions or the plan's Risks.
   - `PASS` with evidence; `FAIL` when evidence contradicts it or nothing implements it.
   - `NEEDS-HUMAN` only when a recorded marker calls for it: Verification `manual check` (in the spec, or `manual` in the plan's traceability), an unresolved edge case, or a leftover `[NEEDS CLARIFICATION]`. Never because you are unsure — then find more evidence or call it `FAIL`.
   - `NOT-RUN` when the check exists but could not run.
4. **Must Not, Edge Cases, Success Metrics, Constitution Compliance:** same rules. Metrics measured after release are `NOT-RUN` with the planned date. Rows that do not apply are `N/A`.
5. **Traceability and reuse.** Spec IDs missing from the plan, plan IDs without tasks, `done` tasks whose code is missing, stubbed, or not wired in, and new code that duplicates existing code named in the plan's Reuse table.
6. **Scope drift.** Compare changed files (`git diff --name-only <base>..HEAD` when available) with the File Plan or the change's Impact table, and look for built behavior that the spec lists as Out of Scope or Must Not. Files under `docs/sdd/` are the SDD documents themselves (task status, reports, the index) and never count as drift. Only files changed by this feature's work count: a file changed by an unrelated commit in the range (another feature, a tooling or dependency update, installed skills) is listed as unrelated, not as a gap; ask the user when you cannot tell.
7. **Gaps.** Each FAIL or missing item gets a `G-NN` row with type `missing`, `partial`, `contradicts`, or `unrequested`. Append one task per gap to `tasks.json` (`phase: convergence`, `origin: verify`, `gapType`, `sourceRef`), with new IDs after the highest existing one. If the user prefers to handle a gap as a separate change (`sdd-change`), write `change NNNN` in the gap's Follow-up column and mark its task `skipped` with that note.
8. **Human Verification Needed.** Numbered steps a person can follow, each with the expected result.
9. **Verdict.** Apply the rule in the template's Verdict guide; write the same value in frontmatter and the Verdict line. Set the spec or change status: `verified` (passed), `needs-human`, or `implementing` (gaps-found). Update the `docs/sdd/README.md` row. Run `sh scripts/validate.sh` once more; it checks that the verdict matches the rows.

Report the verdict, the counts per result, the gaps with their new task IDs, and what a human needs to check. Next step: `sdd-implement` for gaps; for a change with verdict `passed`, `sdd-change` to merge it into the target spec.

## Recording human results

1. Add one row per reported step to Human Verification Results (who, date, PASS or FAIL, note). Use the user's own words.
2. Update the matching Requirement Coverage or Edge Case rows (`PASS` with evidence "human check, step N", or `FAIL` plus a new gap and task).
3. Mark the related `checkpoint` tasks `done` (or add gap tasks for failures).
4. Recompute the verdict, update frontmatter, the Verdict line, the status, and the index row. Run `sh scripts/validate.sh`.

## Rules

- Never mark PASS without evidence you saw in this run or that the user reported.
- Accepted Deviations need the user's explicit acceptance, quoted.
- Do not fix code here. Verification reports; `sdd-implement` fixes.
