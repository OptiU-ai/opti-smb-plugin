# Gusto (totals only) -> Opti inputs

Never send a named person's pay. Only the company total per pay run.

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (sha256, first 16 hex) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| PayrollSchedule | pay_schedule.frequency | frequency |
| PayrollSchedule | next payroll check_date | next_date |
| PayrollSchedule | sum of payroll totals.company_debit (cents) | amount_cents |

`source` on every row = `gusto`.
