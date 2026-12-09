---
name: opti-decide-cash
description: "Decides pay, defer, borrow, hold or a big purchase. Use for \"should I borrow\", \"can I afford a new van\", \"keep or spend the cash\", \"what is a safe cash floor\"."
---

# opti-decide-cash

Claude thinks. Opti decides. Minimum plan: **Essentials**.

## Steps

1. Call `opti_frame` with the question (D01 cash floor, D02 borrow/hold, D03 big purchase, D00 otherwise).
2. Collect every item in `missing[]` from connectors or the owner.
3. Call `opti_run` (uses 1 run). For "what if" changes use `opti_adjust` (free within 24 h).
4. Call `opti_explain` on the run.
5. Ask the owner to approve one option; only then call `opti_commit` with approver = the owner.

## Tools

- `opti_frame`
- `opti_run`
- `opti_adjust`
- `opti_explain`
- `opti_commit`

## Presentation

A ranked table: option, odds below floor, expected cost, recommended mark. Then the three drivers from the evidence pack and an Approve prompt. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Essentials plan: https://smb.optiu.ai/?src=claude&plan=essentials#start" (use the `upgrade_url` from the error if it has one).
