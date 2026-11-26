# sdd-skills

Spec Driven Development (SDD) skills for AI coding agents. They turn a feature request into a reviewed specification, a plan, a task list, working code, and an evidence-based verification report — always with the same document templates, under `docs/sdd/` in your project.

The skills follow the open [Agent Skills](https://agentskills.io) format, so they work in Claude Code and in other agents that support `SKILL.md` (Codex, Cursor, GitHub Copilot, Gemini CLI, and others).

## What you get

| Skill | What it does | Writes |
|---|---|---|
| `sdd-init` | Sets up project principles, each tied to the tool that enforces it | `docs/sdd/constitution.md`, `docs/sdd/README.md` |
| `sdd-specify` | Writes the spec for a new feature: scenarios, EARS requirements, must-nots, edge cases, success metrics, scope | `docs/sdd/NNNN-<summary>/spec.md` |
| `sdd-clarify` | Asks the open questions one at a time and writes the answers back | `spec.md` |
| `sdd-review` | Reviews a spec, plan, or change through product, engineering, qa, security, and ux lenses; records decisions and a pass/blocked gate | `spec-review.md`, `plan-review.md`, `change-review.md` |
| `sdd-plan` | Designs the implementation, reusing existing code, and traces every requirement to how it will be verified | `plan.md` |
| `sdd-tasks` | Breaks the plan into dependency-ordered tasks tied to requirements and files | `tasks.json` |
| `sdd-implement` | Implements task by task, inside the planned files; confirms its understanding first for larger work | code, `tasks.json` status |
| `sdd-verify` | Proves each requirement with evidence, finds gaps and scope drift, and turns gaps into tasks | `verify-report.md` |
| `sdd-change` | Changes an existing feature (bug fix, change, removal, refactor) and merges it back into the original spec once verified | `NNNN-<summary>/change.md` |

### Typical flow

```
sdd-init                                   (once per project)
sdd-specify → sdd-clarify → sdd-review → sdd-plan → sdd-review → sdd-tasks → sdd-implement → sdd-verify
sdd-change  → sdd-tasks → sdd-implement → sdd-verify → sdd-change (merge)
```

Work is sized `XS`, `S`, `M`, or `L`; smaller work skips clarify, review, and the understanding check. See `references/conventions.md` in any skill for the full rules.

### Output layout in your project

```
docs/sdd/
├── README.md              # feature index, kept up to date by the skills
├── constitution.md        # project principles
├── 0001-user-login/
│   ├── spec.md
│   ├── spec-review.md
│   ├── plan.md
│   ├── plan-review.md
│   ├── tasks.json
│   └── verify-report.md
└── 0002-login-lockout-fix/
    ├── change.md
    ├── tasks.json
    └── verify-report.md
```

### Design choices

- **Fixed templates.** Every artifact is a copy of a template with fixed sections. `scripts/validate.sh` checks structure, IDs, EARS requirement shape, requirement-to-plan-to-task traceability, the `tasks.json` schema, and that verdicts match their evidence.
- **Checks over prose.** Each project principle names the lint rule, test, or CI job that enforces it. Requirements name how they are verified, and verification needs evidence: a file that exists is not proof that a behavior works.
- **Specs stay current.** Changes are written as deltas and merged back into the original spec after they pass verification.
- **Reviews are read-only.** Reviewers report findings; changes are applied only with your approval, and every decision is recorded.

## Requirements

- An agent that supports Agent Skills.
- `sh` and `python3` for the helper scripts. The optional `jsonschema` Python package enables full `tasks.json` schema checks. Without them, the skills ask the agent to apply the same rules by hand.

## Install

### Claude Code — personal

```
/plugin marketplace add LearningGame-khy/sdd-skills
/plugin install sdd@sdd-skills
```

Skills appear as `/sdd:sdd-specify` and so on; `/sdd-specify` also works when no other command has that name. Claude also picks the right skill from your request.

### Claude Code — team (one project)

Commit this to the project's `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "sdd-skills": {
      "source": { "source": "github", "repo": "LearningGame-khy/sdd-skills" }
    }
  },
  "enabledPlugins": { "sdd@sdd-skills": true }
}
```

Each teammate trusts the folder when Claude Code asks, then runs once:

```
claude plugin install sdd@sdd-skills --scope project
```

To pin a version, add the tag to the marketplace: `/plugin marketplace add LearningGame-khy/sdd-skills#v0.1.0`.

### Claude Code — organization

Administrators can put the same `extraKnownMarketplaces` and `enabledPlugins` keys in managed settings so every member gets the marketplace, and may set `autoUpdate: true` for it. See the Claude Code documentation on plugin marketplaces and managed settings.

### Other agents (Codex, Cursor, Copilot, Gemini CLI, ...)

Use the [`skills`](https://github.com/vercel-labs/skills) installer:

```
npx skills add LearningGame-khy/sdd-skills            # into this project
npx skills add LearningGame-khy/sdd-skills -g         # for your user
npx skills add LearningGame-khy/sdd-skills --list     # see the skills first
```

Install all nine skills; they refer to each other by name.

### Manual / offline

Download `sdd-skills-<version>.zip` from the [Releases](https://github.com/LearningGame-khy/sdd-skills/releases) page, check it against `SHA256SUMS`, and unzip the `sdd-*` folders into your agent's skills folder (for example `~/.claude/skills/`, `.claude/skills/`, or `.agents/skills/`).

## Update

The skills never check for updates on their own; you decide when to update.

| Installed with | Update |
|---|---|
| Claude Code plugin | `/plugin marketplace update sdd-skills`, then update the plugin from `/plugin` (or turn on auto-update for this marketplace in `/plugin`) |
| Team settings with a pinned tag | Change the tag in `.claude/settings.json` |
| `npx skills` | `npx skills update` |
| Manual | Replace the `sdd-*` folders with those from a newer release zip |

Release notes are in [CHANGELOG.md](CHANGELOG.md). Template changes that alter document structure raise at least the minor version.

## Your documents are yours

Documents and code that you create with these skills belong to you. The MIT license of this repository covers the skills, templates, and scripts, not your project's output.

## Contributing

Shared files (conventions, templates, scripts, lenses) live in `shared/` and are copied into each skill by `tools/sync-shared.sh`, as listed in `shared/MANIFEST`. Do not edit the copies inside `plugins/sdd/skills/*/` directly.

```
tools/sync-shared.sh          # copy shared/ into the skills
tests/run.sh                  # script tests, fixture validation, mutation tests
tools/check-version.sh        # plugin.json, CHANGELOG, and tag agree
tools/build-release.sh        # dist/sdd-skills-<version>.zip + SHA256SUMS
```

## Acknowledgements

The workflow draws on ideas published by [GitHub Spec Kit](https://github.com/github/spec-kit), [Kiro](https://kiro.dev) (EARS requirements), [OpenSpec](https://github.com/Fission-AI/OpenSpec) (change deltas), [GSD Core](https://github.com/open-gsd/gsd-core), [gstack](https://github.com/garrytan/gstack), [pstack](https://github.com/cursor/plugins), and [superpowers](https://github.com/obra/superpowers). All skill text, templates, and scripts here are original work. EARS (Easy Approach to Requirements Syntax) was introduced by Mavin et al. in 2009.

## License

[MIT](LICENSE)
