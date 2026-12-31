# Files: CSV / XLSX / PDF fallback -> Opti inputs

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (`V-` / `C-` + the first 12 hex of the sha256 of the name, lower-cased with single spaces) as the stable key, one key per vendor across every file: when a name matches a saved one or one in another file, ignoring case, punctuation and endings like Inc, Co, LLC, Ltd, Corp, use the saved name exactly (so "Golden Mill Flour Co" after "Golden Mill Flour Co." keeps one key and a bill sent twice is caught), and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| any | opti-file-intake step 1 (map the columns) | typed rows + header mapping report |
| RevenueSeries | opti-file-intake step 3 (weekly totals of Net Sales before tax and tips, weeks start Monday, full weeks only: leave out a part first or last week). From a bank export only customer sales deposits, never transfers between own accounts, loans or payments on invoices already sent as receivables | weekly series |
| `payroll` | A payroll file, or the bank export's pay-run lines (Gusto, ADP, Paychex, "PAYROLL"): the latest run's total, the days between runs, the next payday. None in any file: ask the owner once for the total of one pay run, how often, and the next payday. Never in `operating_costs` | frequency, next_date, amount_cents |
| Receivable (contractors) | A retainage column (the part the client holds until the work is accepted, part of the invoice amount) and its release-date column: send `retainage_cents` with `retainage_release_date`, both or neither | retainage_cents, retainage_release_date |
| Payable, Receivable | Open rows only: leave out what the file shows as paid, void or closed, and send a part-paid row's open balance (Opti has no "paid" mark: a paid row sent counts as still owed) | amount_cents |
| Payable | A vendor credit or refund is not a bill: take it off that vendor's open bill, or leave it out, and tell the owner | amount_cents (never negative) |
| Receivable | A customer's credit memo, overpayment or unapplied payment is not an invoice: take it off that customer's open invoice, or leave it out, and tell the owner | amount_cents (never negative) |
| any | opti-file-intake step 4 (leave out bank numbers, tax IDs, one person's pay) | PII check before sending |

`source` = `files` on every kind (required on each receivable and each payable; accepted on the others; on `cash_position` a missing `source` is recorded as `manual`, a balance the owner typed, so send `files` for a balance read from a file). Opti refuses any other field it does not know (`INVALID_INPUT`).

## Opti input shapes

The `inputs` object of `opti_forecast` / `opti_run`. Use these keys exactly (for example `payroll`, never `payroll_schedule`); any other key or field is refused. Send only the kinds that changed: Opti reuses the other kinds saved earlier and names them in the result `notes`. When the owner has none of a list kind right now (a shop that invoices nobody, no open bills), send that kind as an empty list `[]`: Opti reads it as "none now", and a kind left out reads as not sent yet.

Each receivable and each payable needs an `id`, unique within its list (Opti refuses a blank or repeated one). Bill numbers come from vendors and can repeat across vendors, so build a payable `id` as `<vendor_ref>-<number>`. Send one row per open invoice or bill: an invoice on several partial-payment lines is one row with the open total.

A long report by day goes in as one run a store inside `sales_day`, not as a row a day: `{site, source, from_day, to_day, net_cents: [], tax_cents: [], net_total_cents}`, one amount for each calendar day from `from_day` to `to_day`, oldest first, 0 for a closed day. `net_total_cents` is the report's own total of net sales: Opti checks the days against it. Leave `day`, `total_cents` and `gross_cents` out of a run. Send the last 15 months or more (up to 2 years): from 15 months on, Opti follows the business's own season.

Whole lists: `trial_balance`, `bank_line`, `processor_fee`, `channel_day`, `payout` and `bill_history` do not take `add_to_saved`. A new month or one corrected line goes in with the whole list, old rows and new ones. A `bank_line` keeps the bank's own text in `description`: Opti tells card deposits and pay runs by it.

Counts: `units` and `on_hand_units` are whole numbers, 0 or more. A stock count below zero goes in as 0. An item sold by weight goes in a smaller unit (ounces for pounds), with its unit cost for that same unit. A refund comes off the units of its day, 0 when more came back than was sold. `refunds_cents` and `returns_cents` are what was given back, as positive amounts. A `channel_day`'s `gross_cents` leaves the sales tax out; when the file has no ad spend or no cost of goods, leave `ad_spend_cents` or `cogs_cents` out, never 0.

A `trial_balance` line's `period` is the period its amount covers, written `2026-11` for a month (best), `2026-Q4` for a quarter, `2026` for a year or `2026-W49` for a week. Opti refuses any other shape (`Nov 2026`, a half year, a full date).

| Key | Shape | Required fields | Optional fields | `source` |
|---|---|---|---|---|
| `cash_position` | one object | `as_of`, `balance_cents` | `currency`, `source` | optional |
| `receivables` | list | `id`, `customer_ref`, `amount_cents`, `due_date`, `issued_date`, `source` | `currency`, `name`, `job_ref` (the job a progress bill is for), `retainage_cents` and `retainage_release_date` (contractors: the part the client holds back and the day it is released, both or neither) | required |
| `payables` | list | `id`, `vendor_ref`, `amount_cents`, `due_date`, `source` | `currency`, `name`, `terms`, `late_fee_cents`, `discount_cents`, `copy_of_paid` (set by Opti, do not send it), `not_duplicate` (only after the owner confirmed a held bill is real), `in_usual_bills` (false for a rent, a tax, insurance, a loan or equipment: it then comes on top of the usual bill payments; true for a usual supplier's bill), `job_ref` (the job a bill's materials are for) | required |
| `bill_payments` | one object | `week_start`, `amount_cents` | `currency`, `channel`, `source` | optional |
| `payroll` | one object | `frequency`, `next_date`, `amount_cents` | `currency`, `source` | optional |
| `revenue` | one object | `week_start`, `amount_cents` | `currency`, `channel`, `source`, `includes_invoiced` (true when these sales hold invoiced work too, as the income of a profit and loss does: the open invoices are then not counted on top; false when they leave it out) | optional |
| `products` | list | `product_ref`, `week_start`, `amount_cents` | `currency`, `channel`, `category`, `cost_cents`, `source` | optional |
| `skus` | list | `sku`, `week_start`, `amount_cents` | `currency`, `channel`, `units`, `source`, `name`, `on_hand_units`, `lead_time_days` or `lead_time_weeks` (the same fact; send one), `min_order_units`, `unit_cost_cents`, `new_stores` and `some_on_hand_units` (leave both out: Opti fills them from the registers it reads) | optional |
| `channels` | list | `channel`, `week_start`, `amount_cents` | `currency`, `source` | optional |
| `trial_balance` | list | `account`, `type`, `amount_cents`, `period` | `currency`, `scenario`, `source` | optional |
| `daily_revenue` | one object | `day`, `amount_cents` | `currency`, `source` | optional |
| `operating_costs` | one object | `week_start`, `amount_cents` | `currency`, `channel`, `source` | optional |
| `sales_hour` | list | `day`, `hour`, `net_cents`, `source` | `currency`, `transactions`, `site` (the store, when there is more than one) | required |
| `item_cost` | list | `item_ref`, `effective_from`, `unit_cost_cents`, `source` | `currency` | required |
| `waste_day` | list | `day`, `category`, `cost_cents`, `source` | `currency` | required |
| `membership_day` | list | `day`, `active`, `mrr_cents`, `source` | `currency`, `joined`, `cancelled` | required |
| `weather_day` | list | `day`, `rain_mm`, `temp_max_c`, `source` |  | required |
| `job_cost` | list | `job_ref`, `job_type`, `day`, `invoiced_cents`, `materials_cents`, `labor_cents`, `source` | `currency`, `other_cents`, `quote_ref` (the won quote the job came from) | required |
| `quote` | list | `quote_ref`, `customer_ref`, `job_type`, `sent_date`, `amount_cents`, `status`, `source` | `currency`, `decided_date` | required |
| `weather_forecast` | list | `day`, `rain_mm`, `temp_max_c`, `source` |  | required |
| `calendar_event` | list | `day`, `kind`, `label`, `source` | `effect_pct` | required |
| `channel_day` | list | `day`, `channel`, `orders`, `gross_cents`, `source` | `currency`, `returns_cents`, `fees_cents`, `ad_spend_cents`, `cogs_cents` | required |
| `payout` | list | `payout_ref`, `channel`, `period_start`, `period_end`, `gross_cents`, `net_cents`, `expected_date`, `status` (paid, scheduled, held), `source` | `currency`, `returns_cents`, `fees_cents` | required |
| `processor_fee` | list | `month` (YYYY-MM), `processor`, `card_volume_cents`, `fees_cents`, `source` | `currency` | required |
| `bill_history` | list | `id`, `vendor_ref`, `amount_cents`, `due_date`, `source` (the same fields as payables: every bill on file, paid ones too; the forecast reads only payables) | `currency`, `name`, `terms`, `late_fee_cents`, `discount_cents`, `copy_of_paid` (set by Opti, do not send it), `not_duplicate`, `in_usual_bills`, `job_ref` | required |
| `supplier_quote` | list | `quote_ref`, `quoted_cents`, `quoted_by`, `quoted_on` | `vendor_ref` (the quote is for a whole bill) or `item_ref` (per unit): send one of them; `currency`, `source` | optional |
| `monthly_sales` | list | `day`, `amount_cents` | `name`, `source` | optional |
| `tax_plan` | one object | `sales_tax_rate` | `cadence` (monthly or quarterly), `due_day`, `payroll_taxes` (in_run, or extra when they leave the bank on top of the run), `payroll_tax_rate`, `taxable_share`, `sales_include_tax` (true when the sales sent are bank deposits, which hold the tax; false when they are before tax), `source` | optional |
| `labor_day` | list | `day`, `minutes`, `shifts`, `source` | `currency`, `labor_cents`, `site` (the location, when the business has more than one), `job_ref` (the job the hours were for) | required |
| `sales_day` | list | `day`, `source` (or a run of days, above the table) | `currency`, `net_cents`, `tax_cents` (leave it out when the report has no tax; 0 says none was collected), `total_cents`, `tax_rate`, `gross_cents` (the old POS column, read as the total only when no net is sent), `tips_cents`, `refunds_cents`, `transactions`, `site` (the location, when the business has more than one) | required |
| `bank_line` | list | `day`, `amount_cents`, `source` | `currency`, `description` | required |
| `capacity` | one object | `per_hour` | `unit`, `source` | optional |
| `item_day` | list | `day`, `item_ref`, `units`, `net_cents`, `source` | `currency`, `name` | required |
| `capacity_day` | list | `day`, `unit` (crew-days, billable hours, orders), `available`, `booked`, `source` | `currency` | required |

Send `monthly_sales` only when the owner says a part of the sales comes on one day of the month (tuition, dues, a retainer): one row for each amount, `day` 1 to 31 is the day it is in the bank by, `amount_cents` is all customers together. The money stays in the weekly sales too: Opti takes it out of them.

Sales in three parts (A-SMB-23): a `sales_day` row is net sales, sales tax and the total (net + tax). With no `revenue` sent or saved, the forecast adds the days' net sales up per week; with `revenue` saved, the full weeks of days after its newest week are added to it, and the ones before its oldest week when the two agree on the weeks they share. Send either `net_cents` + `tax_cents`, or `total_cents` + `tax_cents`, or `total_cents` + `tax_rate` (a share such as `0.0825`; Opti splits the total: tax = total x rate / (1 + rate), to the cent). Send all three and they must tie. Opti stores net and tax and derives the total, so never send `gross_cents`. A POS export's Net Sales is `net_cents`, its Tax is `tax_cents`, its Total Sales (net + tax, never Gross Sales or Total Collected, which also hold tips and refunds) is `total_cents`. Cash comes in at the total on the sale day, margins and decisions use net, and the tax goes out on its due date.

Units: every `*_cents` field is integer cents (`123456` = $1,234.56), never dollars. Series fields are lists of the same length, one entry per week (`week_start`) or day (`day`), oldest first; `cost_cents` and `units` follow the same weeks. Send every week from the first to the last, with `0` for a week with nothing in it (the weeks between two monthly rents, for example): a series whose dates are never 7 days apart is refused as not weekly. Dates are ISO `YYYY-MM-DD`; `week_start` is the first day of each week, so the weekly totals from opti-file-intake step 3 are a `revenue` object as is.

Lines by day: `revenue`, `operating_costs` and `bill_payments` also take a file's own lines, `{day: [], amount_cents: [], from_day, to_day}` in place of `week_start`. One entry per line (a day can repeat), `from_day` and `to_day` are the first and last day the file covers, and Opti adds up the full weeks and leaves out the part ones (a file with nothing at the weekend may stop on the Friday). Money out is a positive amount, whatever sign the file shows: Opti refuses lines or weekly totals with both signs. Lines of all accounts and cards go in one call, without transfers between the owner's own accounts and without the payments of a card whose own lines are sent. One total a month is refused by day: send that total x 12 / 52 for every week of the month. Use it for every file that has a date on each line, so no total is added up by hand. `currency` is an ISO code like `USD` (default `USD`). `payroll.frequency` is one of `weekly`, `biweekly`, `semimonthly`, `monthly`; `payroll.amount_cents` is the total of one pay run, never one person's pay; `next_date` is the next pay date. `payables.terms` is text like `net30`. `operating_costs` is the weekly money spent that is not a bill in `payables` and not `payroll` (rent, utilities, card purchases, supplies, subscriptions; not sales tax payments when the sales are sent before tax), in the same shape as `revenue`; send it whenever the books or the bank show it, or the forecast leaves those costs out. `trial_balance.type` is one of `asset`, `liability`, `equity`, `income`, `expense`; `scenario` is `actual` (default) or `plan`; `period` is like `2026-11`.
