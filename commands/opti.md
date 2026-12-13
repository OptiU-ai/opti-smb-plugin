---
description: Status, plan, runs left, next check-back
---

Call `opti_status` and show plan (by its name: `growth` is Opti, `pro` is Opti Pro, `essentials` is Essentials, a plan no longer sold), status, trial end, runs left, next check-backs and top alerts as one table. Name each check-back by its `label` with its due date: the label says which option was approved and when (two approvals of the same decision share a decision name, so the name alone cannot tell them apart). When `runs_unlimited` is true, write runs left as "Unlimited". When `alerts_included` is false, the plan does not have every alert type: Opti has one alert, the cash early warning, and Essentials has none. Show the alerts row when `alerts_top` has an alert, otherwise leave the row out, and either way say the other alerts come with Opti Pro.

Figures come only from Opti tool results. Nothing is committed without the owner's approval.
