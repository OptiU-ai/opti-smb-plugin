# Settings an owner can state

`opti_frame` lists what a decision needs in `missing[]`. On top of that, an owner often states a setting in passing: "my line of credit is $20,000 at 9%", "hiring someone costs about $3,000 in ads and training", "I can call five customers a week". Send it in `constraints` on `opti_run` (or in `changes.constraints` on `opti_adjust`) under the exact name below.

**Opti ignores a name it does not know and uses its own default.** `interest_rate: 0.09` changes nothing; `apr: 0.09` does. Never guess a name: if a setting is not in this table, Opti has no such setting, so say that to the owner.

Money is integer cents (`2000000` = $20,000). A share is a number from 0 to 1 (`0.09` = 9%), never a percent. When the owner did not state a setting, leave it out: Opti uses the default and says so in the run's caveats.

| Setting | Decisions | Unit | Default | What it is |
|---|---|---|---|---|
| `cash_floor_cents` | every decision | integer cents | the floor saved in the profile | The lowest cash balance the owner is comfortable with, for this run only. |
| `p_below_floor_target` | every decision | share, 0 to 0.5 | 0.10 | The chance of going under the floor the owner accepts. Opti recommends the cheapest option at or under it. |
| `credit_line_cents` | D00, D01, D02, D03 | integer cents | 0 (no line) | The size of the credit line the owner can draw on. D02 needs it. |
| `apr` | D00, D01, D02, D03 | share, 0 to 1 | 0.12 | The yearly interest rate on that line. |
| `max_defer_weeks` | D00, D01, D05 | whole weeks | 4 | How many weeks past its due date a bill may be paid. |
| `cuts` | D00, D01, D12 | list of cuts, see below | none | The costs the owner could cut. D12 needs at least one. |
| `purchase_cents` | D03 | integer cents | none, D03 needs it | The price of the purchase. |
| `delay_cost_cents_per_week` | D03 | integer cents | 0.5% of the price | What each week of waiting to buy costs the owner. |
| `must_buy` | D03 | `true` or `false` | `false` | `true` when the purchase has to happen this quarter, so "do not buy" is not offered. |
| `chase_cost_cents` | D08 | integer cents | 2500 | What one chase costs in the owner's time. |
| `max_chases` | D08 | whole number, 1 or more | 10 | The most invoices the owner can chase. |
| `cover_weeks` | D10 | whole weeks, 1 to 52 | 6 | How many weeks of sales the stock should cover after the delivery. |
| `safety_weeks` | D10 | whole weeks, 0 to 26 | 2 | An item is low (and ordered) only while its stock lasts fewer weeks than its lead time plus this. |
| `spend_cap_cents` | D10 | integer cents | the cash above the floor | The most the owner will spend on this order; it can only lower the cap Opti works out. |
| `cost_ratio` | D06, D07 | share, 0 to 1 | 1 minus the sector's gross margin | Cost of goods as a share of sales. A product's own `cost_cents` wins when sent. |
| `elasticity` | D06, D07 | number, -10 to 0 | the sector's figure | How volume moves with price: `-1.2` means volume falls 1.2% for each 1% price rise. |
| `discount_weeks` | D07 | whole weeks, 1 to 13 | 4 | How long the discount runs. |
| `current_weekly_hours` | D09, D11 | whole hours, team total | 35 times the profile's people count | Hours the whole team works in a week, never one person's. Needed when the profile has no people count. |
| `gross_margin` | D09, D11 | share, 0 to 1 | the sector's figure | Gross margin on sales. Send the business's own when its books have one: the `gross_margin_pct` tile of `opti_kpis` as a share (48.1 is `0.481`). When the tile is below zero, leave it out: Opti refuses a share below 0 and uses the sector's figure, so tell the owner. |
| `unmet_demand_pct` | D09, D11 | share, 0 to 1 | 0 | Sales the business turns away today, as a share of sales: `0.30` means 30% more demand than it serves. |
| `hire_hours` | D09 | whole hours a week, 1 or more | 35 | Weekly hours of the new hire. |
| `hire_cost_cents` | D09 | integer cents | 300000 | The one-time cost of hiring (ads, training, equipment), paid once in the first week. Not the hire's pay: Opti pays a hire the team's average hourly pay (weekly payroll divided by `current_weekly_hours`) for `hire_hours` a week, and has no setting for any other pay. |

## One item's facts are not settings

An item's lead time, stock count, unit cost and minimum order are item data, not settings: `lead_days: 98` in `constraints` changes nothing (Opti says it did not use it). For "set the Gutters lead time to 14 weeks", send `item_changes` on `opti_run` (decision D10, no `inputs`): `[{"name": "Gutters", "lead_time_weeks": 14}]` (the item's name, any case) or `[{"sku": "gutters", "lead_time_weeks": 14}]`: either works. It changes only those fields of that item, keeps its sales history, and is saved for later runs; the run's first note names what it used. On `opti_adjust`, `changes.item_changes` is a what-if, not saved.

| Field | Unit | What it is |
|---|---|---|
| `lead_time_weeks` | whole weeks, 0 to 52 | Weeks from order to arrival. 13 weeks or more: the order lands after the 13 weeks Opti looks at, so the item is listed as not ordered with that reason. |
| `on_hand_units` | whole units, 0 or more | Units in stock today. |
| `unit_cost_cents` | integer cents, 0 or more | What one unit costs to buy. |
| `min_order_units` | whole units, 1 or more | The supplier's smallest order; an order rounds up to a multiple of it. |

An item that matches nothing, or a name two items share, is refused with the list of item names. A later item sync wins for the fields it sends; a lead time, minimum order or unit cost it leaves out keeps the saved value, a stock count does not.

## A cut

Each entry of `cuts` is an object with these three fields:

| Field | Unit | What it is |
|---|---|---|
| `id` | short text, unique in the list | A name for the cost, such as `design-software`. Never a person's name. |
| `weekly_cents` | integer cents a week | What the cut saves each week. For a monthly cost: times 12, divided by 52, rounded to whole cents. |
| `disruption_cost_cents` | integer cents, one time | What cutting it costs once (a cancellation fee, lost work). `0` when there is none. |

Always send `weekly_cents`: Opti cannot work out a saving from any other field, such as a monthly amount.
