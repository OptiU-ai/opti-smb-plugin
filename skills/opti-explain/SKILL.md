---
name: opti-explain
description: "Explains a run. Use for \"why?\", \"how sure are you?\", \"what would change this?\"."
---

# opti-explain

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. A figure on a board or in an answer ("explain the total sales step by step", "where does this number come from"): call `opti_explain` with `board` (home, cash, sector ...) and `figure` (its label or id, for example `total sales`), and show every step of the trace it returns as short tables: what it is, the equation with the origin of each term (Ledger, Rule, Setting, Model, Input or Calculated), the rules applied, the run order, the sources and the tie check, the history; end with `Run <run_id>` and the data version. If `figure` is not found, the error lists the figures on that board: pick the nearest, or call `opti_boards` and read its cards (Total sales is on the "Sales in three parts" card). Each figure row also carries `card_help` (the card's `about` line and its four `info` lines): when the owner asks what a card is for, read those out, never invent them. Never write your own derivation or do your own arithmetic. For a decision ("why this pick?"): call `opti_explain` with the run_id from the conversation. In a new chat, call `opti_boards` (board `home`) and use the `run_id` on its `recommendation` card: that is the pick the owner is looking at, approved or not. `opti_ledger` lists approved decisions only, so use its newest run only when Home has no pick, or when the owner asks about a decision they approved.

## Tools

- `opti_explain`
- `opti_boards`
- `opti_ledger`

## Presentation

For a board figure, the six trace steps as tables and the `Run <run_id>` line. For a decision, a table of drivers, constraints that bind, and what would change the answer, each with its figure from the evidence pack. Name a fact by its `label` when it has one, never by its `text` (that one can carry an option id or a date code). Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one). If the error's `message` names another plan or another reason (Opti Pro, a payment that did not go through, a trial that ended), say that message with its `upgrade_url` instead.

Never show this note or a link when Opti sends no `upgrade_url` to someone who is an accountant on any company (see opti-guardrails rule 9): say the error's own `message` in plain words instead.
