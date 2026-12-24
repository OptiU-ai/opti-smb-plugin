---
name: opti-decide-inventory
description: "Plans reorders and stock levels. Use for \"what should I reorder\", \"how much stock\", \"am I overstocked\"."
---

# opti-decide-inventory

Claude thinks. Opti decides. Minimum plan: **Opti** (the basic Reorder, D10); the full stock-mix optimiser needs Opti Pro.

## Steps

1. Call `opti_frame` first (D10 reorder, or D13 stock levels). If its `note` names a board ("how much stock do I have", "am I overstocked" with stock counts on file), open that board with the question as `params.q` and answer from its first card. Otherwise, if it answers `available: false`, Opti cannot run this decision yet: tell the owner so in one line, in the plain words its `note` gives (no decision or release codes), and stop. Do not ask for stock data and do not call `opti_run`.
2. A store connected with Opti Connect: `opti_forecast` with `connected` (`../../references/connectors/opti-connect.md`) already saves each item's weekly units, unit cost and stock count, so do not read or send items for it. Its first note says how many items have a count: ask the owner only about the others, best sellers first, and send those with `item_changes` (step 4). Every other shop: Read SkuSeries (weekly `units`, with each week's `amount_cents`) and, for each item, the stock on hand today (`on_hand_units`), the supplier lead time (`lead_time_weeks` in whole weeks, 0 to 52, or `lead_time_days`: the same fact, send one; 1 week when neither), the smallest order (`min_order_units`, 1 or more: an order is rounded up to a multiple of it) and what a unit costs (`unit_cost_cents`) from Shopify, Square or the owner. Ask only for what is missing: Opti cannot rank an item with no stock count. Send one row per `sku` (add up an item sold on two channels): a repeated sku is refused. Also send a current `cash_position` and weekly sales (`revenue`): the cash the order is capped by comes from the 13-week forecast, and a run without weekly sales is refused.
3. Reorder (D10, Opti): call `opti_run` with decision D10. Weekly demand is the average of the last 8 calendar weeks (a week with no row counts as no sales). It ranks items by weeks of stock left, never reorders an item that sells at or below its cost (it says so), and caps the order at the cash above the owner's floor, choosing the items that keep the most margin within it. Three options: Order nothing this week (`hold`: the margin it loses to empty shelves is counted until an order placed next week would arrive), Opti's plan, and Reorder everything that's low (`reorder_low`). Each ordered row says when the item runs out and when the order arrives (`runs_out_week_start`, `arrives_week_start`, weeks of cover). For when to order and when it arrives, write the row's own words: `order_when` ("Now" for every row to order) and `arrives_when` ("this week", "next week" or "the week of Mon, Dec 21"), never a date worked out from `arrives_week_start`: that is the forecast week's Monday and can be before today. Show the board with `opti_boards` (board `reorder`): spend, items to order, the spendable cash. Items over the cap are listed, never dropped; when the cash cap keeps an item out, the board names the week the cash is lowest. An order that lands after the 13 weeks Opti looks at (a lead time of 13 weeks or more) is shown as not ordered with that reason, never as a cash problem: tell the owner to order it as they usually do. Unset, Opti uses `safety_weeks` 2 and `cover_weeks` 6 (marked ASSUMED). The owner can set `safety_weeks` (an item is low only while its stock lasts fewer weeks than its lead time plus this) and `cover_weeks`; see the plugin's `references/settings.md` (`../../references/settings.md` from this skill's folder).
4. One item changed ("set the Gutters lead time to 14 weeks", "we have 40 on the shelf now", "they now sell in packs of 6"): call `opti_run` with decision D10, no `inputs`, and `item_changes`: `[{"name": "Gutters", "lead_time_weeks": 14}]` with the item's name as the owner says it (any case), or `[{"sku": "gutters", "lead_time_weeks": 14}]`: either works. Fields: `lead_time_weeks` (0 to 52), `on_hand_units` (0 or more), `unit_cost_cents`, `min_order_units` (1 or more). Only those fields of that item change; its sales history and the other items stay, and it is saved as the item data, so later runs use it. One step: never send a lead time as a constraint (Opti ignores it), and never resend the item list for one change (that needs the full history). An item that matches nothing, or a name two items share, is refused with the list of item names: offer those names, or send the sku. The run's first note names what it used ("Used your item changes: Gutters lead time 14 weeks (was 3 days)"): say it in one line. A lead time of 13 weeks or more means the order lands after the 13 weeks Opti looks at: the item is shown as not ordered with that reason, so tell the owner to order it as they usually do. On `opti_adjust`, `changes.item_changes` is a what-if for that run only, not saved. A later item sync (Square, Shopify, a file) wins for the fields it sends; a lead time, minimum order or unit cost it leaves out keeps the owner's value; a stock count is never kept from before.
5. Stock levels (the full stock mix, Opti Pro): the optimiser is not built yet (`opti_frame` says so); say so in one line and offer the Reorder.
6. Commit the order list only after the owner approves; Opti never places an order, the owner does. An option Opti marked not recommended (its `metrics.extra.not_recommended` reason, also in its label) can still be approved: before you commit it, say in one sentence why Opti does not recommend it (it costs more than the cash in the bank today) and ask once if they still want it.

## Tools

- `opti_frame`
- `opti_run`
- `opti_explain`
- `opti_commit`
- `opti_boards`

## Presentation

Reorder table: item, weeks of stock left, order qty, cost, and the total against the spendable cash. Options table: an option's `expected_cost_cents` is the margin lost to empty shelves over 13 weeks, not money spent: head that column "Margin lost" (never "Cost"), and show the cash an order spends from `spend_cents`. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one). If the error's `message` names another plan or another reason (Opti Pro, a payment that did not go through, a trial that ended), say that message with its `upgrade_url` instead.

Never show this note or a link when Opti sends no `upgrade_url` to someone who is an accountant on any company (see opti-guardrails rule 9): say the error's own `message` in plain words instead.
