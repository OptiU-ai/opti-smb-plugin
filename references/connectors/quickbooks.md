# QuickBooks Online (Tier 1) -> Opti inputs

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (sha256, first 16 hex) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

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
| Payable | Bill.Id | id |
| Payable | Bill.VendorRef.name (hashed) | vendor_ref |
| Payable | Bill.VendorRef.name | name |
| Payable | Bill.Balance | amount_cents |
| Payable | Bill.DueDate | due_date |
| Payable | Bill.SalesTermRef.name | terms |
| TrialBalanceLine | TrialBalance row Account | account |
| TrialBalanceLine | AccountType | type |
| TrialBalanceLine | Debit - Credit | amount_cents |
| RevenueSeries | ProfitAndLoss Income by week (summarize_column_by=Week) | week_start[], amount_cents[] |

`source` on every row = `quickbooks`.
