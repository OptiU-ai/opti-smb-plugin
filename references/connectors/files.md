# Files: CSV / XLSX / PDF fallback -> Opti inputs

Money: convert to integer cents (`round(amount*100)`) with the ISO currency. Dates: ISO `YYYY-MM-DD`. Hash customer names to `customer_ref` (sha256, first 16 hex). Drop bank/card numbers, tax IDs and any one person's pay before sending (run `scripts/validate_inputs.py`).

| Opti type (§7.2) | Source field | Opti field |
|---|---|---|
| any | run `python scripts/normalize_csv.py file.csv` | typed rows + header mapping report |
| RevenueSeries | run `python scripts/weekly_series.py rows.json` | weekly series |
| any | run `python scripts/validate_inputs.py payload.json` | PII check before sending |

`source` on every row = `files`.
