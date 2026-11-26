# Validator

Every skill ships `scripts/validate.sh`. The skills run it after writing; you can run it any time.

```bash
sh <skill-folder>/scripts/validate.sh docs/sdd              # everything
sh <skill-folder>/scripts/validate.sh docs/sdd/0001-user-login
sh <skill-folder>/scripts/validate.sh docs/sdd/0001-user-login/spec.md
```

Options: `--quiet` hides PASS lines; `--strict` also fails on warnings.

Requires `python3`. Install the `jsonschema` package for the full `tasks.json` schema check; without it that check reports `NOT-RUN`.

## Output

One line per result, then a summary:

```
FAIL coverage docs/sdd/0001-user-login/tasks.json: requirements without any task: ['REQ-004']
WARN source-hash docs/sdd/0001-user-login/plan.md: spec.md changed after this plan was written
SUMMARY fail=1 warn=1 pass=12 not-run=0
```

| Exit code | Meaning |
|---|---|
| 0 | no FAIL (and no WARN with `--strict`) |
| 1 | at least one FAIL |
| 2 | could not run (for example, no `python3`) |

## Checks

| Area | Checks |
|---|---|
| All documents | `##` headings match the template in order; no `{{placeholders}}` (reported with line numbers) or guide comments; no empty sections; frontmatter keys and dates; `[VERIFIED]` tags name a location |
| Folders | name format; `spec.md` or `change.md`, not both; no `plan.md` in a change; expected file names |
| `spec.md` | scenarios exist; each requirement has an EARS statement, Serves, Verification, and a scenario; unique IDs; must-not and edge-case rows refer to real requirements; at most 3 clarification markers; unresolved edge cases; implementation words in the spec (technology test) |
| `change.md` | target spec exists; modified and removed IDs exist in the target; added IDs come after the target's highest; Baseline hash still matches |
| `plan.md` | every requirement, must-not, covered edge case, and success metric is traced; every principle is in the Constitution Check; spec hash |
| `tasks.json` | JSON Schema; unique IDs; known dependencies; no cycles; `parallel` matches the computed waves; requirement IDs exist; every requirement has a task; files and boundaries stay within the plan; source hash |
| Reviews | final `Gate:` line; at most 3 rounds; decision statuses; target changed after the review |
| `verify-report.md` | result values; the verdict matches the rows (any FAIL → `gaps-found`, any NEEDS-HUMAN → `needs-human`) and the frontmatter |
| Tables | column names and order match the template table in the same section; values are read by column name |
| Cross-checks | the document status against review gates; the feature index is current (`index.sh`); folders that share a number; review-only principles are listed as non-automated |

## Related scripts

| Script | Use |
|---|---|
| `index.sh [docs/sdd] [--print]` | Regenerate the feature index (or print it) |
| `scope.sh docs/sdd/NNNN-summary` | List files changed on the feature branch: `PLANNED`, `UNPLANNED`, `UNCHANGED`, with the merge-base as `BASE` |
| `worktree.sh create NAME` / `check NAME` / `base` | Create the feature worktree, check that you are in it, show the base branch |
