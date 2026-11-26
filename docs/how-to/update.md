# Update

The skills never check for updates on their own; you decide when to update. Read [CHANGELOG.md](../../CHANGELOG.md) first: a change to template structure raises at least the minor version, and documents already in `docs/sdd/` keep the template version they were written with (`template: spec@1.0.0` in their frontmatter).

| Installed with | Update |
|---|---|
| Claude Code plugin | `/plugin marketplace update sdd-skills`, then update the plugin from `/plugin`. You can also turn on auto-update for this marketplace in `/plugin`. |
| Team settings pinned to a tag | Change the tag in `.claude/settings.json` (`...sdd-skills#vX.Y.Z`) and commit. |
| Organization managed settings | Administrators update the managed settings; `autoUpdate: true` keeps members current. |
| `npx skills` | `npx skills update` |
| Manual or offline | Replace the `sdd-*` folders with those from a newer release archive. |
