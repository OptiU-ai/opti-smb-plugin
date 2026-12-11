---
name: opti-boards
description: "Shows an Opti board as an artifact. Use for \"show my board\", \"cash board\", \"vendor desk\", \"make a board for...\"."
---

# opti-boards

Claude thinks. Opti decides. Minimum plan: **Essentials**.

## Steps

1. Read the template from the plugin's `boards/` folder: two folders up from this skill's folder (`../../boards/<name>.html`), not inside it. Templates: home, cash13, vendors, invoices, sector, decisions, custom.
2. Copy the template unchanged into your working folder first, as a step of its own, and wait for it: `cp ../../boards/<name>.html /home/claude/<name>.html`. The artifact tool cannot attach a file from the plugin folder; it can attach the copy. Never retype or edit the template. Then create the artifact from that copy, with the `mcp` capability for the Opti connector and the tools the template calls: `opti_boards`, `opti_adjust`, `opti_commit`. The board finds the connector itself and reads its data through `opti_boards`; the owner is asked once to allow Opti.
3. Custom boards need Growth or Pro; on PLAN_REQUIRED show the upgrade note.
4. For a PDF of a board, call `opti_board_share` (action create, that board) and give the owner its `pdf_url`; never make a PDF yourself. It is a share link: say it expires in 7 days and anyone with the link can open it.

## Tools

- `opti_boards`
- `opti_board_share`

## Presentation

The board artifact. If artifacts are unavailable, give the web link app.smb.optiu.ai/b/<board>. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Essentials plan: https://smb.optiu.ai/?src=claude&plan=essentials#start" (use the `upgrade_url` from the error if it has one).
