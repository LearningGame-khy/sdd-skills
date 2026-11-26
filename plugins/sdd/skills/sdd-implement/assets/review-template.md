---
template: review@1.0.0
feature: {{NNNN-summary}}
target: {{spec.md|plan.md|change.md}}
lenses: [{{LENS_LIST}}]
scope_mode: {{expand|hold|reduce}}
execution: {{parallel|sequential}}
max_rounds: 3
created: {{YYYY-MM-DD}}
updated: {{YYYY-MM-DD}}
---

# Review: {{NNNN-summary}} / {{TARGET}}

<!-- guide: Save as spec-review.md, plan-review.md, or change-review.md. The review step writes only this file; the target document changes only in the apply step, after the user answers. Add one Round block per round, before the Decision Ledger; never rewrite earlier rounds. -->

<!-- repeat: one block per round (at most 3) -->

## Round 1 ({{YYYY-MM-DD}})

- **Target body SHA-256 (before this round):** {{HASH_OR_unknown}}

### Structural Pre-check

<!-- guide: Run validate.sh on the folder before any lens. One row per check name that validate.sh reported for the target document (for example structure, requirements, ears, traceability, technology-test, clarification), with the worst result for that check: PASS, FAIL, WARN, or NOT-RUN (with the reason). Details holds counts and locations. -->

| Check | Result | Details |
|---|---|---|
| {{CHECK_NAME}} | {{RESULT}} | {{DETAILS}} |

### Premises

<!-- guide: Round 1 only; in later rounds write "N/A — checked in round 1". 3 to 5 beliefs the document takes for granted and whether it gives evidence. An unsupported premise becomes an ASK finding. -->

| # | Premise | Evidence in document | Status |
|---|---|---|---|
| 1 | {{PREMISE}} | {{QUOTE_OR_none}} | {{supported|unsupported}} |

### Lens Checklist

<!-- guide: One row per lens. List checklist item numbers that passed, that produced findings, and that did not apply. -->

| Lens | Passed | Findings | Not applicable |
|---|---|---|---|
| {{LENS}} | {{ITEM_NUMBERS}} | {{ITEM_NUMBER → FINDING_ID, ...}} | {{ITEM_NUMBERS_OR_-}} |

### Findings

<!-- guide: One entry per finding, same format for every lens. Severity: BLOCKER (must fix before the next step), MAJOR (should fix), MINOR (optional). Confidence at most 5 when Evidence has no quote. Action: AUTO-FIX only for mechanical fixes that do not change meaning (typo, broken link, ID format); choosing a status, reason, or scope is always ASK. Write None if there are no findings. -->

<!-- repeat: one entry per finding -->

- **R1-F1** [{{BLOCKER|MAJOR|MINOR}}] (confidence: {{N}}/10) `{{FILE}}#{{SECTION_OR_ID}}` — {{ISSUE}} → {{SUGGESTION}} [{{AUTO-FIX|ASK}}]
  - Lens: {{LENS}}
  - Evidence: "{{SHORT_QUOTE}}"

### Dropped

<!-- guide: Findings removed while merging lens results, with the reason (duplicate, taste only, out of scope, contradicts the constitution). Write None if nothing was dropped. -->

| Lens | Finding | Reason |
|---|---|---|
| {{LENS}} | {{FINDING}} | {{REASON}} |

### Not Judged

<!-- guide: Items a lens saw but left to another lens or a later step. Write None if empty. -->

- {{ITEM}} — {{WHY}}

### Applied Changes

<!-- guide: Filled in the apply step: AUTO-FIX findings, and ASK findings whose decision is approved. -->

| Finding | Change made | Approval |
|---|---|---|
| {{FINDING_ID}} | {{CHANGE}} | {{AUTO-FIX|D-ID}} |

## Decision Ledger

<!-- guide: One row per ASK finding. Status: open, approved, rejected, deferred. A BLOCKER can never be deferred; it stays open until resolved. A recommendation is not an answer: Answer records what the user actually said. -->

| ID | Findings | Decision | Proposed by | Status | Answer | Applied in |
|---|---|---|---|---|---|---|
| D-01 | {{FINDING_IDS}} | {{DECISION}} | {{LENS}} | {{STATUS}} | {{USER_ANSWER}} | {{ROUND}} |

## Summary

<!-- guide: A finding is open until it appears in Applied Changes or its decision is rejected or deferred. Stop after round 3, or earlier when no BLOCKER or MAJOR is open (converged) or when the number of open BLOCKER + MAJOR findings did not go down from the previous round (stalled). For tiers M and L, every MAJOR needs a decision (approved, rejected, or deferred) before the gate passes. -->

- Rounds run: {{N}} / 3 (stop reason: {{converged|stalled|max-rounds}})
- Open findings: BLOCKER {{N}} · MAJOR {{N}} · MINOR {{N}}
- Deferred decisions: {{D-IDS_OR_None}} (each also listed in the target's Open Questions or Risks)
- Final target body SHA-256: {{HASH_AFTER_APPLIED_CHANGES}}

<!-- guide: The last line of the file is exactly "Gate: PASS" or "Gate: BLOCKED (<n> open)", where n counts open BLOCKER findings plus (tiers M, L) MAJOR findings without a decision. Other skills read this line. -->
Gate: {{PASS|BLOCKED (n open)}}
