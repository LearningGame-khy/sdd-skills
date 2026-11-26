# Contribute

## Repository layout

```
.claude-plugin/marketplace.json   Claude Code marketplace (sdd-skills)
plugins/sdd/
  .claude-plugin/plugin.json      plugin manifest; the only place the version is set
  skills/sdd-*/                   the nine skills, each self-contained:
    SKILL.md                      instructions (edit here)
    assets/ references/ scripts/  copies of shared/ files (do not edit here)
shared/                           source of every file copied into the skills
  MANIFEST                        which shared file goes into which skill
  references/conventions.md       the rules every skill follows
  references/lenses/              review lenses (sdd-review only)
  assets/                         templates and tasks.schema.json
  scripts/                        next-number.sh, hash.sh, validate.sh, validate.py,
                                  index.sh, scope.sh, worktree.sh
tools/                            sync, version check, release build
tests/                            script tests and invalid fixtures
docs/                             documentation and examples
```

Each skill folder must be complete on its own, because installers such as `npx skills` copy one skill folder at a time and drop symbolic links that point outside it. That is why shared files are copied rather than linked.

## Change a shared file

1. Edit the file under `shared/`.
2. Run `tools/sync-shared.sh` to copy it into every skill listed in `shared/MANIFEST`.
3. Run the tests.

CI fails if a copy differs from its source (`tools/sync-shared.sh --check`).

## Test

```bash
tests/run.sh
```

The tests cover:

- the helper scripts;
- validation of every example under `docs/examples/` and every `tests/fixtures/valid-*` (must pass), and every `tests/fixtures/invalid-*` (must fail);
- mutation tests that break the example on purpose and expect the validator to catch it;
- `worktree.sh` and `scope.sh` in a throwaway git repository (worktree creation, merges from `main`, unplanned and untracked files);
- relative links in `README.md` and `docs/`.

Install `jsonschema` (`pip install jsonschema`) for the full schema check.

CI also checks each `SKILL.md`:

- frontmatter uses only Agent Skills standard keys;
- `name` matches the folder;
- 500 lines at most;
- no Claude-only variables.

CI also checks that `npx skills` finds all nine skills.

## Release

1. Move the `[Unreleased]` notes in `CHANGELOG.md` under a new `## [X.Y.Z] - YYYY-MM-DD` heading.
2. Set the same version in `plugins/sdd/.claude-plugin/plugin.json`.
3. Run `tools/check-version.sh` and `tests/run.sh`.
4. Commit, tag `vX.Y.Z`, and push the tag.

The release workflow checks that the tag, the plugin version, and the changelog agree. It then runs the tests, builds `sdd-skills-X.Y.Z.zip` with `SHA256SUMS` (`tools/build-release.sh`, byte-identical on any machine), and publishes the GitHub release.

Template structure changes raise at least the minor version.
