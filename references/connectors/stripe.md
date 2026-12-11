# Stripe -> Opti inputs

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (sha256, first 16 hex) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| RevenueSeries | BalanceTransaction(type=charge).amount (already cents) grouped by week of created | week_start[], amount_cents[] |
| RevenueSeries | currency (upper-case) | currency |
| ProductRevenue | InvoiceLineItem.price.product + amount | per-product weekly series |

`source` on every row = `stripe`.
