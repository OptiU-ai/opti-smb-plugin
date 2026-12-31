# Settings an owner can state

`opti_frame` lists what a decision needs in `missing[]`. On top of that, an owner often states a setting in passing: "my line of credit is $20,000 at 9%", "hiring someone costs about $3,000 in ads and training", "I can call five customers a week". Send it in `constraints` on `opti_run` (or in `changes.constraints` on `opti_adjust`) under the exact name below.

**Opti ignores a name it does not know and uses its own default.** `interest_rate: 0.09` changes nothing; `apr: 0.09` does. Never guess a name: if a setting is not in this table, Opti has no such setting, so say that to the owner.

Money is integer cents (`2000000` = $20,000). A share is a number from 0 to 1 (`0.09` = 9%), never a percent. When the owner did not state a setting, leave it out: Opti uses the default and says so in the run's caveats.

| Setting | Decisions | Unit | Default | What it is |
|---|---|---|---|---|
| `cash_floor_cents` | every decision | integer cents | the floor saved in the profile | The lowest cash balance the owner is comfortable with, for this run only. |
| `p_below_floor_target` | every decision | share, 0 to 0.5 | 0.10 | The chance of going under the floor the owner accepts. Opti recommends the cheapest option at or under it. |
| `expected_change_cents_by_week` | every decision | list of up to 13 integer cents | none | What will happen whatever the owner chooses: the rent goes up, a barber leaves, a contract ends. What it adds to cash each week, the first one this week, money out negative. Rent up $1,200 a month, paid in the eleventh week: ten zeros, then `-120000` in that week, the week the rent is paid, and again in the week each later rent is paid. A monthly bill is never spread as a weekly amount. Someone leaving: the sales they take with them out, their pay back in. Opti counts it under every option and says what it does to the odds. Never send it as an option. |
| `credit_line_cents` | D00, D01, D02, D03 | integer cents | 0 (no line) | The size of the credit line the owner can draw on. D02 needs it. |
| `apr` | D00, D01, D02, D03 | share, 0 to 1 | 0.12 | The yearly interest rate on that line. |
| `max_defer_weeks` | D00, D01, D05 | whole weeks | 4 | How many weeks past its due date a bill may be paid. |
| `cuts` | D00, D01, D12 | list of cuts, see below | none | The costs the owner could cut. D12 needs at least one. |
| `purchase_cents` | D03 | integer cents | none, D03 needs it | The price of the purchase. |
| `delay_cost_cents_per_week` | D03 | integer cents | 0.5% of the price | What each week of waiting to buy costs the owner. |
| `must_buy` | D03 | `true` or `false` | `false` | `true` when the purchase has to happen this quarter, so "do not buy" is not offered. |
| `chase_cost_cents` | D08 | integer cents | 2500 | What one chase costs in the owner's time. |
| `max_chases` | D08 | whole number, 1 or more | 10 | The most invoices the owner can chase. |
| `cover_weeks` | D10 | whole weeks, 1 to 52 | 6 | How many weeks of sales the stock should cover after the delivery. When it is not sent and no order for 6 weeks fits the cash, Opti plans one for fewer weeks and says so. |
| `safety_weeks` | D10 | whole weeks, 0 to 26 | 2 | An item is low (and ordered) only while its stock lasts fewer weeks than its lead time plus this. |
| `spend_cap_cents` | D10 | integer cents | the cash above the floor | The most the owner will spend on this order; it can only lower the cap Opti works out. |
| `usual_bills_are_stock` | D10 | `true` or `false` | `true` | `false` when the money in `bill_payments` is not for stock (subcontractors, for example): the order then comes on top of those bills. Opti keeps the owner's last answer. |
| `cost_ratio` | D06, D07 | share, 0 to 1 | the books' latest month, else 1 minus the sector's gross margin | Cost of goods as a share of sales. A product's own `cost_cents` wins when sent. |
| `elasticity` | D06, D07 | number, -10 to 0 | the sector's figure | How volume moves with price: `-1.2` means volume falls 1.2% for each 1% price rise. |
| `price_change_pct` | D06, D07 | percent, 1 to 60 either way | none: Opti tests 5% up, or 10% off | The change the owner named: `8` for "raise prices 8%", `-5` for "lower prices 5%", `25` for "25% off". Opti tests it next to its own plan. |
| `discount_weeks` | D07 | whole weeks, 1 to 13 | 4 | How long the discount runs. |
| `current_weekly_hours` | D09, D11 | whole hours, team total | 35 times the profile's people count | Hours the whole team works in a week, never one person's. Needed when the profile has no people count. |
| `gross_margin` | D09, D11 | share, 0 to 1 | the books' latest month, else the sector's figure | Gross margin on sales: 48.1% is `0.481`. Opti reads the books itself, the same figure as the `gross_margin_pct` tile of `opti_kpis`, so send one only when the owner names another. A month that lost money on the goods is not used: the sector's figure is, so tell the owner. |
| `unmet_demand_pct` | D09, D11 | share, 0 to 1 | 0 | Sales the business turns away today, as a share of sales: `0.30` means 30% more demand than it serves. Replacing someone who leaves: the share of weekly sales they took, so the replacement wins those sales back. |
| `hire_hours` | D09 | whole hours a week, 1 or more | 35 | Weekly hours of the new hire; for more than one, the hours of all of them together. |
| `hire_wage_cents_per_hour` | D09 | integer cents an hour | the team's average hourly pay | What the new person is paid an hour: `1800` is $18. This or `hire_monthly_cents`, not both; one is needed when nobody is on payroll yet. |
| `hire_monthly_cents` | D09 | integer cents a month | the team's average hourly pay | What the new person costs a month: `400000` is $4,000. |
| `hire_cost_cents` | D09 | integer cents | 300000 | The one-time cost of hiring (ads, training, equipment), paid once in the week the hire starts. Not the hire's pay: that is `hire_wage_cents_per_hour` or `hire_monthly_cents`. |
| `hire_start_date` | D09 | a date, YYYY-MM-DD | this week | The day the new person starts. For "next month" send the 1st of that month: Opti starts the hire in the first forecast week starting on or after it and labels the option "Hire from the week of ...". |

