---
name: opti-decide-pricing
description: "Tests a price rise or a discount. Use for \"should I raise prices\", \"what if I discount 10%\"."
---

# opti-decide-pricing

Claude thinks. Opti decides. Minimum plan: **Growth**.

## Steps

1. Read ProductRevenue from Stripe, Square or Shopify.
2. Call `opti_frame` (D06 price change or D07 discount) then `opti_run`.
3. Commit after approval.

## Tools

- `opti_frame`
- `opti_run`
- `opti_explain`
- `opti_commit`

## Presentation

Price options table with volume risk and odds. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Growth plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one).
