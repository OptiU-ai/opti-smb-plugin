---
name: opti-decide-cash
description: "Decides pay, defer, borrow, hold or a big purchase. Use for \"should I borrow\", \"can I afford a new van\", \"keep or spend the cash\", \"what is a safe cash floor\"."
---

# opti-decide-cash

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Call `opti_frame` with the question and the `decision_id` it is about (D01 cash floor, D02 borrow/hold, D03 big purchase, D00 otherwise).
2. Collect every item in `missing[]` from connectors or the owner. When the owner has none (no open invoices, no open bills), send that kind as an empty list `[]`.
   When the question is about something that will happen whatever the owner chooses ("my rent goes up in March, how bad is it?", "my barber is leaving"), ask what it changes and when the money moves, and send each amount in the week it is paid or received (a monthly rent rise is the full month's rise in the week the rent is paid) in `constraints` as `expected_change_cents_by_week`, never as an option. Lead the answer with the run's note about it: the odds and the cash after 13 weeks, before and after. When the change keeps going after the 13 weeks (a rent rise does), also say what it adds up to over a year from the owner's own figure ($1,200 a month is $14,400 a year), and that Opti's odds cover only the 13 weeks. When the owner only asked how bad it is, answer that first; the recommended option comes after, as something they could do about it, never as the answer.
3. Call `opti_run` (uses 1 run). For "what if" changes use `opti_adjust` (free within 24 h).
4. Call `opti_explain` on the run.
5. Ask the owner to approve one option; only then call `opti_commit` with approver = the owner. If the `opti_commit` reply has `replaces`, tell the owner in one line which older plan it replaced (that plan no longer counts and has nothing left to check).

When the owner states a setting (a credit line and its rate, a purchase price, a cost to cut, team hours, a hire cost, how many invoices they can chase), send it in `constraints` under the exact name and unit in the plugin's `references/settings.md` file (`../../references/settings.md` from this skill's folder). Opti ignores a name it does not know and uses its own default, so never guess one.

## Tools

- `opti_frame`
- `opti_run`
- `opti_adjust`
- `opti_explain`
- `opti_commit`

## Presentation

A ranked table: option, odds below floor, expected cost, recommended mark. Then the three drivers from the evidence pack and an Approve prompt. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one). If the error's `message` names another plan or another reason (Opti Pro, a payment that did not go through, a trial that ended), say that message with its `upgrade_url` instead.

Never show this note or a link when Opti sends no `upgrade_url` to someone who is an accountant on any company (see opti-guardrails rule 9): say the error's own `message` in plain words instead.
