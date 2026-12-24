# QuickBooks Online (Tier 1) -> Opti inputs

Read QuickBooks through the owner's **Intuit QuickBooks** connector in Claude (the same one Anthropic's Small Business plugin uses); take tool names from the connected server's tool list. Claude's directory also lists an older one marked "[Retiring] Intuit QuickBooks" (January 2027): an owner who has not connected yet connects the one without that mark. For Opti only read: the connector can also create, change and send things, and Opti's steps never need that. Its reports have known traps, so read the rows, not the summaries:

- **Bills (payables):** read the AP aging **detail** report and use one row per open bill. Never use the AP aging summary: it nets vendor credits into the totals and can show negative overdue money.
- **Vendor credits** (credit memos, overpayments, returns) are not bills. Leave them out of `payables` (Opti refuses a negative bill, and the whole call with it). Never send a credit as a positive amount: Opti would count it as money owed and tell the owner in one line which vendor holds a credit, never the amount as a bill.
- **Invoices (receivables):** one row per open invoice from the invoice list or AR aging detail. A call limited to the top N customers reports only those customers in its own `summary`, so never take a total from it.
- **Customer credits** (credit memos, overpayments, unapplied payments) are negative rows in the AR aging detail, not invoices. Take one off that customer's open invoice it applies to, or leave it out, and tell the owner. Opti refuses a negative invoice, and the whole call with it.
- **Weekly sales:** take income from the profit-and-loss **rows** (or `monthlyBreakdown`), never its `summary` totals: `totalExpenses`, `grossProfit` and `grossProfitMargin` there can read 0 / 100%. If the report gives no weekly columns, total the invoice and sales-receipt amounts by week (weeks start Monday).
- **Cash:** the bank account balances from the balance sheet, dated the report day.
- **Operating costs:** money that left the bank or a card without a bill or a pay run (rent, card purchases, supplies, utilities). Prefer the bank and card transactions (expenses, checks, card charges), totalled by week (weeks start Monday). Use the profit-and-loss only when those are not available, and then: **cash basis**, weekly columns (the default is months, and a month's total sent as one week comes off cash every week), expense and cost-of-goods rows minus payroll accounts, minus every account paid through bills (an open bill is already in `payables`, so it would come off cash twice), and minus depreciation and amortization (no cash moves).

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (`V-` / `C-` + the first 12 hex of the sha256 of the name, lower-cased with single spaces) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| CashPosition | Account (AccountType=Bank).CurrentBalance | balance_cents |
| CashPosition | report date | as_of |
| Receivable | Invoice.Id | id |
| Receivable | Invoice.CustomerRef.name (hashed) | customer_ref |
| Receivable | Invoice.CustomerRef.name | name |
| Receivable | Invoice.Balance | amount_cents |
| Receivable | Invoice.DueDate | due_date |
| Receivable | Invoice.TxnDate | issued_date |
| Receivable (contractors only) | The part of the invoice the client holds back until the work is accepted: an invoice line named Retainage (or Holdback), else the owner's retainage custom field. QuickBooks has no standard retainage field, so when neither exists ask the owner for the amount and never guess it. It is part of `amount_cents`, never extra | retainage_cents |
| Receivable (contractors only) | The date the client releases that retainage, from the contract or the owner (never the invoice due date). Sent with `retainage_cents`; Opti refuses one without the other, and keeps the held amount out of the cash plan until this date | retainage_release_date |
| Payable | AP aging detail row: `<vendor_ref>-<Num>` (else the bill's Id). Never blank, and never the Num alone: two vendors can both send bill 1001, and Opti refuses a repeated id | id |
| Payable | AP aging detail row: Vendor (hashed) | vendor_ref |
| Payable | AP aging detail row: Vendor | name |
| Payable | AP aging detail row: Open Balance | amount_cents |
| Payable | AP aging detail row: Due Date | due_date |
| Payable | AP aging detail row: Terms, or the bill's terms; with none, the days from the bill's date to its due date, as `Net 15`. Send it on every bill: Opti reads from it how soon the next bills come | terms |
| `bill_payments` (RevenueSeries shape) | Bill Payment transactions (TotalAmt by TxnDate), or the bank's bill payment lines, added up per week, at least the last 8 full weeks. Bills that have not arrived yet are counted from it | week_start[], amount_cents[] |
| `trial_balance` line | ProfitAndLoss by month (summarize_column_by=Month): the row's account name. For a row under Cost of Goods Sold, send `Cost of goods: <account name>` (Opti reads cost of goods from the name) | account |
| `trial_balance` line | `income` for a row under Income or Other Income; `expense` for a row under Cost of Goods Sold, Expenses or Other Expenses. Only these two words, never the source's own account type | type |
| `trial_balance` line | The amount as the report shows it: income and expenses are both positive (a row the report shows negative stays negative). Never Debit - Credit, which turns income negative | amount_cents |
| `trial_balance` line | The column's month as `YYYY-MM`. The month so far may be sent: the profit cards leave it out until the books are sent again after it ends | period |
| RevenueSeries | ProfitAndLoss Income by week (summarize_column_by=Week). It holds invoiced sales, so a business with open invoices sends `includes_invoiced` true with it | week_start[], amount_cents[], includes_invoiced |
| `operating_costs` (RevenueSeries shape) | Bank and card money out by week, without bill payments and pay runs, and without sales tax payments (the sales are sent before tax). Else cash basis ProfitAndLoss Expenses + Cost of Goods Sold by week (summarize_column_by=Week), minus payroll accounts (wages, payroll taxes), accounts paid through bills, depreciation and amortization | week_start[], amount_cents[] |

`source` on every row = `quickbooks`.

Profit and loss lines (`trial_balance`) are one line per account per month, from the profit-and-loss report with one column per month, not from the trial balance report (its amounts are totals to date, not a month). Leave balance sheet accounts out: the boards read income and expense lines only. Leave out the rows the report adds up (Total Income, Gross Profit, Total Expenses, Net Income): Opti refuses them, since their money would count twice. An example line:

```json
{"account": "Cost of goods: Materials", "type": "expense", "amount_cents": 412550, "period": "2026-11", "source": "quickbooks"}
```

`id` is never blank and is unique within receivables and within payables (Opti refuses a blank or repeated one). When a bill's id is the vendor's own number (an aging report's Num), send `<vendor_ref>-<number>`, since two vendors can both send bill 1001. An invoice on several partial-payment lines is one row with the open total.
