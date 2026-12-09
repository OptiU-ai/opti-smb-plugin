"""Reject PII in an Opti tool payload before it is sent (second line of defence after the engine's A4 check).

Stdlib only, no network. Checks key names and string values for bank/card numbers, SSN/EIN/tax IDs, IBANs,
a named individual's pay and health data. Findings give the JSON path and the reason, never the value.
Also checks that ``*_cents`` fields are integers. Usage: ``python validate_inputs.py payload.json``;
exit code 0 = clean, 1 = rejected.
"""
from __future__ import annotations

import json
import re
import sys
from typing import Any

DENY_KEYS: dict[str, str] = {
    "ssn": "tax id", "socialsecurity": "tax id", "ein": "tax id", "taxid": "tax id", "tin": "tax id", "itin": "tax id",
    "accountnumber": "bank account", "routingnumber": "bank account", "iban": "bank account", "swift": "bank account",
    "bic": "bank account", "sortcode": "bank account", "cardnumber": "card number", "pan": "card number",
    "cvv": "card number", "cvc": "card number", "salary": "individual pay", "employeepay": "individual pay",
    "wage": "individual pay", "hourlyrate": "individual pay", "employeename": "individual", "employee": "individual",
    "dob": "personal data", "dateofbirth": "personal data", "diagnosis": "health data", "medical": "health data",
    "health": "health data", "icd10": "health data",
}
# Deny entries long enough to match safely as substrings ("bank_account_number", "employee_ssn").
_CONTAINS: dict[str, str] = {d: r for d, r in DENY_KEYS.items() if len(d) >= 5}
_SSN = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
_EIN = re.compile(r"\b\d{2}-\d{7}\b")
_IBAN = re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b")
_DIGITS = re.compile(r"\b(?:\d[ -]?){13,19}\b")


def _luhn(num: str) -> bool:
    d = [int(c) for c in num if c.isdigit()]
    s = 0
    for i, x in enumerate(reversed(d)):
        if i % 2:
            x *= 2
            x -= 9 if x > 9 else 0
        s += x
    return len(d) >= 13 and s % 10 == 0


def _norm(k: str) -> str:
    return re.sub(r"[^a-z0-9]", "", k.lower())


def scan(payload: Any, path: str = "$") -> list[dict[str, str]]:
    """Return findings ``[{"path", "reason"}]`` for every PII key or value in ``payload``."""
    out: list[dict[str, str]] = []
    if isinstance(payload, dict):
        for k, v in payload.items():
            p = f"{path}.{k}"
            nk = _norm(str(k))
            reason = DENY_KEYS.get(nk) or next(
                (r for d, r in _CONTAINS.items() if d in nk), None)
            if reason:
                out.append({"path": p, "reason": reason})
                continue
            if str(k).endswith("_cents") and (not isinstance(v, int) or isinstance(v, bool)):
                out.append({"path": p, "reason": "money must be integer cents"})
            out.extend(scan(v, p))
    elif isinstance(payload, list):
        for i, v in enumerate(payload):
            out.extend(scan(v, f"{path}[{i}]"))
    elif isinstance(payload, str):
        if _SSN.search(payload):
            out.append({"path": path, "reason": "tax id"})
        elif _EIN.search(payload):
            out.append({"path": path, "reason": "tax id"})
        elif _IBAN.search(payload):
            out.append({"path": path, "reason": "bank account"})
        elif any(_luhn(m.group()) for m in _DIGITS.finditer(payload)):
            out.append({"path": path, "reason": "card number"})
    return out


def main(argv: list[str]) -> int:
    """CLI entry point."""
    if not argv:
        print(__doc__)
        return 2
    with open(argv[0], encoding="utf-8") as fh:
        findings = scan(json.load(fh))
    print(json.dumps({"ok": not findings, "rejected": findings}, indent=2))
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
