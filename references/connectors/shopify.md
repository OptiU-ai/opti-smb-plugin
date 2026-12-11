# Shopify -> Opti inputs

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (sha256, first 16 hex) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| RevenueSeries | Orders.total_price by week (x100) | amount_cents[] |
| ProductRevenue | line_items.product_id + price*quantity | per-product series |
| SkuSeries | line_items.sku quantity by week; InventoryLevel.available | per-SKU units, on hand |

`source` on every row = `shopify`.
