---
name: opti-check-back
description: "Checks how a past decision turned out. Use when a check-back date is reached, or the owner asks \"how did it go\", \"did that work\"."
---

# opti-check-back

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Call `opti_ledger` with filter `{"status": "due"}` (decisions with a check-back due today or earlier). Call `opti_status` too and name each due decision by the `label` of its `next_check_backs` row (same `decision_id`): it says which option was approved and when, so two approvals of the same decision read apart.
2. Read the actuals named by the decision from connectors.
3. Call `opti_check` with decision_id and actuals in integer cents (`cash_cents`, `revenue_cents`, `collected_cents`; $1,234.56 = 123456). If the result has a `note`, show it. If the note says nothing was recorded, show only the note (no outcome table, no score) and stop: there is no result to present yet.
4. Call `opti_score` (Opti and Opti Pro; an older Essentials account gets PLAN_REQUIRED).

## Tools

- `opti_ledger`
- `opti_status`
- `opti_check`
- `opti_score`

## Presentation

Outcome vs expectation table (the expected band `band_cents` at `week_start` as bad case, likely and good case, never P10/P50/P90; `actual_cents`; in band yes/no; money in whole dollars) and the score change (`score_delta`; none on the first check). Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one). If the error's `message` names another plan or another reason (Opti Pro, a payment that did not go through, a trial that ended), say that message with its `upgrade_url` instead.
