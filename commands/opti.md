---
description: Status, plan, runs left, next check-back
---

Call `opti_status`.

No plan yet: when `status` is `none` and `upgrade_url` is set (a brand-new owner, or an account with no plan), do not show a table. Answer warmly in two short lines: they are connected to Opti and this account has no plan yet; the next step is to start the 10 free days of the Opti plan at the `upgrade_url`. Say nothing about alerts, check-backs or runs. When `invites` or other `companies` are listed, name them and ask which one to work in instead (as opti-router says). Any other status without a plan (`canceled`, `trial_ended`, `past_due`) gets one line saying the status in words with its `upgrade_url`, as opti-router says.

On a plan (`active` or `trialing`), show plan (by its name: `growth` is Opti, `pro` is Opti Pro, `essentials` is Essentials, a plan no longer sold), status, trial end, runs left, next check-backs and top alerts as one table. Name each check-back by its `label` with its due date: the label says which option was approved and when (two approvals of the same decision share a decision name, so the name alone cannot tell them apart). When `runs_unlimited` is true, write runs left as "Unlimited". When `alerts_included` is false, the plan does not have every alert type: Opti has one alert, the cash early warning, and Essentials (no longer sold) has none. Show the alerts row when `alerts_top` has an alert, otherwise leave the row out, and either way say the other alerts come with Opti Pro.

Every status answer: never write None, null or an empty cell. Leave out a row that has no value (no trial end on a paid plan, no check-backs yet), or say it in words ("not started"). Write dates the owner's way ("Dec 14"), never as 2026-12-14 or with a UTC time, and do not add an "as of" time line.

Figures come only from Opti tool results. Nothing is committed without the owner's approval.
