# Xero (Tier 1) -> Opti inputs

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (sha256, first 16 hex) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| CashPosition | BankSummary closing balance | balance_cents |
| Receivable | Invoices(Type=ACCREC).InvoiceID | id |
| Receivable | Contact.Name (hashed) | customer_ref |
| Receivable | Contact.Name | name |
| Receivable | AmountDue | amount_cents |
| Receivable | DueDate | due_date |
| Receivable | Date | issued_date |
| Payable | Invoices(Type=ACCPAY).InvoiceID | id |
| Payable | Contact.Name (hashed) | vendor_ref |
| Payable | Contact.Name | name |
| Payable | AmountDue | amount_cents |
| Payable | DueDate | due_date |
| TrialBalanceLine | TrialBalance AccountCode | account |
| RevenueSeries | ProfitAndLoss Revenue by week | week_start[], amount_cents[] |

`source` on every row = `xero`.
