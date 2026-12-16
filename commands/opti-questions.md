---
description: What can I ask Opti? Every tool, board and job draft for this company
---

List what this company can ask Opti. Build it from live results, never from a list you remember, so it matches the company's plan, role and kind of business:

1. Call `opti_status`: the plan (`plan_name`), the role and the sector. A plan with no Opti plan yet, or an accountant (view only), gets only what that status allows: do not offer to run, approve, upload or change anything for an accountant.
2. Call `opti_board_catalog`: the boards and cards this company can open (each kind lists the boards it shows on). A board the plan does not include (PLAN_REQUIRED) is left out, or named once as "comes with Opti Pro" when `opti_status` says so.
3. Call `opti_jobs_list`: the job drafts Opti can prepare for this kind of business (`scheduled`, with each job's `name` and `key`). Show them as their own table: job, what it drafts, class. A draft is never sent: the owner sends or does it.

Then show one table per topic, each row a tool or a board from those results with one example question written for this company's own names:

| Topic | What it covers |
|---|---|
| Cash | the 13-week cash forecast, the cash floor, the cash early warning |
| Decisions | running a decision, approving it, the decision ledger, check-backs, the score |
| What-ifs | price, hours, a hire, a purchase, goal seek; a what-if is saved only when the owner keeps it |
| Team | people, the accountant seat, comments |
| Jobs | the job drafts above, and what is waiting |
| Boards | every board from step 2 (`boards` lists each with its one line), the Opti Atlas map of all boards ("Show my Opti Atlas"), pinning a card, sharing a PDF link |
| Explain | "where does this figure come from?" for any board figure, with its six-step trace |

Every question the owner asks you lands on a board: an existing board or tab, or a new "Q:" tab under Financial, Operational or Strategic (`opti_board_catalog` with `question`, then `opti_board_pin` with `area`). Say so once, and end each answer with the link.

Only list a tool or board that appeared in the live results. Write `Run <run_id>` under any figure you quote. Use tables and short lines, and call the product Opti.
