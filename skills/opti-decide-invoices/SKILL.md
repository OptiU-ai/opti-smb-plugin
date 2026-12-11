---
name: opti-decide-invoices
description: "Ranks who to chase, terms and early-pay discounts. Use for \"who owes me\", \"which invoices to chase\", \"should I offer a discount for early payment\"."
---

# opti-decide-invoices

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Read Receivable[] (customer refs hashed) from the books connector.
2. Call `opti_frame` (D08) then `opti_run` (D08). Opti and Opti Pro add the collections optimizer (an older Essentials account gets scored options only).
3. Commit the chase list only after approval.

## Tools

- `opti_frame`
- `opti_run`
- `opti_explain`
- `opti_commit`

## Presentation

The Invoice desk board: ranked call list, amount, days late, expected cash by week. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one).
