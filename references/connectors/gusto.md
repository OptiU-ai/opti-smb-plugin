# Gusto (totals only) -> Opti inputs

Never send a named person's pay. Only the company total per pay run.

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (`V-` / `C-` + the first 12 hex of the sha256 of the name, lower-cased with single spaces) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| PayrollSchedule | pay_schedule.frequency, sent as one of Opti's four words: "Every week" is `weekly`, "Every other week" is `biweekly`, "Twice per month" is `semimonthly`, "Monthly" is `monthly` | frequency |
| PayrollSchedule | next payroll check_date | next_date |
| PayrollSchedule | The latest processed regular payroll's totals.company_debit. Gusto gives it in dollars as text (`"18427.55"`): times 100, as a whole number of cents. One pay run, never several added together | amount_cents |

`source` on every row = `gusto`.

Opti takes only those four words for `frequency` and refuses Gusto's own wording. A "Quarterly" or "Annually" schedule has no Opti word: leave `payroll` out and tell the owner their payroll is not in the forecast. An example:

```json
{"frequency": "biweekly", "next_date": "2026-12-18", "amount_cents": 1842755, "source": "gusto"}
```
