"""Roll daily transactions up to a weekly RevenueSeries for the Opti forecaster.

Stdlib only, no network. Input: JSON list of ``{"date": "YYYY-MM-DD", "amount_cents": int}`` (e.g. the ``rows``
from normalize_csv.py). Output: ``{"week_start": [...], "amount_cents": [...], "currency": "USD"}``; weeks with no
sales appear as 0 so the series has no gaps. Usage: ``python weekly_series.py rows.json [--week-start mon|sun]``.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from datetime import date, timedelta
from typing import Any, Iterable


def week_of(d: date, week_start: str = "mon") -> date:
    """First day of the week containing ``d`` (Monday or Sunday start)."""
    offset = d.weekday() if week_start == "mon" else (d.weekday() + 1) % 7
    return d - timedelta(days=offset)


def weekly(rows: Iterable[dict[str, Any]], week_start: str = "mon", currency: str = "USD") -> dict[str, Any]:
    """Sum ``amount_cents`` per week; fill empty weeks with 0. Integer cents in, integer cents out."""
    if week_start not in ("mon", "sun"):
        raise ValueError("week_start must be 'mon' or 'sun'")
    totals: dict[date, int] = defaultdict(int)
    for r in rows:
        amt = r["amount_cents"]
        if not isinstance(amt, int) or isinstance(amt, bool):
            raise ValueError("amount_cents must be an integer")
        totals[week_of(date.fromisoformat(r["date"]), week_start)] += amt
    if not totals:
        return {"week_start": [], "amount_cents": [], "currency": currency}
    w, last = min(totals), max(totals)
    weeks: list[date] = []
    while w <= last:
        weeks.append(w)
        w += timedelta(days=7)
    return {"week_start": [x.isoformat() for x in weeks], "amount_cents": [totals.get(x, 0) for x in weeks],
            "currency": currency}


def main(argv: list[str]) -> int:
    """CLI entry point."""
    if not argv:
        print(__doc__)
        return 2
    ws = argv[argv.index("--week-start") + 1] if "--week-start" in argv else "mon"
    with open(argv[0], encoding="utf-8") as fh:
        data = json.load(fh)
    rows = data["rows"] if isinstance(data, dict) else data
    print(json.dumps(weekly([r for r in rows if "date" in r and "amount_cents" in r], ws), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
