# Shopify -> Opti inputs

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash customer names to `customer_ref` (sha256, first 16 hex). Drop bank/card numbers, tax IDs and any one person's pay before sending (run `scripts/validate_inputs.py`).

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| RevenueSeries | Orders.total_price by week (x100) | amount_cents[] |
| ProductRevenue | line_items.product_id + price*quantity | per-product series |
| SkuSeries | line_items.sku quantity by week; InventoryLevel.available | per-SKU units, on hand |

`source` on every row = `shopify`.
