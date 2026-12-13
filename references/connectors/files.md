# Files: CSV / XLSX / PDF fallback -> Opti inputs

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (`V-` / `C-` + the first 12 hex of the sha256 of the name, lower-cased with single spaces) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| any | opti-file-intake step 1 (map the columns) | typed rows + header mapping report |
| RevenueSeries | opti-file-intake step 3 (weekly totals, weeks start Monday) | weekly series |
| any | opti-file-intake step 4 (leave out bank numbers, tax IDs, one person's pay) | PII check before sending |

`source` = `files` on every kind (required on each receivable and each payable; accepted on the others; on `cash_position` a missing `source` is recorded as `manual`, a balance the owner typed, so send `files` for a balance read from a file). Opti refuses any other field it does not know (`INVALID_INPUT`).

## Opti input shapes

The `inputs` object of `opti_forecast` / `opti_run`. Use these keys exactly (for example `payroll`, never `payroll_schedule`); any other key or field is refused. Send only the kinds that changed: Opti reuses the other kinds saved earlier and names them in the result `notes`. When the owner has none of a list kind right now (a shop that invoices nobody, no open bills), send that kind as an empty list `[]`: Opti reads it as "none now", and a kind left out reads as not sent yet.

Each receivable and each payable needs an `id`, unique within its list (Opti refuses a blank or repeated one). Bill numbers come from vendors and can repeat across vendors, so build a payable `id` as `<vendor_ref>-<number>`. Send one row per open invoice or bill: an invoice on several partial-payment lines is one row with the open total.

A `trial_balance` line's `period` is the period its amount covers, written `2026-11` for a month (best), `2026-Q4` for a quarter, `2026` for a year or `2026-W49` for a week. Opti refuses any other shape (`Nov 2026`, a half year, a full date).

| Key | Shape | Required fields | Optional fields | `source` |
|---|---|---|---|---|
| `cash_position` | one object | `as_of`, `balance_cents` | `currency`, `source` | optional |
| `receivables` | list | `id`, `customer_ref`, `amount_cents`, `due_date`, `issued_date`, `source` | `currency`, `name` | required |
| `payables` | list | `id`, `vendor_ref`, `amount_cents`, `due_date`, `source` | `currency`, `name`, `terms`, `late_fee_cents`, `discount_cents`, `not_duplicate` (only after the owner confirmed a held bill is real) | required |
| `payroll` | one object | `frequency`, `next_date`, `amount_cents` | `currency`, `source` | optional |
| `revenue` | one object | `week_start`, `amount_cents` | `currency`, `channel`, `source` | optional |
| `products` | list | `product_ref`, `week_start`, `amount_cents` | `currency`, `channel`, `category`, `cost_cents`, `source` | optional |
| `skus` | list | `sku`, `week_start`, `amount_cents` | `currency`, `channel`, `units`, `source`, `name`, `on_hand_units`, `lead_time_days` or `lead_time_weeks` (the same fact; send one), `min_order_units`, `unit_cost_cents` | optional |
| `channels` | list | `channel`, `week_start`, `amount_cents` | `currency`, `source` | optional |
| `trial_balance` | list | `account`, `type`, `amount_cents`, `period` | `currency`, `scenario`, `source` | optional |
| `daily_revenue` | one object | `day`, `amount_cents` | `currency`, `source` | optional |
| `operating_costs` | one object | `week_start`, `amount_cents` | `currency`, `channel`, `source` | optional |

Units: every `*_cents` field is integer cents (`123456` = $1,234.56), never dollars. Series fields are lists of the same length, one entry per week (`week_start`) or day (`day`), oldest first; `cost_cents` and `units` follow the same weeks. Send every week from the first to the last, with `0` for a week with nothing in it (the weeks between two monthly rents, for example): a series whose dates are never 7 days apart is refused as not weekly. Dates are ISO `YYYY-MM-DD`; `week_start` is the first day of each week, so the weekly totals from opti-file-intake step 3 are a `revenue` object as is. `currency` is an ISO code like `USD` (default `USD`). `payroll.frequency` is one of `weekly`, `biweekly`, `semimonthly`, `monthly`; `payroll.amount_cents` is the total of one pay run, never one person's pay; `next_date` is the next pay date. `payables.terms` is text like `net30`. `operating_costs` is the weekly money spent that is not a bill in `payables` and not `payroll` (rent, utilities, card purchases, supplies, subscriptions), in the same shape as `revenue`; send it whenever the books or the bank show it, or the forecast leaves those costs out. `trial_balance.type` is one of `asset`, `liability`, `equity`, `income`, `expense`; `scenario` is `actual` (default) or `plan`; `period` is like `2026-11`.
