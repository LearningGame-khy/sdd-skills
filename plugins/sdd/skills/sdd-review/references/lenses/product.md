# Lens: product

**Question this lens answers:** Is this the right problem, at the right scope, with a measurable outcome?

**Reads:** the target document, `docs/sdd/constitution.md` (Project Context), the previous rounds' Decision Ledger.
**Default for:** spec and change review (tiers M and L).

## Scope mode

Record the mode in the review frontmatter (`scope_mode`). Default is `hold`.

| Mode | Posture |
|---|---|
| `expand` | Look for missing value the user would clearly want; propose additions. |
| `hold` | Keep the scope as written; flag only gaps that break the stated goal. |
| `reduce` | Look for the smallest version that still delivers the core outcome; propose cuts. |

Every proposed addition or cut is an ASK finding and becomes a Decision Ledger row. Never apply a scope change without the user's answer.

## Checklist

| # | Check | Applies to | Pass when |
|---|---|---|---|
| 1 | The problem names who is affected, how often, and the cost today. | spec | All three appear in Problem & Goals. |
| 2 | There is real evidence (report, metric, incident), not only a belief. | spec | Evidence line cites a source; otherwise raise a premise finding. |
| 3 | The "do nothing" outcome is stated and is worse than the cost of building. | spec | The line exists and is specific. |
| 4 | Every requirement serves a stated goal. | spec, plan | Every REQ has a Serves line pointing at an existing US-ID. |
| 5 | Success is measurable. | spec | Each SC has a metric, a target, and a time of measurement. |
| 6 | Out of Scope lists what a reader might reasonably expect but will not get. | spec | At least one item with a reason, or an explicit "N/A — <reason>". |
| 7 | Scope matches the chosen mode; scope changes are raised as decisions. | spec, plan | No silent additions or cuts compared with the previous round. |
| 8 | Existing features or tools that partly solve the problem are named. | spec | Existing workarounds line names them and why they are not enough, or says none were found. |
| 9 | The smallest version that delivers the core outcome is identifiable. | spec | P1 scenarios alone would deliver value. |
| 10 | Words that carry meaning ("fast", "simple", "secure") are defined. | spec, plan | Replaced by numbers or observable outcomes. |

## Severity guide

- BLOCKER: the goal is missing or contradicts the requirements; scope cannot be judged.
- MAJOR: no evidence for the core premise of a feature with several users or a business case; success is not measurable.
- For a tool whose only user is the requester, the user's own request counts as evidence; a missing Evidence line is at most MINOR.
- MINOR: wording, ordering, or a missing Out of Scope reason.
