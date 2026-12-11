---
name: opti-decide-vendors
description: "Plans bills: which to pay when, duplicates, vendor price creep. Use for \"which bills should I pay\", \"can I delay this bill\", \"am I paying twice\", \"vendor raised prices\"."
---

# opti-decide-vendors

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Read Payable[] and vendor history from the books connector.
2. Call `opti_frame` (D05) then `opti_run` (D05). On Opti and Opti Pro the pay-timing optimizer builds the plan (an older Essentials account gets options scored by the forecaster only).
3. Show duplicates and price-creep tripwires the run returns.
4. Commit only after the owner approves.

## Tools

- `opti_frame`
- `opti_run`
- `opti_explain`
- `opti_commit`

## Presentation

The Vendor desk board: bill, due date, pay date, reason. Tripwires listed underneath. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one).
