<div align="center">

# sdd-skills

**Spec first. Verify with evidence.**

**Spec Driven Development skills for Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, and any agent that supports Agent Skills.**

[![CI](https://img.shields.io/github/actions/workflow/status/LearningGame-khy/sdd-skills/ci.yml?branch=main&label=CI)](https://github.com/LearningGame-khy/sdd-skills/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/LearningGame-khy/sdd-skills)](https://github.com/LearningGame-khy/sdd-skills/releases)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

</div>

---

## Description

sdd-skills is a set of nine [Agent Skills](https://agentskills.io) that take an AI coding agent from a feature request to verified code through written specifications. Every step writes a document from a fixed template into `docs/sdd/` in your project, so specs, plans, tasks, and verification results look the same on every feature and stay in your repository next to the code.

The skills lean on checks rather than instructions: a bundled validator checks document structure and traceability, project principles name the tool that enforces them, and a feature is done only when each requirement has evidence that it works.

---

## How it works

Each feature goes through the same loop, scaled to its size:

1. **Specify** — write what to build and why: scenarios, requirements in EARS form, must-nots, edge cases
2. **Review** — check the spec (and later the plan) through product, engineering, qa, security, and ux lenses; you decide every change
3. **Plan** — design how to build it, reusing existing code, and map every requirement to how it will be verified
4. **Implement** — work through dependency-ordered tasks inside the planned files
5. **Verify** — prove each requirement with evidence; gaps become new tasks

Each feature runs on its own branch in its own git worktree, so several can move forward in parallel; `main` changes only when you merge a branch. Changes to an existing feature are written as deltas (`sdd-change`) and merged back into the original spec once verified, so specs stay current.

---

## Quickstart

**Claude Code**

```
/plugin marketplace add LearningGame-khy/sdd-skills
/plugin install sdd@sdd-skills
```

**Other agents**

```bash
npx skills add LearningGame-khy/sdd-skills
```

Then, in your project:

```
/sdd-init         # once: project principles and the feature index (merge its branch into main)
/sdd-specify      # describe a new feature; continue in the worktree it creates
```

For team, organization, offline installs, and updates, see [Install](docs/how-to/install.md) and [Update](docs/how-to/update.md). New here? Follow [Your first feature](docs/tutorials/your-first-feature.md).

---

## Documentation

**Tutorials**
- [Your first feature](docs/tutorials/your-first-feature.md)

**How-to guides**
- [Install](docs/how-to/install.md) · [Update](docs/how-to/update.md)
- [Change an existing feature](docs/how-to/change-an-existing-feature.md)
- [Contribute](docs/how-to/contribute.md)

**Reference**
- [Skills](docs/reference/skills.md) · [Artifacts](docs/reference/artifacts.md) · [Validator](docs/reference/validator.md)

**Explanation**
- [Design principles](docs/explanation/design.md)

**Examples** — complete runs on small CLIs: [bm](docs/examples/bm/) (Claude Code) · [todo](docs/examples/todo/) (Codex)

Full index: [docs/README.md](docs/README.md) · Release notes: [CHANGELOG.md](CHANGELOG.md)

---

## License

MIT License. See [LICENSE](LICENSE). Documents and code you create with these skills are yours.
