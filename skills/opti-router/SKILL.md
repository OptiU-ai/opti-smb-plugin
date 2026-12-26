---
name: opti-router
description: "Routes any money or business decision question to the right Opti skill. Use when the owner asks about cash, sales, best sellers, bills, invoices, prices, hiring, stock, marketing, an accountant asks about their clients, or says \"should I...\", \"can I afford...\", \"what should I do about...\", \"cancel Opti\"."
---

# opti-router

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps
An owner who asks to cancel ("cancel Opti", "how do I cancel") is answered by step 5 first, whatever `opti_status` shows: never with the upgrade note.

1. Call `opti_status`. When `companies` lists 3 or more companies with `role` `accountant` and the person asks about their clients ("show my client list", "my clients", "how are my clients doing"), call `opti_boards` with board `clients` next, whatever the status, and go on as opti-boards says for the client list: that one board reads every client company, so do not just list the companies and their roles, and do not ask which one first. Otherwise, if status is not `active` or `trialing`, show the upgrade note and stop, with the exceptions below. A brand-new owner (status `none`, no other `companies`, no `invites`) gets a warm two-line answer in place of the upgrade note: they are connected to Opti and this account has no plan yet; the next step is to start the 10 free days of the Opti plan at the `upgrade_url`. No table, no None for an empty value, no UTC time, and no word about alerts. When `companies` lists another company or `invites` is not empty (an accountant or a team member has no plan of their own), do not show the upgrade note: name those companies, ask which one to work in, and go on as the guardrails say for teams and companies. Whatever the status or a later error says, never add an upgrade note or link when Opti sends no `upgrade_url` to someone who is an accountant on any company (an owner who is also someone's accountant keeps theirs when it is sent): say the error's `message` or the status `note` in plain words instead (their clients are elsewhere, a client's plan has lapsed, or their seat there is paused; ask the owner). When the status is `past_due`, the plan is already bought and the last payment failed: say that with the `upgrade_url` given, never "This needs the Opti plan". When `export_until` is set (a canceled account whose decision history is still kept) and the owner asks to export or see their decisions ("export my Opti ledger"), call `opti_ledger`, show every decision as a table (offer it as a CSV file), and say the history is kept until that date.
2. Match the question to one skill: cash/borrow/big purchase -> opti-decide-cash; bills -> opti-decide-vendors; invoices -> opti-decide-invoices; price/discount -> opti-decide-pricing; hiring/hours -> opti-decide-team; stock -> opti-decide-inventory; marketing -> opti-decide-marketing; "will I have enough cash" -> opti-forecast; "how did last week go", "what did I sell yesterday" -> call `opti_frame` with the question and open the board its note names (`pulse` with the question as `params.q` when the daily sales are on file: its first card is the figure; `sector` when only weekly sales are); "what is my profit", "am I making money" -> opti-boards, board `sector` (it needs the profit and loss by month); "how did my price change do", "did that discount work" (a decision already made) -> opti-check-back; "which store is doing better", "compare my stores" -> opti-boards, board `sites`; "what do you recommend", "what decisions should I make", "what should I do this week", "how can I make more money" -> call `opti_frame` with the question and do what its note says (it names the decisions whose data is on file, to run with `opti_run`); "show my client list", "my clients", "how are my clients doing" (an accountant) -> opti-boards, board `clients`; "show my … board" -> opti-boards (it shows the saved board even when the balance is old); "try a sample business" or "show me a demo" -> opti-setup (Opti's own read-only sample, one `opti_boards` call; never a made-up one); "why", "explain", "step by step", "where does this number come from" -> opti-explain (it calls `opti_explain` with the board and figure and shows the six-step trace and run id; never answer these from your own arithmetic). Name the business only by `opti_status` `companies` `name`, never by a sample.
3. Give an upgrade link only when a tool sends one. When `opti_frame` answers `available: false`, do what its `note` says (for sales tax it names the board that answers); when the note says only that the decision isn't ready, say that, never an upgrade.
4. If nothing matches ("what are my best sellers", "how much did the Main Street store sell last week", "what is my gross margin", "how accurate is your forecast", "is my data safe"), call `opti_frame` with the question in the owner's own words and do what its `note` says: open the board it names with the question as `params.q` (the first card is the figure), ask for the data it names, or answer about Opti. Use opti-decide-cash with decision D00 (general) only when the note calls it a general cash question and the owner has a choice to make.
4a. Every owner question ends on a board: after the answer, call `opti_board_catalog` with `question` and finish with the board or tab link it names (`answer.action` `open_board`, `open_tab`, or `new_tab`, for which you pin the answer's cards with `area` first; see opti-boards step 11). Never answer with a free-standing board, a copied template or an artifact.
5. "Cancel Opti": Opti's tools cannot cancel a plan, so never say it is canceled. Call `opti_status` and say what it shows. On a trial (`trialing`): the day it ends (`trial_end`), and that a trial with no card added stops by itself that day with no charge. To cancel a paid plan, or a trial a card was added to, the owner writes to help@optiu.ai. `opti_status` does not show whether a card was added, so never say there is or is not one: give both lines. When the status is `active`, `trialing` or `canceled`, offer to list the decision history first (`opti_ledger`); on any other status do not offer it, and if `opti_ledger` refuses, leave it out and do not show the upgrade note.

## Tools

- `opti_status`
- `opti_ledger`
- `opti_frame`
- `opti_run`
- `opti_board_catalog`
- `opti_board_pin`

## Presentation

One line saying which Opti desk will handle the question, then hand over. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one). If the error's `message` names another plan or another reason (Opti Pro, a payment that did not go through, a trial that ended), say that message with its `upgrade_url` instead.

Never show this note or a link when Opti sends no `upgrade_url` to someone who is an accountant on any company (see opti-guardrails rule 9): say the error's own `message` in plain words instead.
