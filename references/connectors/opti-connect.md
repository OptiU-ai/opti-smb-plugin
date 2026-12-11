# Opti Connect (read-only, A16) -> Opti inputs

Opti Connect is OptiU's own read-only connector (server `opti-connect`, https://connect.smb.optiu.ai/mcp) for open-API systems Claude has no connector for (Clover, Shopmonkey; later Toast, Tekmetric). It never writes and never moves money. Call `connect_read {system, table, from, to}`; tables: sales_day, item_day, labor_day, bill, invoice, bank_line. Rows already use §7.2 types.

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (sha256, first 16 hex) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| RevenueSeries | connect_read table=sales_day (sum by week) | week_start[], amount_cents[] |
| SkuSeries | connect_read table=item_day | per-SKU units |
| PayrollSchedule | connect_read table=labor_day (totals only) | amount_cents |
| Payable | connect_read table=bill | id, vendor_ref, amount_cents, due_date |
| Receivable | connect_read table=invoice | id, customer_ref, amount_cents, due_date |
| CashPosition | connect_read table=bank_line (latest running balance) | balance_cents, as_of |

`source` on every row = `opti-connect`.