## One item's facts are not settings

An item's lead time, stock count, unit cost and minimum order are item data, not settings: `lead_days: 98` in `constraints` changes nothing (Opti says it did not use it). For "set the Gutters lead time to 14 weeks", send `item_changes` on `opti_run` (decision D10, no `inputs`): `[{"name": "Gutters", "lead_time_weeks": 14}]` (the item's name, any case) or `[{"sku": "gutters", "lead_time_weeks": 14}]`: either works. It changes only those fields of that item, keeps its sales history, and is saved for later runs; the run's first note names what it used. On `opti_adjust`, `changes.item_changes` is a what-if, not saved.

| Field | Unit | What it is |
|---|---|---|
| `lead_time_weeks` | whole weeks, 0 to 52 | Weeks from order to arrival. 13 weeks or more: the order lands after the 13 weeks Opti looks at, so the item is listed as not ordered with that reason. |
| `lead_time_days` | whole days, 0 to 365 | The same in days, when the owner says days ("it comes in 3 days"). Send one of the two. |
| `on_hand_units` | whole units, 0 or more | Units in stock today. |
| `unit_cost_cents` | integer cents, 0 or more | What one unit costs to buy. |
| `min_order_units` | whole units, 1 or more | The supplier's smallest order; an order rounds up to a multiple of it. |

An item that matches nothing, or a name two items share, is refused with the list of item names. A later item sync wins for the fields it sends; a lead time, minimum order or unit cost it leaves out keeps the saved value, a stock count does not.

## The owner's own option

When the owner names their own plan ("what if I buy the $5,000 van in three weeks"), send it in `options` of `opti_run`. Each option has:

| Field | Unit | What it is |
|---|---|---|
| `id`, `label` | short text | A key, and the option in the owner's words. |
| `cash_delta_cents_by_week` | list of up to 13 integer cents | What it adds to cash each week, the first one this week, money out negative. The van in the third week: `[0, 0, -500000]`. A weekly cost is repeated every week. `[]` when it changes nothing. |
| `pay_weeks` | bill id to a week | When each bill is paid, `0` = this week. |
| `chase` | list of invoice ids | The invoices to chase. |
| `cost_cents` | integer cents | A cost used only to rank options (interest, a fee). What the option earns in all goes in below 0: a catering job that costs $9,000 now and pays $15,000 in the fifth week is `[-900000, 0, 0, 0, 1500000]` with `cost_cents` `-600000`. It moves no cash, so never put a price there alone. |
| `stock_items` | sku to whole units | D10 only: what an order of stock buys, `{"milk": 40, "eggs": 180}`, with the units the owner said and the skus as in `skus`. The money in `cash_delta_cents_by_week` is their units times `unit_cost_cents`: when the two are more than 1% apart, or an item has no unit cost, the run is refused with what to send or ask. A plain list of skus still works: Opti then splits the money itself, says so, and does not recommend that option. The order takes the place of the usual bills after it. Leave it out for a van or a cooler. |

An option that names none of the three changes, or a field not in this table, is refused and no run is used.

## A cut

Each entry of `cuts` is an object with these three fields:

| Field | Unit | What it is |
|---|---|---|
| `id` | short text, unique in the list | A name for the cost, such as `design-software`. Never a person's name. |
| `weekly_cents` | integer cents a week | What the cut saves each week. For a monthly cost: times 12, divided by 52, rounded to whole cents. |
| `disruption_cost_cents` | integer cents, one time | What cutting it costs once (a cancellation fee, lost work). `0` when there is none. |

Always send `weekly_cents`: Opti cannot work out a saving from any other field, such as a monthly amount.
