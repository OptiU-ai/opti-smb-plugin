---
name: opti-check-back
description: "Checks how a past decision turned out. Use when a check-back date is reached, or the owner asks \"how did it go\", \"did that work\"."
---

# opti-check-back

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Call `opti_ledger` with filter `{"status": "due"}` (decisions with a check-back due today or earlier). When none is due, or the owner asks how one plan did, call it with no filter and take the approved decision they mean; when none is approved, say so. If its status is `replaced`, name the plan that replaced it (`replaced_by`) and when (`replaced_at`). Stop for that row and do not call `opti_check`. When its row has no `asks`, do not check again. If it has an `outcome`, show it with the figures from `opti_boards` with board "decisions". For a `closed` row with no `outcome`, say the approval was taken back and there is nothing to check. When its check-back is still ahead, say that date first and that an answer now uses that check-back, and go on only if the owner wants it now. Name each decision by the `label` of its row, which says which option was approved and when.
2. Each row's `asks` lists the figures its check needs (`key` and the plain question `ask`): cash today for every decision, and for a chase (Who to chase) also all money customers paid on invoices since the run's cash date (every invoice, including new ones). Money found uses the total to confirm a chase. It does not change when later forecasts expect customers to pay. A price change or a discount has a second question in `also`, its sales since that date: ask it with the first and send the answer as `revenue_cents`. Read each one a connector gives. Ask the owner each one no connector gives with its `ask`, one plain question each (for a chase: "How much have customers paid you on invoices since <the plan's cash date>, all invoices together?"). Never guess or work out a figure: if the owner does not know one, leave it out and say Money found keeps a chase as expected until the money collected is sent.
3. Call `opti_check` once per decision with decision_id and every `asks` answer in the same actuals, in integer cents (`cash_cents`, `revenue_cents`, `collected_cents`; $1,234.56 = 123456). Always send `as_of`, the day the figures are from (today's date unless the owner names another day): without it Opti dates the figures to the check-back's due day, so an early answer (a few days of sales held against weeks of forecast) reads as worse than expected and skews every later forecast. When the owner gives today's balance, Opti then saves it as the cash position and the forecast starts from it, so do not send that cash again with `opti_forecast`. If the result has a `note`, show it, except one that says the next check-back is due too: then send the same call once more, without asking the owner again, and do not show them that sentence. If the note says nothing was recorded, show only the note (no outcome table, no score) and stop: there is no result to present yet.
4. Call `opti_score` (Opti and Opti Pro; an older Essentials account gets PLAN_REQUIRED).

## Tools

- `opti_ledger`
- `opti_boards`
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

Never show this note or a link when Opti sends no `upgrade_url` to someone who is an accountant on any company (see opti-guardrails rule 9): say the error's own `message` in plain words instead.
