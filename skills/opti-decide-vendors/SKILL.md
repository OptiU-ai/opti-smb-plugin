---
name: opti-decide-vendors
description: "Plans bills: which to pay when, duplicates, vendor price creep. Use for \"which bills should I pay\", \"can I delay this bill\", \"am I paying twice\", \"vendor raised prices\"."
---

# opti-decide-vendors

Claude thinks. Opti decides. Minimum plan: **Opti**.

## Steps

1. Get the open bills as `payables`: from the books connected in Claude, else from the owner's file (opti-file-intake); the ones saved already are used as they are.
2. Call `opti_frame` with `decision_id` D05 then `opti_run` (D05). On Opti and Opti Pro the pay-timing optimizer builds the plan (an older Essentials account gets options scored by the forecaster only).
3. Call `opti_explain` on the run. If its `summary_facts` has `held_duplicates`, tell the owner which bill Opti held as a possible duplicate (that fact's `label`, or the Bills board's `held_bill_words`, which name it by vendor, amount and due date; never the bill ids in its `text` or in `held_bill_ids`) and that the plan does not pay it until they tell you it is a real bill, not one sent twice; if the fact is absent, say Opti found no duplicate in the bills sent. A vendor's price rise is on the Bills board (`opti_boards`, board `vendors`), not in the run. The run's `tripwires` are the rules Opti watches after approval, not findings: never present one as something that happened, and call them alerts, never tripwires.
4. Commit only after the owner approves. If the `opti_commit` reply has `replaces`, tell the owner in one line which older plan it replaced (that plan no longer counts and has nothing left to check).
5. A bill Opti holds as a possible duplicate stays out of the plan and the totals. When the owner says it is a real bill (two deliveries, not one bill sent twice), send that bill again as `payables` with the same `id` and `not_duplicate: true`, on `opti_forecast` with `add_to_saved` naming `payables`. Opti then counts it and plans to pay it. Never set `not_duplicate` unless the owner said so. Opti keeps the confirmation while the same bill (same `id`, vendor and amount) is in later exports, so it is said once. If the owner takes it back, send the bill with `not_duplicate: false`.

When the owner states a setting (a credit line and its rate, a purchase price, a cost to cut, team hours, a hire cost, how many invoices they can chase), send it in `constraints` under the exact name and unit in the plugin's `references/settings.md` file (`../../references/settings.md` from this skill's folder). Opti ignores a name it does not know and uses its own default, so never guess one.

## Tools

- `opti_forecast`
- `opti_frame`
- `opti_run`
- `opti_explain`
- `opti_commit`
- `opti_boards`

## Presentation

The Bills board: bill, due date, pay date, reason. The alerts Opti will watch listed underneath. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti plan: https://smb.optiu.ai/?src=claude&plan=growth#start" (use the `upgrade_url` from the error if it has one). If the error's `message` names another plan or another reason (Opti Pro, a payment that did not go through, a trial that ended), say that message with its `upgrade_url` instead.

Never show this note or a link when Opti sends no `upgrade_url` to someone who is an accountant on any company (see opti-guardrails rule 9): say the error's own `message` in plain words instead.
