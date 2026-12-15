# Stripe -> Opti inputs

Money: Stripe amounts are already integer cents (`amount` 1234 = $12.34): send them as they are, never times 100, with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (`V-` / `C-` + the first 12 hex of the sha256 of the name, lower-cased with single spaces) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| RevenueSeries | BalanceTransaction(type=charge).amount (already cents) added up per week of `created`; when the charges carry sales tax (Stripe Tax: the invoice's `total_tax_amounts`), the charge is the total: send `total_cents` with `tax_cents` (or `tax_rate`) in `sales_day`, and the net (total less tax) is what the weekly series adds up. Weeks start Monday; leave out a first or last week that is not complete | week_start[], amount_cents[] |
| RevenueSeries | currency (upper-case) | currency |
| ProductRevenue | InvoiceLineItem, one series per `price.product` | product_ref |
| ProductRevenue | InvoiceLineItem `amount` (already cents) added up per week of the invoice's `created`, the same weeks as the sales | week_start[], amount_cents[] |
| `operating_costs` (RevenueSeries shape) | Not in Stripe: it holds sales, not spending. Ask the owner for bank and card money out by week, without bill payments and pay runs (rent, utilities, card purchases, supplies), from the accounting connector's guide or a bank export (opti-file-intake). Stripe's own fees (BalanceTransaction.fee, already cents) are money out too: add them up per week, the same weeks as the sales, and add them in. Without running costs the forecast leaves them out and cash reads high | week_start[], amount_cents[] |
| `processor_fee` | BalanceTransaction(type=charge): `amount` (already cents) added up per calendar month of `created` is `card_volume_cents`; `fee` (already cents) added up the same month is `fees_cents`. Leave out a month that is not complete. The processor is `stripe`. Read with the owner's own Stripe sign-in; Opti never holds it (A-SMB-2) | month, processor, card_volume_cents, fees_cents |

`source` on every row = `stripe`.
