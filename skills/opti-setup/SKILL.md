---
name: opti-setup
description: "Sets up Opti for a business. Use on first use, when the owner says \"set up Opti\", \"get started\", or when `opti_status` shows no profile."
---

# opti-setup

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Call `opti_status` to see plan and the saved profile (`sector`, `currency`, `cash_floor_cents`, `fiscal_week_start`, `people_count`).
2. Ask only for fields that are empty (null) in `opti_status`: business name, sector family (`sector`, see the plugin's `references/sectors/` folder, `../../references/sectors/` from this skill's folder), `currency`, `cash_floor_cents` (lowest balance the owner is comfortable with), `fiscal_week_start` (week start day), `people_count`. For a field that is already saved, show the saved value as the default to keep ("Cash floor: $25,000, keep it?") instead of asking again. Never say a figure was worked out before a saved value unless a tool result says so.
3. Check which connectors are available (QuickBooks, Xero, Stripe, Square, Shopify, Gusto, Opti Connect, files).
4. Call `opti_profile` with the answers and the sector pack key. Opti gets one sector pack; Opti Pro gets all.
5. Once cash, bills and sales are in (and weekly operating costs: rent, card purchases, supplies, anything paid that is not a bill or payroll; without them cash reads high, so ask for them if no connector has them), offer a first decision so the ledger and Decision Score start on day one: "Want Opti to check which bills can wait? It uses one run." Only on the owner's yes, call `opti_run` with `D05` (When to pay which bills; or the decision the owner names), show Opti's pick, and call `opti_commit` only after the owner approves it. Then say when the first check-back is.
6. Offer the Home board (opti-boards).

## Tools

- `opti_status`
- `opti_profile`
- `opti_run` (first decision, only on the owner's yes)
- `opti_commit` (only after the owner approves)

## Presentation

A short table: business, sector pack, currency, cash floor, connectors found. Then one line offering the Home board. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one).
