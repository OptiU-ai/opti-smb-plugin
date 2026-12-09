# QuickBooks Online (Tier 1) -> Opti inputs

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash customer names to `customer_ref` (sha256, first 16 hex). Drop bank/card numbers, tax IDs and any one person's pay before sending (run `scripts/validate_inputs.py`).

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| CashPosition | Account (AccountType=Bank).CurrentBalance | balance_cents |
| CashPosition | report date | as_of |
| Receivable | Invoice.Id | id |
| Receivable | Invoice.CustomerRef.name (hashed) | customer_ref |
| Receivable | Invoice.Balance | amount_cents |
| Receivable | Invoice.DueDate | due_date |
| Receivable | Invoice.TxnDate | issued_date |
| Payable | Bill.Id | id |
| Payable | Bill.VendorRef.name | vendor_ref |
| Payable | Bill.Balance | amount_cents |
| Payable | Bill.DueDate | due_date |
| Payable | Bill.SalesTermRef.name | terms |
| TrialBalanceLine | TrialBalance row Account | account |
| TrialBalanceLine | AccountType | type |
| TrialBalanceLine | Debit - Credit | amount_cents |
| RevenueSeries | ProfitAndLoss Income by week (summarize_column_by=Week) | week_start[], amount_cents[] |

`source` on every row = `quickbooks`.
