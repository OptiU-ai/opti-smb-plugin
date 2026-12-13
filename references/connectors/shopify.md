# Shopify -> Opti inputs

Money: Shopify amounts are dollars as text (`"199.65"`): convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (`V-` / `C-` + the first 12 hex of the sha256 of the name, lower-cased with single spaces) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| RevenueSeries | Orders.total_price (x100) added up per week of `created_at`. Weeks start Monday; leave out a first or last week that is not complete | week_start[], amount_cents[] |
| ProductRevenue | line_items, one series per `product_id` (as text) | product_ref |
| ProductRevenue | line_items `price` x `quantity` (x100) added up per week, the same weeks as the sales | week_start[], amount_cents[] |
| SkuSeries | line_items, one series per `sku` | sku |
| SkuSeries | line_items `price` x `quantity` (x100) and `quantity` added up per week, the same weeks for both | week_start[], amount_cents[], units[] |
| SkuSeries | InventoryLevel.available (units on hand now) and InventoryItem.cost (x100), one value per `sku`, for reorder (D10) | on_hand_units, unit_cost_cents |
| `operating_costs` (RevenueSeries shape) | Not in Shopify: it holds sales, not spending. Ask the owner for bank and card money out by week, without bill payments and pay runs (rent, utilities, card purchases, supplies), from the accounting connector's guide or a bank export (opti-file-intake). Without running costs the forecast leaves them out and cash reads high | week_start[], amount_cents[] |

Shopify has no supplier lead time or minimum order: ask the owner for `lead_time_weeks` and `min_order_units` (reorder, D10), never guess them.

`source` on every row = `shopify`.
