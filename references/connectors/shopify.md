# Shopify -> Opti inputs

Money: Shopify amounts are dollars as text (`"199.65"`): convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (`V-` / `C-` + the first 12 hex of the sha256 of the name, lower-cased with single spaces) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| RevenueSeries | Orders.current_subtotal_price (x100: after discounts and refunds, before tax and shipping; never `total_price`, which holds the tax and stays the same after a refund) added up per week of `created_at`. Weeks start Monday; leave out a first or last week that is not complete | week_start[], amount_cents[] |
| ProductRevenue | line_items, one series per `product_id` (as text) | product_ref |
| ProductRevenue | line_items `price` x `quantity` (x100) added up per week, the same weeks as the sales | week_start[], amount_cents[] |
| SkuSeries | line_items, one series per `sku` | sku |
| SkuSeries | line_items `price` x `quantity` (x100) and `quantity` (less what was refunded) added up per week, the same weeks for both | week_start[], amount_cents[], units[] |
| SkuSeries | InventoryLevel.available (units on hand now; send 0 when Shopify shows a count below zero) and InventoryItem.cost (x100), one value per `sku`, for reorder (D10) | on_hand_units, unit_cost_cents |
| `operating_costs` (RevenueSeries shape) | Not in Shopify: it holds sales, not spending. Ask the owner for bank and card money out by week, without bill payments and pay runs, and without sales tax payments (the sales are sent before tax) (rent, utilities, card purchases, supplies), from the accounting connector's guide or a bank export (opti-file-intake). Without running costs the forecast leaves them out and cash reads high | week_start[], amount_cents[] |

| `channel_day` | Orders created per local day, for the channel `own_site`: `orders` = the count; `gross_cents` = `total_price` less `total_tax` (x100) added up: the tax is not the shop's money; `returns_cents` = refunds created that day (`refund.transactions.amount` x100, less the tax given back, `refund_line_items.total_tax`), as a positive amount; `fees_cents` = Shopify Payments transaction fees (`fee` x100) for that day; `cogs_cents` = `InventoryItem.cost` (x100) x quantity shipped, net of restocked returns. `ad_spend_cents` is not in Shopify: ask the owner for the ad accounts' spend per day, or send `ad_spend_cents: null` for those days: Opti then shows that channel's margin as "Before ads: ad spend not given" and never drafts an ad cut for it. Leave out a day that is not complete. Read with the owner's own Shopify sign-in; Opti Connect never holds it (A-SMB-2) | day, channel, orders, gross_cents, returns_cents, fees_cents, cogs_cents |
| `payout` | Shopify Payments payouts: `gross` less `adjustments` is the payout's sales and refunds, `fees` its fees, `net` (all x100) the amount; `issued_at` the expected date; `status` paid, in_transit or scheduled maps to paid or scheduled (a payout `failed` or on hold is held). The period is the first to the last order day the payout covers | payout_ref, channel, period_start, period_end, gross_cents, returns_cents, fees_cents, net_cents, expected_date, status |

Shopify has no supplier lead time or minimum order: ask the owner for `lead_time_weeks` and `min_order_units` (reorder, D10), never guess them.

`source` on every row = `shopify`.
