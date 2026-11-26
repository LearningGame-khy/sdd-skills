# Lens: ux

**Question this lens answers:** Can the intended user (end user or developer) succeed, understand failures, and recover?

**Reads:** the target document, the project's shared vocabulary (constitution Project Context), the previous rounds' Decision Ledger.
**Default for:** spec and change review (tier L). Added at tier M when the work changes a user interface, CLI, or public API.

## Checklist

| # | Check | Applies to | Pass when |
|---|---|---|---|
| 1 | The main journey is written step by step from the user's view, including how it starts. | spec | US-1 describes the entry point and each step. |
| 2 | Each screen, command, or endpoint has loading, empty, error, success, and partial states as applicable. | spec, plan | States are listed or marked not applicable. |
| 3 | Error messages say what happened and what to do next, without internal jargon. | spec, plan | Example messages or message rules are given. |
| 4 | Terms match the existing product vocabulary. | spec, plan | No new name for an existing concept. |
| 5 | Accessibility basics are covered for UI work. | spec, plan | Keyboard use, focus order, labels, and contrast are addressed or N/A. |
| 6 | Developer-facing features have consistent names, safe defaults, and a short first success. | spec, plan | First use takes few steps; defaults cannot cause harm. |
| 7 | CLI and API outputs define help text, exit or status codes, and machine-readable output. | plan | Interfaces & Contracts lists them. |
| 8 | Destructive or irreversible actions require confirmation or allow undo. | spec | Each such action has a REQ for confirmation or undo. |
| 9 | Slow networks, double submits, and leaving mid-task are handled. | spec, plan | Covered by REQs or edge cases. |
| 10 | Existing user habits are not broken without a migration note. | spec, plan | Changes to existing behavior name the migration. |

## Severity guide

- BLOCKER: the main journey cannot be completed as written; a destructive action has no safeguard.
- MAJOR: missing error or empty states; unclear error messages on the main journey.
- MINOR: wording, vocabulary mismatches, accessibility detail on secondary screens.
