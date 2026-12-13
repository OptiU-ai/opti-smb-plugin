---
name: opti-decide-team
description: "Plans hiring, hours and overtime from totals. Use for \"should I hire\", \"can I afford another person\", \"cut hours\", \"overtime\"."
---

# opti-decide-team

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Read PayrollSchedule totals only (Gusto map). Never send a named person's pay.
2. Call `opti_frame` (D09 hire or D11 hours) then `opti_run`.
3. Hire (D09): what to send in `constraints`, and what the run does with it.
   - `gross_margin`: the business's own, when its books have one: the Gross margin tile of `opti_kpis` (`gross_margin_pct` is a percent; send it as a share, 48.1 is `0.481`), and name its month. When the tile is below zero (a bad month), leave `gross_margin` out, since Opti refuses a share below 0, and tell the owner in one line that Opti used the sector's figure because the books' margin was negative that month. Not sent, Opti uses the sector's figure and the run's caveat says "sector prior unless sent"; say so in one line.
   - `unmet_demand_pct` when the owner says they turn work away (a share of sales). Opti counts a hire's extra hours only for sales above what today's team already serves: without it the hire adds pay and no sales, and the gross margin changes nothing.
   - `hire_cost_cents` is the one-time cost of hiring (ads, training, equipment) in integer cents, paid once in the first week; 300000 ($3,000) when not sent, and the run does not show it. It is not the hire's pay: never put a weekly or monthly wage in it.
   - The hire's pay has no setting: Opti pays the hire the team's average hourly pay (weekly payroll divided by `current_weekly_hours`) for `hire_hours` a week (35 when not sent). When the owner states a pay ("$4,000 a month"), say in one line that this run uses the team's average pay, not theirs, and never send the pay under another name.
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
