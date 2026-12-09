# Stripe -> Opti inputs

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash customer names to `customer_ref` (sha256, first 16 hex). Drop bank/card numbers, tax IDs and any one person's pay before sending (run `scripts/validate_inputs.py`).

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| RevenueSeries | BalanceTransaction(type=charge).amount (already cents) grouped by week of created | week_start[], amount_cents[] |
| RevenueSeries | currency (upper-case) | currency |
| ProductRevenue | InvoiceLineItem.price.product + amount | per-product weekly series |

`source` on every row = `stripe`.
