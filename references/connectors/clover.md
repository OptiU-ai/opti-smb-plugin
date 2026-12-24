# Clover (dashboard exports) -> Opti inputs

For a Clover shop whose Opti Connect link is not available, or an owner who would rather send files. When Opti Connect works, use it instead (`opti-connect.md`), never both for the same days. The owner exports from the Clover dashboard: Reports > Sales report, pick the dates (the last 15 months or more, one year at a time, so two files), View by Daily sales, then Options > Export.

Clover does not publish the column headers of its export files. Match each column to the figure names below as Clover's report shows them; when a column is not plainly one of them, show the owner its header and ask, never guess.

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. These reports carry no bill and no invoice; for the ones read from another system beside them, hash vendor and customer names to `vendor_ref` / `customer_ref` (`V-` / `C-` + the first 12 hex of the sha256 of the name, lower-cased with single spaces) as that system's guide says. Drop card numbers, customer names and any employee's sales, tips or pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| `sales_day` | Sales report by day: Net sales as `net_cents` (Clover's Net sales is after discounts and refunds, without tips, taxes, service charges or non-revenue sales) and Taxes as `tax_cents`. Never Gross sales (before refunds) and never Amount collected (it carries tips, gift cards and taxes). One row per store per day; leave out today, it is not finished | day, net_cents, tax_cents, site, source |
| RevenueSeries | Only when the owner sends weekly totals instead of days: Net sales added up per week. Weeks start Monday; leave out a first or last week that is not complete. Never send it for days already sent as `sales_day` | week_start[], amount_cents[] |
| ProductRevenue | Item sales report, one series per item | product_ref |
| ProductRevenue | Item sales report: the item's net sales. The report gives one total per item for its dates, so it takes one report per full week, the same weeks as the sales; never put a month's total on one week, the price gain would read four times too high | week_start[], amount_cents[] |
| SkuSeries | Item sales report, one series per item | sku |
| SkuSeries | Item sales report: the item's net sales and quantity sold, one report per full week, the same weeks for both | week_start[], amount_cents[], units[] |
| `operating_costs` (RevenueSeries shape) | Not in Clover: it holds sales, not spending. Ask the owner for bank and card money out by week, without bill payments and pay runs, and without sales tax payments (the sales are sent before tax) (rent, utilities, card purchases, supplies), from the accounting connector's guide or a bank export (opti-file-intake). Without running costs the forecast leaves them out and cash reads high | week_start[], amount_cents[] |
| `processor_fee` | Not in the Sales report: ask the owner for the monthly card processing statement. The card sales it settled are `card_volume_cents`, the fees it kept are `fees_cents`, one row per month; leave out a month that is not complete. The processor is `clover` | month, processor, card_volume_cents, fees_cents |

More than one store: get one Sales report per store and send that store's name as `site` on each of its rows, spelled the same way every time. Clover can also show all locations added together: never send that report next to the stores' own reports, the sales would count twice. If the owner only has the combined report, send it without `site` and say the stores cannot be told apart. The `sites` board shows the stores side by side.

The whole report: send every day of the last 15 months or more (up to 2 years), not the last weeks only. From 15 months on, Opti follows the shop's own season; one year is a few weeks short of it. A long report goes in as one run a store inside `sales_day`: `{site, source, from_day, to_day, net_cents: [], tax_cents: [], net_total_cents}`, one amount for each calendar day, 0 for a closed day (never leave a closed day or a closed season out), `net_total_cents` the report's own Total. When Clover exports only a few months at a time, take several files and send a run for each.

The days can also stand across the top, one column a day, with Net sales as a row: read it the same way.

A report with one total for the whole period has no days in it: never spread that total over weeks, it hides the season and every busy day. Ask for the same report by day. Until it comes, use the Clover deposits in the bank lines of QuickBooks or Xero, day by day, and say that they are deposits: they land a day or more after the sale, and they hold the sales tax, so send no `tax_plan` with them and keep the sales tax payments in `operating_costs`.

A later file: send only the new days with `add_to_saved` naming `sales_day`, and the saved days stay. If Opti refuses that, send every store's days from the first day again: a `sales_day` list sent without it replaces the saved one, so the new days alone would drop the history.

Bills, invoices and the bank balance are not in Clover: read them from the accounting connector (`quickbooks.md`, `xero.md`) or a file (`files.md`). When QuickBooks also holds the Clover sales (a daily sales entry or the card deposits), send the sales from one of the two only, Clover's when both cover the same days.

Unit cost, supplier lead time and minimum order are not in these reports: ask the owner for `unit_cost_cents`, `lead_time_weeks` and `min_order_units` (reorder, D10), never guess them.

`source` on every row = `clover`.
