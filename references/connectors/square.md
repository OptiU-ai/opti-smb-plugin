# Square -> Opti inputs

Money: Square amounts are already integer cents (`amount` 1234 = $12.34): send them as they are, never times 100, with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (`V-` / `C-` + the first 12 hex of the sha256 of the name, lower-cased with single spaces) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| RevenueSeries | Payments.amount_money.amount (already cents) added up per week of `created_at`. Weeks start Monday; leave out a first or last week that is not complete | week_start[], amount_cents[] |
| ProductRevenue | Orders.line_items, one series per `catalog_object_id` | product_ref |
| ProductRevenue | Orders.line_items `gross_sales_money.amount` (already cents) added up per week, the same weeks as the sales | week_start[], amount_cents[] |
| SkuSeries | Orders.line_items, one series per `catalog_object_id` | sku |
| SkuSeries | Orders.line_items `gross_sales_money.amount` (already cents) and `quantity` (text in Square: send whole numbers) added up per week, the same weeks for both | week_start[], amount_cents[], units[] |
| SkuSeries | Inventory counts (InventoryCount.quantity, state IN_STOCK), one value per `catalog_object_id`, for reorder (D10) | on_hand_units |
| `operating_costs` (RevenueSeries shape) | Not in Square: it holds sales, not spending. Ask the owner for bank and card money out by week, without bill payments and pay runs (rent, utilities, card purchases, supplies), from the accounting connector's guide or a bank export (opti-file-intake). Square's own fees (Payments.processing_fee[].amount_money.amount, already cents) are money out too: add them up per week, the same weeks as the sales, and add them in. Without running costs the forecast leaves them out and cash reads high | week_start[], amount_cents[] |

Unit cost, supplier lead time and minimum order are not in these reads: ask the owner for `unit_cost_cents`, `lead_time_weeks` and `min_order_units` (reorder, D10), never guess them.

`source` on every row = `square`.
