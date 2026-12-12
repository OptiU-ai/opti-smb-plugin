---
name: opti-weekly-brief
description: "Gives the one-screen weekly brief. Use on Monday, or when the owner says \"brief me\", \"what's up this week\"."
---

# opti-weekly-brief

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Call `opti_brief` (floor odds vs last week, tripwires hit, check-backs due, the open recommendation), then `opti_status` and `opti_kpis` (this week) if the owner wants more. The brief also shows on the Home board.

## Tools

- `opti_brief`
- `opti_status`
- `opti_forecast`
- `opti_ledger`
- `opti_kpis`

## Presentation

One screen: cash today, 13-week low point (P10/P50/P90), runs left, decisions due, top 3 alerts (Opti Pro; leave the row out when the brief has none), sector KPI tiles. Tables, no paragraphs. Use tables and numbers; keep prose to one line. For a PDF, follow opti-boards: the Home board's `pdf_url` from `opti_board_share`, never a PDF you make yourself.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one).
