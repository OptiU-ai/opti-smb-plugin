---
name: opti-forecast
description: "Shows 13-week cash with odds. Use when the owner asks \"will I have enough cash\", \"when do I run low\", \"cash forecast\", \"can I make payroll\"."
---

# opti-forecast

Claude thinks. Opti decides. Minimum plan: **Essentials**.

## Steps

1. Gather CashPosition, Receivable[], Payable[], PayrollSchedule (total only) and RevenueSeries from connectors (field maps in the plugin's `references/connectors/` folder, `../../references/connectors/` from this skill's folder) or files.
2. Call `opti_forecast`. It is free and does not use a run.
3. On MISSING_INPUT ask for the named input; on STALE_INPUT ask for a fresh balance.

## Tools

- `opti_forecast`

## Presentation

The Cash 13 weeks board (or a table): week, P10/P50/P90 balance, odds below floor. One line naming the lowest week. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Essentials plan: https://smb.optiu.ai/?src=claude&plan=essentials#start" (use the `upgrade_url` from the error if it has one).
