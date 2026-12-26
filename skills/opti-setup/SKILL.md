---
name: opti-setup
description: "Sets up Opti for a business. Use on first use, when the owner says \"set up Opti\", \"get started\", \"try a sample business\", \"show me a demo\", or when `opti_status` shows no profile."
---

# opti-setup

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps
An owner who says "try a sample business", "show me a demo" or "show me an example" gets Opti's own sample in one call, in place of the steps below: call `opti_boards` with board `home` and `params` `{"sample": "qamar_coffee"}`. The thirteen samples: `qamar_coffee` (a made-up coffee house, a sample only), `copperline_roofing` (roofing, trades), `thistle_and_steam` (retail), `ember_and_oak_kitchen` (restaurant), `prairie_fresh_market` (grocer), `bluebonnet_express_wash` (car wash), `fold_and_fresh_laundromat` (laundromat), `brazos_staffing_partners` (staffing firm), `bluestem_pantry_goods` (online shop), `lone_star_pantry` (online shop with channels, ad spend and marketplace payouts), `cedar_hollow_heating` (HVAC, crew-days), `magnolia_row_cleaning` (cleaning crews, crew-days), `larkspur_studio` (agency, billable hours); use the one nearest the owner's trade, else `qamar_coffee`. A sample is never the owner's company: name the owner's business only from `opti_status`. The sample is a separate, read-only company with made-up figures, and nothing is saved to the owner's company. Say it is a sample with made-up figures, show the board, and offer the same `params` on board `cash`, `vendors` or `invoices`. Never make up a business or figures of your own, and never send made-up data to `opti_profile`, `opti_forecast` or `opti_run`: those save into the owner's real company. A decision, a what-if or an approval cannot run on the sample: when the owner asks for one while looking at it ("should I pay these bills?", "approve it"), say that runs and approvals need their own data, and offer to start setup (the steps below). Never call `opti_run` or `opti_commit` (or a what-if) for a sample question: they run on the owner's own company, which has no data yet, and only ask for a cash balance. On PLAN_REQUIRED show the upgrade note with the error's own `message` (for an owner with no plan it names the Opti plan and its free days) and its `upgrade_url`.

1. Call `opti_status` to see plan and the saved profile (`sector`, `currency`, `cash_floor_cents`, `fiscal_week_start`, `people_count`, `timezone`).
2. Ask only for fields that are empty (null) in `opti_status`: business name, sector (`sector`; pick from `../../references/sector-picker.md`, which maps every sector to its pack and lists the few Opti is not built for), `currency`, `cash_floor_cents` (lowest balance the owner is comfortable with), `fiscal_week_start` (week start day), `people_count`, `timezone` (ask which city the business is in and send its IANA name, for example `America/Chicago`; the Monday brief goes out at 7 am in it and every "today" follows it). For a field that is already saved, show the saved value as the default to keep ("Cash floor: $25,000, keep it?") instead of asking again. Never say a figure was worked out before a saved value unless a tool result says so. **None of this holds up the first forecast.** With the books connected or files in the chat, save what the owner has said (step 4), go to step 3, run the forecast in this same turn, and ask for what is still empty under it: Opti guesses a cash floor and says so.
3. Check which connectors are available (QuickBooks, Xero, Stripe, Square, Shopify, Gusto, Opti Connect, files). A shop on Clover: connect it now (`../../references/connectors/opti-connect.md`). Call `connect_start` with system `clover`, once for each store, and give the owner each link: they approve it, press Connect and type the emailed code. Check with `connect_systems`, then read every store in one `opti_forecast` call with `connected`, together with the bank balance, bills and payroll. Only when Opti Connect is not available, use the shop's dashboard exports (`../../references/connectors/clover.md`).
   - **Books connected (QuickBooks or Xero):** read them before you ask the owner anything. Read the bank balances, the open bills and invoices row by row, the profit and loss by month for the last 12 months (send it as `trial_balance`), and the bank and card transactions of the last 90 days, every page. The transactions answer what owners are usually asked: the payroll run, how often and the next date (`payroll`), what is paid to suppliers (`bill_payments`), rent, utilities, loans and the rest (`operating_costs`), and when sales tax is paid and how much (`tax_plan`, never also in `operating_costs`). Leave out transfers between the owner's own accounts. Then run the forecast, show what you read, and ask only about what the books do not show.
   - **Files in the chat (a bank export, bills, sales):** follow opti-file-intake and run the first forecast in this same turn, from what the files show. Of a long bank export send every line of the last 8 full weeks (the last 9 for money going out, so a monthly rent is in them twice), not the whole file, with the payroll read from its pay-run lines and the open bills. Leave out a row that is plainly a copy of another. Then show the forecast, say what you took as true, and ask about doubtful rows under it: never before it, and never for a file or a total the owner already gave.
4. Call `opti_profile` with the answers and the sector (an id from the picker, or its pack key) as `sector_pack`: `opti_status` shows it as `sector`, but `opti_profile` refuses that name. Opti and Opti Pro both have every sector pack. If `opti_profile` says Opti is not built for that sector, tell the owner those words as they are and change nothing.
5. Once cash, bills and sales are in (and weekly operating costs: rent, card purchases, supplies, anything paid that is not a bill or payroll; without them cash reads high, so ask for them if no connector has them), offer a first decision so the ledger and Decision Score start on day one: "Want Opti to check which bills can wait? It uses one run." Only on the owner's yes, call `opti_run` with `D05` (When to pay which bills; or the decision the owner names), show Opti's pick, and call `opti_commit` only after the owner approves it. Then say when the first check-back is.
6. Offer the Home board (opti-boards).

## Tools

- `opti_status`
- `opti_profile`
- `connect_start` and `connect_systems` (Opti Connect: a shop on Clover)
- `opti_forecast` (the first forecast, with the connected stores)
- `opti_run` (first decision, only on the owner's yes)
- `opti_commit` (only after the owner approves)
- `opti_boards` (the sample business, and the Home board)

## Presentation

A short table: business, sector pack, currency, cash floor, connectors found. Then one line offering the Home board. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one). If the error's `message` names another plan or another reason (Opti Pro, a payment that did not go through, a trial that ended), say that message with its `upgrade_url` instead.

Never show this note or a link when Opti sends no `upgrade_url` to someone who is an accountant on any company (see opti-guardrails rule 9): say the error's own `message` in plain words instead.
