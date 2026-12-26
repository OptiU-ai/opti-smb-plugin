---
name: opti-decide-invoices
description: "Ranks which unpaid invoices to chase first. Use for \"who owes me\", \"which invoices to chase\", \"who should I chase\"."
---

# opti-decide-invoices

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Get the open invoices as `receivables`: from the books or invoicing system connected in Claude, else from the owner's file (opti-file-intake); the ones saved already are used as they are. When the owner only asks who owes them, open the Invoices board (`opti_boards`, board `invoices`: free) and answer from it; run D08 when they want to know whom to call first.
2. Call `opti_frame` with `decision_id` D08 then `opti_run` (D08). Opti and Opti Pro add the collections optimizer (an older Essentials account gets scored options only). Opti does not score payment terms or a discount for paying early yet: if the owner asks about either, say so in one line and offer the chase list.
3. Commit the chase list only after approval. If the `opti_commit` reply has `replaces`, tell the owner in one line which older plan it replaced (that plan no longer counts and has nothing left to check).

When the owner states a setting (a credit line and its rate, a purchase price, a cost to cut, team hours, a hire cost, how many invoices they can chase), send it in `constraints` under the exact name and unit in the plugin's `references/settings.md` file (`../../references/settings.md` from this skill's folder). Opti ignores a name it does not know and uses its own default, so never guess one.

## Tools

- `opti_frame`
- `opti_run`
- `opti_boards`
- `opti_explain`
- `opti_commit`

## Presentation

The Invoices board: ranked call list, amount, days late, and what each call is expected to bring (`expected_gain_cents` of the run's plan rows). Opti gives no cash by week from the calls. Use tables and numbers; keep prose to one line. The call list holds only invoices past their due date: when the run says no invoice is late yet, say that in one line and never suggest calling a customer whose invoice is not due.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one). If the error's `message` names another plan or another reason (Opti Pro, a payment that did not go through, a trial that ended), say that message with its `upgrade_url` instead.

Never show this note or a link when Opti sends no `upgrade_url` to someone who is an accountant on any company (see opti-guardrails rule 9): say the error's own `message` in plain words instead.
