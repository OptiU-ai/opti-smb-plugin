# Opti Connect (read-only, A16) -> Opti inputs

Opti Connect is OptiU's own read-only connector (server `opti-connect`, https://connect.smb.optiu.ai/mcp) for open-API systems Claude has no connector for (Clover, Shopmonkey; later Toast, Tekmetric). It never writes and never moves money. To connect a system, `connect_start {system}` gives a link for the owner alone: they approve at the system, press Connect on an Opti page that names their company and account, then open the link Opti emails them in that same browser (nothing is linked before that). The link is for the owner alone: never suggest sending it to someone else. Call `connect_read {system, table, from, to}`; tables: sales_day, item_day, labor_day, bill, invoice, bank_line. `bill` and `invoice` rows are already Opti's shape; the other four tables are daily facts or single lines that become Opti inputs as the table below says.

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (`V-` / `C-` + the first 12 hex of the sha256 of the name, lower-cased with single spaces) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| RevenueSeries | connect_read table=sales_day: `net_cents` (sales without tax and tips) added up per week; each row also carries `tax_cents`, and the total is net + tax (derived, never stored). Weeks start Monday; leave out a first or last week that is not complete | week_start[], amount_cents[] |
| SkuSeries | connect_read table=item_day, one series per `item_ref` | sku |
| SkuSeries | connect_read table=item_day: `net_cents` and `units` added up per week, the same weeks for both | week_start[], amount_cents[], units[] |
| Payable | connect_read table=bill: the rows as they are | every field |
| `bill_payments` (RevenueSeries shape) | connect_read table=bank_line: only the bill payment lines (tell them apart by `description`), as positive amounts added up per week of `day`, at least the last 8 full weeks. Weeks start Monday. Bills that have not arrived yet are counted from it | week_start[], amount_cents[] |
| Receivable | connect_read table=invoice: the rows as they are (a contractor's `retainage_cents` and `retainage_release_date` go together, both or neither) | every field |
| SalesHour | connect_read table=sales_hour: `net_cents` and `transactions` for each `day` and `hour`, the rows as they are (Clover gives them; Toast and Square give them when the owner shares the hourly report) | every field |
| ItemCost | connect_read table=item_cost: the unit cost of an item from `effective_from` on (`unit_cost_cents`), the rows as they are | every field |
| WasteDay | connect_read table=waste_day: `cost_cents` thrown away per `category` and `day`, at cost, the rows as they are | every field |
| MembershipDay | connect_read table=membership_day: `active`, `joined`, `cancelled` and `mrr_cents` per `day`; counts only, never a member | every field |
| WeatherDay | connect_read table=weather_day: `rain_mm` and `temp_max_c` per `day`, the rows as they are | every field |
| WeatherForecastDay | connect_read table=weather_forecast: the coming days' `rain_mm` and `temp_max_c` (National Weather Service), one row per local day | every field |
| CalendarEvent | connect_read table=calendar_event: a coming local event or school day (`day`, `kind`, `label`, optional `effect_pct`), no attendees or notes | every field |
| ProcessorFee | connect_read table=processor_fee: one row per month of the card processor's statement (`card_volume_cents`, `fees_cents`), the rows as they are; never a card number | every field |
| CapacityDay | connect_read table=capacity_day: per `day` the `unit` (crew-days, billable hours, orders a day), `available` and `booked`, counts only, from a scheduler | every field |
| ChannelDay | connect_read table=channel_day: per `day` and `channel` the `orders`, `gross_cents`, `returns_cents`, `fees_cents`, `ad_spend_cents` and `cogs_cents`. No connected system returns it yet: Shopify comes through Claude's own connector (`shopify.md`) and marketplaces by CSV (`marketplaces.md`) | every field |
| Payout | connect_read table=payout: per settlement the `period_start`, `period_end`, `gross_cents`, `returns_cents`, `fees_cents`, `net_cents`, `expected_date` and `status` (paid, scheduled, held). Same sources as the daily channel table | every field |
| Payable (`bill_history`) | connect_read table=bill: every bill, paid ones included, the rows as they are (open bills also go as payables) | every field |
| SupplierQuote, TaxPlan | Not in Opti Connect: the owner types them (a price another supplier quoted; the sales-tax rate, how often it is paid and the due day) | every field |
| JobCost | connect_read table=job_cost: per job `invoiced_cents`, `materials_cents`, `labor_cents`, `other_cents`, no customer name | every field |
| CapacityDay | connect_read table=capacity_day: per `day` the `available` and `booked` counts in the business's own `unit` (crew-days, billable hours, orders), the rows as they are; `booked` is never above `available`, counts only | every field |
| QuoteRow | connect_read table=quote: per quote `amount_cents`, `status` (open, won, lost), hashed `customer_ref` | every field |
| `operating_costs` (RevenueSeries shape) | connect_read table=bank_line: the lines with `amount_cents` below zero (money out), as positive amounts added up per week of `day`, without bill payments and pay runs, and without sales tax payments (the sales are sent before tax) (tell them apart by `description`; ask the owner when it is unclear). Weeks start Monday; leave out a first or last week that is not complete | week_start[], amount_cents[] |
| PayrollSchedule | Not in Opti Connect. table=labor_day is hours per day for all staff (`minutes`, `shifts`, sometimes `labor_cents`), not a pay schedule: ask the owner for the pay frequency, the next pay date and the total of one pay run. Never send a day's `labor_cents` as a pay run | frequency, next_date, amount_cents |
| CashPosition | Not in Opti Connect. table=bank_line is single lines (`amount_cents`, money in above zero) with no balance: ask the owner for today's bank balance and its date. Never send one line's amount, or lines added up, as the balance | balance_cents, as_of |

`source` on every row = `opti-connect`.
