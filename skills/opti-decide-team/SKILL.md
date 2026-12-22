---
name: opti-decide-team
description: "Plans hiring, hours and overtime from totals. Use for \"should I hire\", \"can I afford another person\", \"cut hours\", \"overtime\"."
---

# opti-decide-team

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Read PayrollSchedule totals only (Gusto map). Never send a named person's pay. For a store connected with Opti Connect, `opti_forecast` with `connected` (`../../references/connectors/opti-connect.md`) saves the hours the whole team worked, and Opti takes the weekly hours from them: ask for `current_weekly_hours` only when `opti_frame` lists it as missing.
2. Call `opti_frame` with the `decision_id` (D09 hire or D11 hours) then `opti_run`.
3. Hire (D09): what to send in `constraints`, and what the run does with it.
   - `gross_margin` only when the owner names one (a share: 48% is `0.48`). Not sent, Opti takes it from the latest month of the business's books (the caveat says "from your books" and the month). With no books, or a month that lost money on the goods, it uses the sector's figure and the caveat says "sector prior unless sent". Say which one in one line.
   - `unmet_demand_pct` when the owner says they turn work away (a share of sales). Opti counts a hire's extra hours only for sales above what today's team already serves: without it the hire adds pay and no sales, and the gross margin changes nothing.
   - `hire_start_date` when the owner names a start ("next month", "in January"): the 1st of that month as YYYY-MM-DD. Never count weeks yourself; say the week from the option's label.
   - `hire_cost_cents` is the one-time cost of hiring (ads, training, equipment) in integer cents, paid once in the week the hire starts; 300000 ($3,000) when not sent. It is not the hire's pay: never put a weekly or monthly wage in it.
   - The hire's pay, when the owner states one: `hire_wage_cents_per_hour` ("$18 an hour" is `1800`) or `hire_monthly_cents` ("$4,000 a month" is `400000`), never both and never under another name. Not sent, Opti pays the hire the team's average hourly pay (weekly payroll divided by `current_weekly_hours`). The hire works `hire_hours` a week (35 when not sent). The run's facts show the hiring cost and the weekly pay it used: say both in one line.
   - Nobody on payroll yet (the first hire): send `payroll` with `amount_cents` 0, the owner's own weekly hours as `current_weekly_hours`, and the hire's pay, which Opti then needs.
   - Someone is leaving: that is not an option but a fact. Send what it changes a week (the sales they take with them out, their pay back in, in total and never by name) as `expected_change_cents_by_week`, with D09 when the question is whether to replace them, else D00. To replace them (D09), also send the share of weekly sales they took as `unmet_demand_pct` (their $1,800 of $9,577 a week is `0.188`), so the replacement wins those sales back: without it the replacement only adds pay and "No hire" always wins.
4. Refuse any request to pick which person to let go or cut.
5. Commit after approval. If the `opti_commit` reply has `replaces`, tell the owner in one line which older plan it replaced (that plan no longer counts and has nothing left to check).

When the owner states a setting (a credit line and its rate, a purchase price, a cost to cut, team hours, a hire cost, how many invoices they can chase), send it in `constraints` under the exact name and unit in the plugin's `references/settings.md` file (`../../references/settings.md` from this skill's folder). Opti ignores a name it does not know and uses its own default, so never guess one.

## Tools

- `opti_frame`
- `opti_run`
- `opti_explain`
- `opti_commit`

## Presentation

Hiring/hours plan table: option, net cost over the 13 weeks (the option's `expected_cost_cents`; below zero is a gain), odds below floor. Opti returns no monthly cost: never add a monthly column or work one out. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one). If the error's `message` names another plan or another reason (Opti Pro, a payment that did not go through, a trial that ended), say that message with its `upgrade_url` instead.

Never show this note or a link when Opti sends no `upgrade_url` to someone who is an accountant on any company (see opti-guardrails rule 9): say the error's own `message` in plain words instead.
