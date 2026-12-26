---
name: opti-forecast
description: "Shows 13-week cash with odds. Use when the owner asks \"will I have enough cash\", \"when do I run low\", \"cash forecast\", \"can I make payroll\". To show a board (\"show my cash board\"), use opti-boards instead."
---

# opti-forecast

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Gather CashPosition, Receivable[], Payable[], PayrollSchedule (total only), RevenueSeries and `operating_costs` (weekly spending that is not a bill or payroll: rent, card purchases, supplies) and `bill_payments` (weekly money already paid on bills, so bills that have not arrived yet are counted) from connectors (field maps in the plugin's `references/connectors/` folder, `../../references/connectors/` from this skill's folder) or files. For a store connected with Opti Connect, never read or copy its rows yourself: send `connected`, one entry per store, in the same `opti_forecast` call as the bank balance, bills and payroll (`../../references/connectors/opti-connect.md`).
2. Call `opti_forecast`. It is free and does not use a run. When a note asks whether some of the sales come on one day of the month (tuition, dues, a retainer), ask the owner for the day and the amount, and send `monthly_sales`. Never fill it in from the weeks yourself.
3. On MISSING_INPUT ask for the named input. On STALE_INPUT do not stop at the refusal: show the saved Cash board first (`opti_boards` with board `cash`: it shows the saved figures with their date), say the date, then offer to update it by asking for today's bank balance. A balance the owner types goes in as `inputs.cash_position` with `balance_cents` and `as_of` (the day they gave); leave `source` out and Opti records it as manual.
4. For a what-if on the forecast (sales up or down, hiring one person at a monthly cost, paying one supplier earlier or later by whole weeks with its `supplier_ref`, a price change, staff hours, a one-off purchase) call `opti_scenario`; the Home board's what-if sliders call the same tool. When the owner asks to keep a what-if, call `opti_scenario_keep` with the same sliders (and a name if they give one): it saves the what-if as a kept scenario and changes nothing in the plan. For "what would it take" or "how much could sales drop" (a target for the odds below the floor, or for cash in a given week, moved by one lever: sales, a cost cut, price, or delaying one bill) call `opti_goal_seek`. `opti_scenario` saves nothing: its result says `saved` false. Say a what-if is saved only after `opti_scenario_keep` ran and its result says `saved` true with `kept` (the name); if the owner asked to save and you have not called `opti_scenario_keep`, call it before you answer. A cost that starts later ("hire starting next month") takes `hire_start_week` (1 = this week) or, for a calendar start, `hire_start_date` ("next month" = the 1st of next month; Opti uses the first forecast week starting on or after it, never count weeks yourself); always say the start week you used and its `start_week_reason`. Both are free, use the data already sent and store nothing; if no forecast was sent yet, do steps 1 and 2 first.

## Tools

- `opti_forecast`
- `opti_scenario`
- `opti_scenario_keep`
- `opti_goal_seek`
- `opti_boards`

## Presentation

The Cash 13 weeks board (or a table): week, bad case, likely and good case balance (`p10_cents`, `p50_cents`, `p90_cents`, in whole dollars), odds below floor. One line naming the lowest week. End with `Run <run_id>` from the tool result (for a what-if, its sc_ id), and never show a figure without it (guardrails rule 13). Use tables and numbers; keep prose to one line. Name each driver by its `label` (for example "Spread effect (parts vs total)"), never its code (`median_adjustment`). Show the drivers in whole dollars from each driver's `dollars`, with `cash_today_dollars` for cash today and `week13_p50_dollars` for the 13th week: they add up exactly (cash today + every driver = the 13th week), because Opti rounded them together. Never round the cents yourself and never add a balancing line. An unsaved what-if (`saved: false`) shows its `saved_note` line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one). If the error's `message` names another plan or another reason (Opti Pro, a payment that did not go through, a trial that ended), say that message with its `upgrade_url` instead.

Never show this note or a link when Opti sends no `upgrade_url` to someone who is an accountant on any company (see opti-guardrails rule 9): say the error's own `message` in plain words instead.
