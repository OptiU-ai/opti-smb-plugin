---
name: opti-explain
description: "Explains a run. Use for \"why?\", \"how sure are you?\", \"what would change this?\"."
---

# opti-explain

Claude thinks. Opti decides. Minimum plan: **Essentials**.

## Steps

1. Call `opti_explain` with the run_id from the conversation (or the latest run in `opti_ledger`).

## Tools

- `opti_explain`

## Presentation

Table of drivers, constraints that bind, and what would change the answer, each with its figure from the evidence pack. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Essentials plan: https://smb.optiu.ai/?src=claude&plan=essentials#start" (use the `upgrade_url` from the error if it has one).
