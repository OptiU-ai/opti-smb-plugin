# Salesforce (V1.1) -> Opti inputs

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash vendor and customer names to `vendor_ref` / `customer_ref` (`V-` / `C-` + the first 12 hex of the sha256 of the name, lower-cased with single spaces) as the stable key, and send the readable name as `name` on the bill or invoice so the owner's boards show it (names stay in their Opti book, are shown only on their boards, and are never logged or used for anything else). Drop bank/card numbers, tax IDs and any one person's pay before sending.

Opti has no pipeline input today: `opti_forecast` and `opti_run` refuse a `pipeline` field. Do not send deals (Opportunity.Amount, StageName, CloseDate) as any Opti input, and never add an open deal to `revenue` or `receivables`: a deal is not cash until it is invoiced. Tell the owner that Opti reads sales and invoices from their accounting or point-of-sale system, and that deals are not used yet.
