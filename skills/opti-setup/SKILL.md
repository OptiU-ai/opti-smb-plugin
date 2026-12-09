---
name: opti-setup
description: "Sets up Opti for a business. Use on first use, when the owner says \"set up Opti\", \"get started\", or when `opti_status` shows no profile."
---

# opti-setup

Claude thinks. Opti decides. Minimum plan: **Essentials**.

## Steps

1. Call `opti_status` to see plan and any existing profile.
2. Ask only for what is missing: business name, sector family (see references/sectors/), currency, cash floor (lowest balance the owner is comfortable with), week start day, people count.
3. Check which connectors are available (QuickBooks, Xero, Stripe, Square, Shopify, Gusto, Opti Connect, files).
4. Call `opti_profile` with the answers and the sector pack key. Essentials and Growth get one sector pack; Pro gets all.
5. Offer the Home board (opti-boards).

## Tools

- `opti_status`
- `opti_profile`

## Presentation

A short table: business, sector pack, currency, cash floor, connectors found. Then one line offering the Home board. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Essentials plan: https://smb.optiu.ai/?src=claude&plan=essentials#start" (use the `upgrade_url` from the error if it has one).
