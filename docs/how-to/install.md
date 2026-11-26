# Install

Install all nine skills; they hand work to each other by name.

**Requirements:** an agent that supports Agent Skills, plus `sh` and `python3` for the helper scripts. The optional `jsonschema` Python package enables the full `tasks.json` schema check. Without the scripts, the skills ask the agent to apply the same rules by hand.

## Claude Code — personal

```
/plugin marketplace add LearningGame-khy/sdd-skills
/plugin install sdd@sdd-skills
```

Skills appear as `/sdd:sdd-specify` and so on; `/sdd-specify` also works when no other command uses that name. Claude also picks the right skill from a plain request such as "write a spec for ...".

## Claude Code — team (one project)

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

To pin a version, add the marketplace at a tag: `/plugin marketplace add LearningGame-khy/sdd-skills#v0.3.0`.

## Claude Code — organization

Administrators can put the same `extraKnownMarketplaces` and `enabledPlugins` keys in managed settings so every member gets the marketplace, and may set `autoUpdate: true` for it. See the Claude Code documentation on plugin marketplaces and managed settings.

## Other agents (Codex, Cursor, GitHub Copilot, Gemini CLI, ...)

Use the [`skills`](https://github.com/vercel-labs/skills) installer:

```bash
npx skills add LearningGame-khy/sdd-skills            # into this project
npx skills add LearningGame-khy/sdd-skills -g         # for your user
npx skills add LearningGame-khy/sdd-skills --list     # list the skills first
```

### Codex notes

- Codex loads skills from `.agents/skills/` (project) or `~/.agents/skills/` (user); `npx skills add ... -a codex` installs there. Ask for a skill by name ("use sdd-specify to ...") or describe the task.
- In the default `workspace-write` sandbox, `.git` is read-only, so Codex cannot commit. The skills report the commit they could not make and continue; commit yourself before running `sdd-verify`, so its `baseCommit..HEAD` range contains the work.

## Manual or offline

1. Download `sdd-skills-<version>.zip` and `SHA256SUMS` from [Releases](https://github.com/LearningGame-khy/sdd-skills/releases).
2. Check the archive: `sha256sum -c SHA256SUMS`.
3. Unzip the `sdd-*` folders into your agent's skills folder, for example `~/.claude/skills/`, `.claude/skills/`, or `.agents/skills/`.

## Check the install

Ask the agent to run `sdd-init` in a project. It should create `docs/sdd/constitution.md` and `docs/sdd/README.md`.
