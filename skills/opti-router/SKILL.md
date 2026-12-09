---
name: opti-router
description: "Routes any money or business decision question to the right Opti skill. Use when the owner asks about cash, bills, invoices, prices, hiring, stock, marketing, or says \"should I...\", \"can I afford...\", \"what should I do about...\"."
---

# opti-router

Claude thinks. Opti decides. Minimum plan: **Essentials**.

## Steps

1. Call `opti_status`. If status is not `active` or `trialing`, show the upgrade note and stop.
2. Match the question to one skill: cash/borrow/big purchase -> opti-decide-cash; bills -> opti-decide-vendors; invoices -> opti-decide-invoices; price/discount -> opti-decide-pricing; hiring/hours -> opti-decide-team; stock -> opti-decide-inventory; marketing -> opti-decide-marketing; "will I have enough cash" -> opti-forecast; "why" -> opti-explain.
3. If the plan does not include that skill's tier, say so in one sentence with the upgrade link.
4. If nothing matches, use opti-decide-cash with decision D00 (general).

## Tools

- `opti_status`

## Presentation

One line saying which Opti desk will handle the question, then hand over. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Essentials plan: https://smb.optiu.ai/?src=claude&plan=essentials#start" (use the `upgrade_url` from the error if it has one).
