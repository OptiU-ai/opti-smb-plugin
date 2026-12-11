---
name: opti-decide-inventory
description: "Plans reorders and stock levels. Use for \"what should I reorder\", \"how much stock\", \"am I overstocked\"."
---

# opti-decide-inventory

Claude thinks. Opti decides. Minimum plan: **Opti Pro**.

## Steps

1. Read SkuSeries and lead times (Shopify, Square or Opti Connect item_day).
2. Call `opti_frame` (D10 reorder or D13 stock levels) then `opti_run`.
3. Commit after approval.

## Tools

- `opti_frame`
- `opti_run`
- `opti_explain`
- `opti_commit`

## Presentation

Reorder plan table: SKU, order qty, order week, cash tied up. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti Pro plan: https://smb.optiu.ai/?src=claude&plan=pro#start" (use the `upgrade_url` from the error if it has one).
