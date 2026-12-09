---
name: opti-decide-team
description: "Plans hiring, hours and overtime from totals. Use for \"should I hire\", \"can I afford another person\", \"cut hours\", \"overtime\"."
---

# opti-decide-team

Claude thinks. Opti decides. Minimum plan: **Growth**.

## Steps

1. Read PayrollSchedule totals only (Gusto map). Never send a named person's pay.
2. Call `opti_frame` (D09 hire or D11 hours) then `opti_run`.
3. Refuse any request to pick which person to let go or cut.
4. Commit after approval.

## Tools

- `opti_frame`
- `opti_run`
- `opti_explain`
- `opti_commit`

## Presentation

Hiring/hours plan table: option, monthly cost, odds below floor. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Growth plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one).
