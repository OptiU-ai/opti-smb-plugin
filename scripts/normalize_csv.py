"""Normalize an owner's CSV or XLSX export into typed rows (integer cents, ISO dates).

Stdlib only, no network. Usage: ``python normalize_csv.py file.csv|file.xlsx [--currency USD]``.
An XLSX file is read from its first sheet (zip + XML, no third-party library); Excel date serials are converted.
Prints JSON ``{"rows": [...], "mapping": {...}, "unmapped": [...], "errors": [...]}``.
Money is integer cents; amounts are parsed with Decimal and rounded half-up to 2 dp before scaling.
"""
from __future__ import annotations

import csv
import io
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from typing import Any

#: canonical field -> header aliases (lower-case, non-alphanumerics stripped)
ALIASES: dict[str, tuple[str, ...]] = {
    "date": ("date", "txndate", "transactiondate", "postingdate", "posted", "invoicedate", "issueddate", "billdate"),
    "due_date": ("duedate", "due", "paymentdue"),
    "amount": ("amount", "total", "amountdue", "balance", "openbalance", "gross", "value", "netamount"),
    "description": ("description", "memo", "details", "narrative", "name"),
    "vendor_ref": ("vendor", "supplier", "payee"),
    "customer_ref": ("customer", "client", "payer"),
    "id": ("id", "number", "invoiceno", "invoicenumber", "billno", "ref", "reference", "num"),
    "account": ("account", "accountname", "gl", "category"),
    "currency": ("currency", "ccy"),
}
_DATE_FORMATS = ("%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y", "%m/%d/%y", "%d-%b-%Y", "%b %d, %Y", "%Y/%m/%d")


def _key(h: str) -> str:
    return re.sub(r"[^a-z0-9]", "", h.lower())


def map_headers(headers: list[str]) -> tuple[dict[str, str], list[str]]:
    """Return ({canonical: original header}, [unmapped headers])."""
    mapping: dict[str, str] = {}
    unmapped: list[str] = []
    for h in headers:
        k = _key(h)
        hit = next((c for c, al in ALIASES.items() if k in al and c not in mapping), None)
        if hit:
            mapping[hit] = h
        else:
            unmapped.append(h)
    return mapping, unmapped


def parse_cents(raw: str) -> int:
    """Parse '1,234.56', '(12.00)', '$-3', '-€4.5' to integer cents. Raises ValueError."""
    s = raw.strip()
    neg = s.startswith("(") and s.endswith(")")
    if not re.fullmatch(r"[+\-]?(\d+\.?\d*|\.\d+)[eE][+\-]?\d{1,3}", s):  # Excel exponent form stays whole
        s = re.sub(r"[^0-9.\-]", "", s)
    if s in ("", "-", "."):
        raise ValueError(f"not an amount: {raw!r}")
    try:
        d = Decimal(s).quantize(Decimal("0.01"), ROUND_HALF_UP)
    except InvalidOperation as e:
        raise ValueError(f"not an amount: {raw!r}") from e
    if not d.is_finite() or abs(d) > Decimal(10) ** 13:
        raise ValueError(f"not an amount: {raw!r}")
    cents = int(d * 100)
    return -abs(cents) if neg else cents


def parse_date(raw: str) -> str:
    """Parse common date formats to ISO YYYY-MM-DD. Raises ValueError."""
    s = raw.strip()
    if re.fullmatch(r"\d{4,5}(\.\d+)?", s):  # Excel date serial (1900 system)
        return (date(1899, 12, 30) + timedelta(days=int(float(s)))).isoformat()
    for f in _DATE_FORMATS:
        try:
            return datetime.strptime(s, f).date().isoformat()
        except ValueError:
            continue
    try:
        return date.fromisoformat(s[:10]).isoformat()
    except ValueError as e:
        raise ValueError(f"not a date: {raw!r}") from e


def normalize(text: str, currency: str = "USD") -> dict[str, Any]:
    """Normalize CSV text. Returns rows, header mapping, unmapped headers and per-row errors."""
    reader = csv.DictReader(io.StringIO(text))
    mapping, unmapped = map_headers(list(reader.fieldnames or []))
    rows: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []
    for n, rec in enumerate(reader, start=2):
        row: dict[str, Any] = {}
        try:
            for canon, header in mapping.items():
                v = (rec.get(header) or "").strip()
                if not v:
                    continue
                if canon == "amount":
                    row["amount_cents"] = parse_cents(v)
                elif canon in ("date", "due_date"):
                    row[canon] = parse_date(v)
                else:
                    row[canon] = v
        except ValueError as e:
            errors.append({"line": n, "error": str(e)})
            continue
        row.setdefault("currency", currency.upper())
        if row.keys() - {"currency"}:
            rows.append(row)
    return {"rows": rows, "mapping": mapping, "unmapped": unmapped, "errors": errors}


_NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
_RNS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


_MAX_COLS = 16384  # Excel's last column, XFD


def _col(ref: str) -> int:
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group(0):  # type: ignore[union-attr]
        n = n * 26 + ord(ch) - 64
        if n > _MAX_COLS:
            raise ValueError(f"cell reference {ref[:12]!r} is past Excel's last column (XFD)")
    return n - 1


def xlsx_to_csv(path: str) -> str:
    """The first worksheet of an XLSX file as CSV text (values only)."""
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        shared: list[str] = []
        if "xl/sharedStrings.xml" in names:
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(f"{_NS}si"):
                shared.append("".join(t.text or "" for t in si.iter(f"{_NS}t")))
        sheet = "xl/worksheets/sheet1.xml"
        if sheet not in names:
            sheet = sorted(n for n in names if n.startswith("xl/worksheets/") and n.endswith(".xml"))[0]
        root = ET.fromstring(z.read(sheet))
    out = io.StringIO()
    w = csv.writer(out)
    for r in root.iter(f"{_NS}row"):
        vals: dict[int, str] = {}
        for c in r.iter(f"{_NS}c"):
            t = c.get("t", "n")
            v = c.find(f"{_NS}v")
            if t == "s" and v is not None:
                try:
                    txt = shared[int(v.text or 0)]
                except (IndexError, ValueError) as e:
                    raise ValueError(f"bad shared-string reference {v.text!r} in {sheet}") from e
            elif t == "inlineStr":
                txt = "".join(x.text or "" for x in c.iter(f"{_NS}t"))
            else:
                txt = v.text or "" if v is not None else ""
            vals[_col(c.get("r", "A1")) if c.get("r") else len(vals)] = txt
        if vals:
            w.writerow([vals.get(i, "") for i in range(max(vals) + 1)])
    return out.getvalue()


def main(argv: list[str]) -> int:
    """CLI entry point."""
    if not argv:
        print(__doc__)
        return 2
    cur = argv[argv.index("--currency") + 1] if "--currency" in argv else "USD"
    if zipfile.is_zipfile(argv[0]):
        text = xlsx_to_csv(argv[0])
    else:
        with open(argv[0], encoding="utf-8-sig", newline="") as fh:
            text = fh.read()
    print(json.dumps(normalize(text, cur), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
