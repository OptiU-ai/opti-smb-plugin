---
name: opti-file-intake
description: "Reads a CSV, XLSX or PDF export the owner drops in and turns it into Opti inputs. Use when a file is attached or the owner says \"here is my export\", \"I don't use QuickBooks\"."
---

# opti-file-intake

Claude thinks. Opti decides. Minimum plan: **Essentials**.

## Steps

1. Run `python scripts/normalize_csv.py <file>` (CSV; for XLSX save as CSV first; for PDF, read the table and write a CSV).
2. Read the header mapping report; ask the owner only about columns marked unmapped.
3. For daily transactions run `python scripts/weekly_series.py` to get a RevenueSeries.
4. Run `python scripts/validate_inputs.py` on the payload; drop any rejected field and tell the owner which field was dropped (not its value).
5. Pass the clean inputs to the skill that asked for them.

## Tools

- `opti_profile`
- `opti_run`

## Presentation

A table of what was read (type, rows, date range) and a list of what is still missing. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Essentials plan: https://smb.optiu.ai/?src=claude&plan=essentials#start" (use the `upgrade_url` from the error if it has one).
