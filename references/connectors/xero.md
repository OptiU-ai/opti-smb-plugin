# Xero (Tier 1) -> Opti inputs

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash customer names to `customer_ref` (sha256, first 16 hex). Drop bank/card numbers, tax IDs and any one person's pay before sending (run `scripts/validate_inputs.py`).

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| CashPosition | BankSummary closing balance | balance_cents |
| Receivable | Invoices(Type=ACCREC).InvoiceID | id |
| Receivable | Contact.Name (hashed) | customer_ref |
| Receivable | AmountDue | amount_cents |
| Receivable | DueDate | due_date |
| Receivable | Date | issued_date |
| Payable | Invoices(Type=ACCPAY).InvoiceID | id |
| Payable | Contact.Name | vendor_ref |
| Payable | AmountDue | amount_cents |
| Payable | DueDate | due_date |
| TrialBalanceLine | TrialBalance AccountCode | account |
| RevenueSeries | ProfitAndLoss Revenue by week | week_start[], amount_cents[] |

`source` on every row = `xero`.
