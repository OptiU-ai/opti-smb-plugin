---
description: Show my Home board
---

Show Opti's Home board (opti-boards: `opti_boards` with board `home`). It shows the saved figures with their date. Lead with cash today, the chance of going under the cash floor, what is waiting for the owner's yes and Money found. When a decision is waiting, show every waiting row and, under the rows, the line `waiting_total` (its `label`, "If you approve all of these", and its `cents`) with its own `Run <run_id>`; never leave the total out.

If Opti says the saved balance is too old (STALE_INPUT), the board is already on screen: say its date and offer to update it by asking for today's bank balance, never just the refusal.

Figures come only from Opti tool results; write `Run <run_id>` under them. Nothing is committed without the owner's approval.
