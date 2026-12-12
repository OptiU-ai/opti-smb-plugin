---
name: opti-boards
description: "Shows an Opti board: Opti's own board by default, the plugin's artifact copy only when the owner asks for it. Use for \"show my board\", \"cash board\", \"bills board\", \"vendor desk\", \"make a board for...\"."
---

# opti-boards

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Show Opti's own board: call `opti_boards` with the board (home, cash, vendors for Bills, invoices, sector, decisions, custom). claude.ai draws Opti's board from that call and it loads its own data, Approve and what-if included. This is the default: do not build an artifact and do not copy a template.
2. Only when the owner asks for the plugin's board (an artifact copy in this chat), read the template from the plugin's `boards/` folder: two folders up from this skill's folder (`../../boards/<name>.html`), not inside it. Templates: home, cash13, vendors, invoices, sector, decisions, custom. claude.ai lets the copy below run only when the owner's own message asks for it; if it is blocked, say so in one line and show Opti's board (step 1) instead.
3. Copy the template unchanged into your working folder first, as a step of its own, and wait for it: `cp ../../boards/<name>.html /home/claude/<name>.html`. The artifact tool cannot attach a file from the plugin folder; it can attach the copy. Never retype or edit the template. Then create the artifact from that copy, with the `mcp` capability for the Opti connector and the tools the template calls: `opti_boards`, `opti_adjust`, `opti_commit`. The board finds the connector itself and reads its data through `opti_boards`; the owner is asked once to allow Opti.
4. Custom boards need Opti Pro; on PLAN_REQUIRED show the upgrade note.
5. For a PDF of a board, call `opti_board_share` (action create, that board) and give the owner its `pdf_url`; never make a PDF yourself. It is a share link: say it expires in 7 days and anyone with the link can open it.
6. When the owner asks to add something to a board ("add sales by product to my home board") or to take a card off: call `opti_board_catalog` and pick the kind and params that fit the ask, then `opti_board_pin` with that kind, the params and the owner's own words as the question (no vendor or customer names in it). To remove a pinned card call `opti_board_unpin` with its pin id. Then show the board again with `opti_boards`.

## Tools

- `opti_boards`
- `opti_board_share`
- `opti_board_catalog`
- `opti_board_pin`
- `opti_board_unpin`

## Presentation

Opti's board from `opti_boards` (the plugin's artifact only when the owner asked for it). If no board shows, give the web link app.smb.optiu.ai/b/<board>. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one).
