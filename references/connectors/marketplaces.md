# Marketplace CSV -> Opti inputs

A marketplace has no connector Claude or Opti Connect can read, so the owner downloads two reports from their seller
account and Claude reads the files with the owner's own copy (opti-file-intake). Money is dollars and cents as text
(`$1,234.50`): convert to integer cents with the ISO currency. Dates: ISO `YYYY-MM-DD`. The channel is the owner's own
word for it (for example `marketplace`); call the Opti Connect tool `connect_marketplace_csv` (report `daily` or `settlement`, the channel name, the file text, and `cogs_share` when asked) and send the rows it returns; it reads the text only, stores nothing and refuses a bad file with its row.

A marketplace row carries no vendor or customer name; if you add one, key it as `V-` / `C-` + the first 12 hex of the sha256 of the name, lower-cased with single spaces.

| Opti table | Report and column | Opti field |
|---|---|---|
| `channel_day` | Daily sales report, one row per day: `Date`, `Orders`, `Sales`, `Refunds`, `Marketplace fees`, `Advertising`, `Cost of goods` | day, orders, gross_cents, returns_cents, fees_cents, ad_spend_cents, cogs_cents |
| `payout` | Settlement report, one row per settlement: `Settlement ID`, `Start date`, `End date`, `Deposit date`, `Gross sales`, `Refunds`, `Fees`, `Net payout`, `Status` (Paid, Scheduled, Held) | payout_ref, period_start, period_end, gross_cents, returns_cents, fees_cents, net_cents, expected_date, status |

If the daily report has no cost of goods, ask the owner what share of their sales the goods cost and use it as the
owner's own Setting; never guess one. Send it as `cogs_share` from 0 to 1: the owner's "42%" is `0.42`, never `42`. A settlement whose net is not sales less refunds less fees is not sent: show the
owner both figures and ask which column was misread (G7). Leave out a cell that starts with `=`, `+` or `@` and a cell
that looks like a card number: the file is not read.

`source` on every row = `marketplace_csv`.
