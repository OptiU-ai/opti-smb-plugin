---
name: opti-weekly-brief
description: "Gives the one-screen weekly brief. Use on Monday, or when the owner says \"brief me\", \"what's up this week\"."
---

# opti-weekly-brief

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Call `opti_brief` (floor odds vs last week, open alerts in its `tripwires` list: call them alerts to the owner, check-backs due, the best sellers with nothing left in `sold_out` (say its `text` before the items that run low; when an item has no count, `on_hand_units` null, ask the owner to look and send the count they give, 0 too, in `item_changes`, or the reorder leaves it out), the items about to run out in `running_low`: say them as urgent, with the day of the stock counts (`counted_on`, to `counted_to` when it is there), and offer the reorder, the open recommendation (when its `changes_nothing` is true, say that it needs no yes and do not offer it for approval), the cash early warning; when `may_be_paid` or `not_in_figures` has a sentence, say it beside the odds, which can be far off for it), then `opti_status` and `opti_kpis` with no `period` if the owner wants more (the latest month with books, the figures the boards show; the answer's `period` names that month, so say it. The books are monthly: asking for this week or an unfinished month returns no margin). Opti also emails it every Monday: to the owner on Opti, to the whole team on Opti Pro; say so if the owner asks where it comes from, and that the unsubscribe link in each email stops it, and never send a brief email yourself. Say that this week's brief was emailed only when `delivered_by_email` is true.

## Tools

- `opti_brief`
- `opti_status`
- `opti_forecast`
- `opti_ledger`
- `opti_kpis`
- `opti_boards`
- `opti_board_share`

## Presentation

One screen: cash today (`opti_kpis`), 13-week low point (`opti_forecast` with no inputs: it is free and reuses the data already sent; `low_point` gives its week and likely cash (`p50_cents`), and its bad and good case (`p10_cents`, `p90_cents`) are in the row of `weeks` with the same `week_start` when that row's `p50_cents` is the low point's; when it is not, the low point is today's balance and has no range; on STALE_INPUT ask for today's cash balance, and never work the low point out yourself), runs left (`opti_status`), decisions due (the brief's `check_backs_due`), top 3 alerts (every alert type on Opti Pro; on Opti only the cash early warning; leave the row out when the brief has none), Money found this month (Opti and Pro: the `money_found_cents` tile of `opti_boards` with board `home`; leave the row out when Home has no such tile), sector KPI tiles (`opti_kpis`). Say bad case, likely and good case, never P10, P50 or P90; money in whole dollars. Tables, no paragraphs. Use tables and numbers; keep prose to one line. For a PDF, follow opti-boards: the Home board's `pdf_url` from `opti_board_share`, never a PDF you make yourself.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one). If the error's `message` names another plan or another reason (Opti Pro, a payment that did not go through, a trial that ended), say that message with its `upgrade_url` instead.

Never show this note or a link when Opti sends no `upgrade_url` to someone who is an accountant on any company (see opti-guardrails rule 9): say the error's own `message` in plain words instead.
