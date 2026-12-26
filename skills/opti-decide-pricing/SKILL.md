---
name: opti-decide-pricing
description: "Tests a price rise or a discount. Use for \"should I raise prices\", \"what if I discount 10%\"."
---

# opti-decide-pricing

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. D06 and D07 need the cash and the weekly sales only: never send an owner to look for sales by item first. For a store connected with Opti Connect, `opti_forecast` with `connected` (`../../references/connectors/opti-connect.md`) reads and saves the items' sales and costs itself.
2. Call `opti_frame` with the `decision_id` (D06 price change or D07 discount) then `opti_run`.
3. Commit after approval.

When the owner states a setting (a credit line and its rate, a purchase price, a cost to cut, team hours, a hire cost, how many invoices they can chase), send it in `constraints` under the exact name and unit in the plugin's `references/settings.md` file (`../../references/settings.md` from this skill's folder). Opti ignores a name it does not know and uses its own default, so never guess one.

When the owner names a percent ("raise prices 8%", "25% off"), send it as `price_change_pct` in `constraints`: without it Opti tests 5% up or 10% off, not their number.

A discount for paying an invoice early ("2% off if they pay in 10 days") is not D07, which lowers the price of every sale. Opti does not score it yet: say so in one line and offer the chase list (D08).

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

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one). If the error's `message` names another plan or another reason (Opti Pro, a payment that did not go through, a trial that ended), say that message with its `upgrade_url` instead.

Never show this note or a link when Opti sends no `upgrade_url` to someone who is an accountant on any company (see opti-guardrails rule 9): say the error's own `message` in plain words instead.
