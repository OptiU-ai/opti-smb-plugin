# Opti Connect (read-only, A16) -> Opti inputs

Opti Connect is OptiU's own read-only connector (server `opti-connect`, https://connect.smb.optiu.ai/mcp) for open-API systems Claude has no connector for (Clover, Shopmonkey; later Toast, Tekmetric). It never writes and never moves money. To connect a system, `connect_start {system}` gives a link for the owner alone: they approve at the system, press Connect on an Opti page that names their company and account, then open the link Opti emails them in that same browser (nothing is linked before that). Call `connect_read {system, table, from, to}`; tables: sales_day, item_day, labor_day, bill, invoice, bank_line. `bill` and `invoice` rows are already Opti's shape; the other four tables are daily facts or single lines that become Opti inputs as the table below says.

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (`V-` / `C-` + the first 12 hex of the sha256 of the name, lower-cased with single spaces) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| RevenueSeries | connect_read table=sales_day: `net_cents` (sales without tax and tips) added up per week. Weeks start Monday; leave out a first or last week that is not complete | week_start[], amount_cents[] |
| SkuSeries | connect_read table=item_day, one series per `item_ref` | sku |
| SkuSeries | connect_read table=item_day: `net_cents` and `units` added up per week, the same weeks for both | week_start[], amount_cents[], units[] |
| Payable | connect_read table=bill: the rows as they are | every field |
| Receivable | connect_read table=invoice: the rows as they are | every field |
| `operating_costs` (RevenueSeries shape) | connect_read table=bank_line: the lines with `amount_cents` below zero (money out), as positive amounts added up per week of `day`, without bill payments and pay runs (tell them apart by `description`; ask the owner when it is unclear). Weeks start Monday; leave out a first or last week that is not complete | week_start[], amount_cents[] |
| PayrollSchedule | Not in Opti Connect. table=labor_day is hours per day for all staff (`minutes`, `shifts`, sometimes `labor_cents`), not a pay schedule: ask the owner for the pay frequency, the next pay date and the total of one pay run. Never send a day's `labor_cents` as a pay run | frequency, next_date, amount_cents |
| CashPosition | Not in Opti Connect. table=bank_line is single lines (`amount_cents`, money in above zero) with no balance: ask the owner for today's bank balance and its date. Never send one line's amount, or lines added up, as the balance | balance_cents, as_of |

`source` on every row = `opti-connect`.
