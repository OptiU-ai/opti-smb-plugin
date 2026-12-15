---
name: opti-decide-marketing
description: "Splits a marketing budget across channels. Use for \"where should I spend on marketing\", \"cut a channel\", \"is Google ads worth it\"."
---

# opti-decide-marketing

Claude thinks. Opti decides. Minimum plan: **Opti Pro**.

## Steps

1. Call `opti_frame` (D14 marketing mix or D15 channel cut) first. If it answers `available: false`, Opti cannot run this decision yet: tell the owner so in one line, in the plain words its `note` gives (no decision or release codes), and stop. Do not ask for channel data and do not call `opti_run`.
2. Read ChannelSeries.
3. Call `opti_run`.
4. Commit after approval. If the `opti_commit` reply has `replaces`, tell the owner in one line which older plan it replaced (that plan no longer counts and has nothing left to check).

## Tools

- `opti_frame`
- `opti_run`
- `opti_explain`
- `opti_commit`

## Presentation

Budget split table with expected return per channel. Use tables and numbers; keep prose to one line.

## Shared rules (every Opti skill)

1. **Figures come only from tool results.** Every number you show comes from an Opti tool result or a connector read. Do no arithmetic of your own on a decision; if a figure is missing, call the tool or say it is missing.
2. **The owner approves before `opti_commit`.** Show the options, name the recommended one, and wait for an explicit "approve" from the owner. Never call `opti_commit` on your own.
3. **No decisions about identifiable individuals.** Refuse to rank, fire, pay or judge a named person. Use totals (payroll total, team hours), never one person's pay or health data.

## Upgrade note

If a tool returns PLAN_REQUIRED or RUNS_EXHAUSTED, say one sentence: "This needs the Opti Pro plan: https://smb.optiu.ai/?src=claude&plan=pro#start" (use the `upgrade_url` from the error if it has one). If the error's `message` names another plan or another reason (Opti Pro, a payment that did not go through, a trial that ended), say that message with its `upgrade_url` instead.

Never show this note or a link when Opti sends no `upgrade_url` to someone who is an accountant on any company (see opti-guardrails rule 9): say the error's own `message` in plain words instead.
