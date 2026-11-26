# Lens: security

**Question this lens answers:** Who can do what, what can go wrong when someone misuses it, and what leaks if it fails?

**Reads:** the target document, the feature's `spec.md`, `docs/sdd/constitution.md`, the previous rounds' Decision Ledger.
**Default for:** plan review (tier L). Added at any tier when the work touches authentication, authorization, money, personal data, or data that crosses a trust boundary (network requests, uploaded files, third-party responses). Arguments typed by the local user of a CLI do not count as crossing a trust boundary.

## Checklist

| # | Check | Applies to | Pass when |
|---|---|---|---|
| 1 | Every entry point is listed with who may call it. | plan | Interfaces & Contracts covers API, CLI, UI form, file input, and messages. |
| 2 | Authentication and authorization rules are stated per action, including the deny case. | spec, plan | Each protected action has an allow rule and a deny outcome. |
| 3 | Untrusted input is validated at the boundary with written rules. | spec, plan | Type, size, and format limits are stated. |
| 4 | Secrets have a named source and never reach logs, docs, or the repository. | plan | Secret source named; logging rules exclude them. |
| 5 | Personal or sensitive data is identified with storage, retention, and deletion. | spec, plan | Key Entities or Data Model marks sensitive fields and their lifecycle. |
| 6 | Output reaching a shell, query, HTML, or LLM prompt is encoded or constrained for that sink. | plan | Each sink names its encoding or parameterization. |
| 7 | Failure paths do not leak internals and do not fail open. | spec, plan | Error outcomes are generic to the user; denial is the default on error. |
| 8 | New third-party packages are checked for origin and maintenance. | plan | Each new package is tagged [VERIFIED: source] or [ASSUMED]. |
| 9 | Abuse cases are considered for externally reachable features. | spec, plan | Rate, volume, cost, and enumeration are covered or dismissed. |
| 10 | Security-relevant events are logged for investigation without secrets. | plan | Events and fields to log are listed. |

## Severity guide

- BLOCKER: missing authorization on a protected action; secrets or personal data exposed; injection path with no encoding.
- MAJOR: no input limits; fail-open error handling; unverified new package on a sensitive path.
- MINOR: logging detail, naming of roles.
