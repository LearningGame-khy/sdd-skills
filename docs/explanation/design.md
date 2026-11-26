# Design principles

## Specs that stay current

Many spec-driven setups write a spec, build from it, and never touch it again. Six months later the spec describes software that no longer exists. sdd-skills aims for specs that evolve with the code. Changes are written as deltas with `sdd-change`, verified, and then merged into the original spec, which keeps a Change History. Obsolete clarifications and plan rows are marked superseded rather than deleted.

## Fixed templates

Every document is a copy of a template with fixed sections, so every feature's documents look the same, reviewers know where to look, and a script can check them. Empty sections are stated explicitly (`None` or `N/A — reason`) instead of being left out, so a missing section means a mistake, not a choice.

## Checks over prose

Written rules are easy for an agent to skip or to over-apply. Wherever possible, the skills turn rules into checks:

- **Validator.** It checks document structure, IDs, requirement shape, traceability from spec to plan to tasks, the task graph, and whether a verdict matches its evidence.
- **Principles.** Each project principle names the lint rule, type check, test, or CI job that enforces it. Principles enforced only by review are listed separately, with a plan to automate them.
- **Requirements.** Each requirement names how it will be verified, and the plan says where that check lives.

## Evidence, not presence

A feature is done when each requirement has evidence that its behavior works: a passing test that exercises it, a command output, or a recorded human check. A file that exists, or a test suite that passes, is not enough on its own. `sdd-verify` works backward from each requirement, and it asks a human only when the documents call for a manual check, never because the verifier is unsure.

## Read-only reviews, recorded decisions

Reviewers report findings with a severity, a confidence, and a quote from the document. They never edit. You approve or reject each proposed change, and the Decision Ledger records your actual answer. A blocking finding cannot be deferred. Deferred decisions are copied into the reviewed document so later steps see them. Reviews stop after three rounds or when the number of open findings stops going down.

## Effort matched to size

A one-line fix should not need the process of a multi-week feature. Work is sized `XS`, `S`, `M`, or `L`. Smaller sizes skip clarification, reviews, and the understanding check before implementation.

## Spec versus plan

The spec says what and why; the plan says how. The test: if a sentence stays true when the technology changes, it belongs in the spec. The interface users see (commands, messages, public API shapes) is part of what.

## Portable skills

The skills use only the Agent Skills standard frontmatter, plain `sh` and `python3` scripts, and no agent-specific variables. They run in Claude Code and in other agents. When a script cannot run, the skills tell the agent to apply the same rule by hand and record the check as not run.

## Parallel work on branches

Every feature or change lives on its own branch in its own worktree, never on `main`. Several features can therefore be specified, built, and verified at the same time without touching each other, and `main` only changes when you merge a reviewed branch. Two consequences are handled on purpose by people, not by the skills: a number picked twice by parallel branches is renumbered during review, and the generated feature index is rebuilt with a script when branches meet.

Verification looks only at what this branch changed (from the merge-base with `main`), so work merged in from `main` never counts against the feature. A changed file that the plan did not list is never judged by the agent: you decide whether it belongs to the feature.

## No self-updating

The skills never check for updates or contact a server. You choose when to update through your install channel ([Update](../how-to/update.md)).

## Acknowledgements

The workflow draws on ideas published by [GitHub Spec Kit](https://github.com/github/spec-kit), [Kiro](https://kiro.dev) (EARS requirements, bug-fix specs), [OpenSpec](https://github.com/Fission-AI/OpenSpec) (change deltas), [GSD Core](https://github.com/open-gsd/gsd-core) (traceability, verifier abstention), [gstack](https://github.com/garrytan/gstack) (review lenses, decision ledger), [pstack](https://github.com/cursor/plugins), and [superpowers](https://github.com/obra/superpowers), and on Lauren Tan's talk "All Code Is Slop (Except Mine)" (checks over prose). All skill text, templates, and scripts here are original work. EARS (Easy Approach to Requirements Syntax) was introduced by Mavin et al. in 2009.
