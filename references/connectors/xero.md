# Xero (Tier 1) -> Opti inputs

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (`V-` / `C-` + the first 12 hex of the sha256 of the name, lower-cased with single spaces) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| CashPosition | BankSummary closing balance | balance_cents |
| Receivable | Invoices(Type=ACCREC).InvoiceID | id |
| Receivable | Contact.Name (hashed) | customer_ref |
| Receivable | Contact.Name | name |
| Receivable | AmountDue | amount_cents |
| Receivable | DueDate | due_date |
| Receivable | Date | issued_date |
| Receivable (contractors only) | The part of the invoice the client holds back until the work is accepted: an invoice line described Retainage (or Holdback), else the owner's tracking category or note. Xero has no standard retainage field, so when none exists ask the owner for the amount and never guess it. It is part of `amount_cents`, never extra | retainage_cents |
| Receivable (contractors only) | The date the client releases that retainage, from the contract or the owner (never `DueDate`). Sent with `retainage_cents`; Opti refuses one without the other, and keeps the held amount out of the cash plan until this date | retainage_release_date |
| Payable | Invoices(Type=ACCPAY).InvoiceID | id |
| Payable | Contact.Name (hashed) | vendor_ref |
| Payable | Contact.Name | name |
| Payable | AmountDue | amount_cents |
| Payable | DueDate | due_date |
| `bill_payments` (RevenueSeries shape) | Payments(PaymentType=ACCPAYPAYMENT).Amount added up per week of `Date`, at least the last 8 full weeks. Bills that have not arrived yet are counted from it | week_start[], amount_cents[] |
| `trial_balance` line | ProfitAndLoss by month (one column per month): the row's account name. For a row under Cost of Sales, send `Cost of goods: <account name>` (Opti reads cost of goods from the name) | account |
| `trial_balance` line | `income` for a row under an income section (Income, Revenue, Other Income); `expense` for a row under Cost of Sales or an expense section. Only these two words, never the source's own account type | type |
| `trial_balance` line | The amount as the report shows it: income and expenses are both positive (a row the report shows negative stays negative). Never Debit - Credit, which turns income negative | amount_cents |
| `trial_balance` line | The column's month as `YYYY-MM`. The month so far may be sent: the profit cards leave it out until the books are sent again after it ends | period |
| RevenueSeries | ProfitAndLoss Revenue by week. It holds invoiced sales, so a business with open invoices sends `includes_invoiced` true with it | week_start[], amount_cents[], includes_invoiced |
| `operating_costs` (RevenueSeries shape) | Bank and card money out by week, without bill payments and pay runs, and without sales tax payments (the sales are sent before tax): BankTransactions(Type=SPEND) Total added up per week of `Date`, leaving out lines to wages and payroll tax accounts. Else cash basis ProfitAndLoss (paymentsOnly=true) Cost of Sales + expense rows by month, minus payroll accounts (wages, payroll taxes), accounts paid through bills, depreciation and amortization, each month spread over its weeks (the month's total x 12 / 52 a week) | week_start[], amount_cents[] |

`source` on every row = `xero`.

Profit and loss lines (`trial_balance`) are one line per account per month, from the profit-and-loss report with one column per month, not from the trial balance report (its amounts are totals to date, not a month). Leave balance sheet accounts out: the boards read income and expense lines only. Leave out the rows the report adds up (Total Income, Gross Profit, Total Expenses, Net Income): Opti refuses them, since their money would count twice. An example line:

```json
{"account": "Cost of goods: Materials", "type": "expense", "amount_cents": 412550, "period": "2026-11", "source": "xero"}
```
