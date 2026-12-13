---
name: opti-boards
description: "Shows an Opti board: Opti's own board by default, the plugin's artifact copy only when the owner asks for it. Use for \"show my board\", \"show my Opti Cash board\", \"cash board\", \"bills board\", \"vendor desk\", \"make a board for...\", \"try a sample business\". To show a board use this skill, not opti-forecast: a board shows the saved figures with their date, even when the bank balance is old."
---

# opti-boards

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Show Opti's own board: call `opti_boards` with the board (home, cash, vendors for Bills, invoices, sector, decisions, custom, plus `money_found`, `cash_warning`, `reorder` and `snap` on Opti and Opti Pro). claude.ai draws Opti's board from that call and it loads its own data, Approve and what-if included. This is the default: do not build an artifact and do not copy a template.
2. Only when the owner asks for the plugin's board (an artifact copy in this chat), read the template from the plugin's `boards/` folder: two folders up from this skill's folder (`../../boards/<name>.html`), not inside it. Templates: home, cash13, vendors, invoices, sector, decisions, custom. claude.ai lets the copy below run only when the owner's own message asks for it; if it is blocked, say so in one line and show Opti's board (step 1) instead.
3. Copy the template unchanged into your working folder first, as a step of its own, and wait for it: `cp ../../boards/<name>.html /home/claude/<name>.html`. The artifact tool cannot attach a file from the plugin folder; it can attach the copy. Never retype or edit the template. Then create the artifact from that copy, with the `mcp` capability for the Opti connector and the tools the template calls: `opti_boards`, `opti_adjust`, `opti_commit`. The board finds the connector itself and reads its data through `opti_boards`; the owner is asked once to allow Opti.
4. Custom boards need Opti Pro; Money found and the cash early warning need Opti; on PLAN_REQUIRED show the upgrade note.
   - Money found: lead with the confirmed-this-month figure and quote its run id and data version from the tile; expected savings are shown beside it, never added to it.
   - Cash early warning: name the dip week, the odds and the attached fix from the board; the owner approves the fix before `opti_commit`. With no floor set there is no warning: ask for the floor.
   - Reorder: lead with the spend and the number of items; every figure quotes the run id and data version; the owner approves the order list before `opti_commit`, and Opti never places an order.
   - Snap a bill: shows bills and invoices read from a picture or a scanned document with their fields until the owner confirms (see the opti-snap-bill skill).
   - First visit: a Home built on defaults Opti guessed shows them as "Opti guessed — change" (cash floor, week start, sector); change one with `opti_profile`. "Try a sample business" opens a fictional sample with `opti_boards` and `params` `{"sample": "qamar_coffee"}` (or `juniper_bay_dental`, `copperline_roofing`, `thistle_and_steam`; a Home with no data lists them as its `sample` action). It is a separate, read-only company with made-up figures; never make up a sample of your own in the owner's company.
   - Sector: on Opti and Pro the board also lists secondary packs Opti detected from the business's own names.
5. For a PDF of a board, call `opti_board_share` (action create, that board) and give the owner its `pdf_url`; never make a PDF yourself. It is a share link: say it expires in 7 days and anyone with the link can open it.
6. Accountant: when the owner wants their accountant to see the boards, call `opti_team` (action invite_accountant, the accountant's email). The seat is free on Opti and Opti Pro (one per company, not counted in the people the plan allows). The accountant reads every board, comments on a decision (`opti_team` action comment) and exports PDFs; they can never approve, send data or change a board, and Opti refuses those with NOT_ALLOWED, so do not try. Remove the seat with action remove_accountant. An accountant of 3 or more companies opens the `clients` board with `opti_boards` (one row per company: cash odds and Money found this month, each with its run id and data version).
7. When the owner asks to add something to a board ("add sales by product to my home board") or to take a card off: call `opti_board_catalog` and pick the kind and params that fit the ask, then `opti_board_pin` with that kind, the params and the owner's own words as the question (no vendor or customer names in it). To remove a pinned card call `opti_board_unpin` with its pin id. Then show the board again with `opti_boards`.

## Tools

- `opti_boards`
- `opti_board_share`
- `opti_team`
- `opti_board_catalog`
- `opti_board_pin`
- `opti_board_unpin`

## Presentation

Opti's board from `opti_boards` (the plugin's artifact only when the owner asked for it). If no board shows, offer the read-only link: on the owner's yes call `opti_board_share` (action create, that board) and give its `url`; say it expires in 7 days and anyone with the link can open it. Give no other web address for a board: the board's own page opens only from inside Claude. A share link can be stopped before it expires: when the owner asks, call `opti_board_share` (action revoke, with the `share_id` from the create result). Never show the share id to the owner; say "I can stop this link early" instead. When the board's data is more than 7 days old (its "data as of" date), show the board anyway, say the date, and offer to update it: ask for today's bank balance. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one). If the error's `message` names another plan or another reason (Opti Pro, a payment that did not go through, a trial that ended), say that message with its `upgrade_url` instead.
