---
name: opti-check-back
description: "Checks how a past decision turned out. Use when a check-back date is reached, or the owner asks \"how did it go\", \"did that work\"."
---

# opti-check-back

Claude thinks. Opti decides. Minimum plan: **Essentials**.

## Steps

1. Call `opti_ledger` with status due.
2. Read the actuals named by the decision from connectors.
3. Call `opti_check` with decision_id and actuals.
4. On Growth or Pro call `opti_score`.

## Tools

- `opti_ledger`
- `opti_check`
- `opti_score`

## Presentation

Outcome vs expectation table (expected band, actual, in band yes/no) and the score change. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Essentials plan: https://smb.optiu.ai/?src=claude&plan=essentials#start" (use the `upgrade_url` from the error if it has one).
