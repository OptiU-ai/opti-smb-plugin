# Square -> Opti inputs

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash customer names to `customer_ref` (sha256, first 16 hex). Drop bank/card numbers, tax IDs and any one person's pay before sending (run `scripts/validate_inputs.py`).

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| RevenueSeries | Payments.amount_money.amount (cents) by week | amount_cents[] |
| ProductRevenue | Orders.line_items.catalog_object_id + gross_sales_money | per-product series |
| SkuSeries | Orders.line_items.quantity by catalog item by week | per-SKU units |

`source` on every row = `square`.
