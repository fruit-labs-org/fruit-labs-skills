#!/usr/bin/env python3
"""Check an invoice JSON for arithmetic and required-field gaps.

Read-only. Not tax advice: field lists are a development checklist; confirm with a
qualified accountant or tax adviser for the jurisdiction.

Usage:
    python3 invoice_check.py invoice.json [--profile in-gst|my-sst|generic]

Invoice JSON shape (minimal):
{
  "number": "INV/26-27/0001", "date": "2026-12-18", "currency": "INR",
  "seller": {"name": "...", "address": "...", "tax_id": "..."},
  "buyer":  {"name": "...", "address": "...", "tax_id": "...", "state_code": "29"},
  "place_of_supply": "29-Karnataka", "reverse_charge": false,
  "lines": [{"description": "...", "hsn": "8471", "qty": "2", "unit": "NOS",
             "unit_price": "100.00", "discount": "0", "tax_rate": "18",
             "tax_amount": "36.00", "line_total": "236.00"}],
  "totals": {"taxable": "200.00", "tax": "36.00", "round_off": "0.00", "grand_total": "236.00"}
}
Money values must be strings (never floats). Exit 1 on any ERROR.
"""
import json
import re
import sys
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

CENT = Decimal("0.01")

PROFILES = {
    "generic": {
        "invoice": ["number", "date", "currency"],
        "seller": ["name", "address"],
        "buyer": ["name"],
        "line": ["description", "qty", "unit_price"],
    },
    # India GST tax invoice (CGST Rules, rule 46) - development checklist only
    "in-gst": {
        "invoice": ["number", "date", "currency", "place_of_supply", "reverse_charge"],
        "seller": ["name", "address", "tax_id"],          # tax_id = GSTIN
        "buyer": ["name", "address"],                     # GSTIN if registered
        "line": ["description", "hsn", "qty", "unit", "unit_price", "tax_rate", "tax_amount"],
    },
    # Malaysia SST invoice - development checklist only
    "my-sst": {
        "invoice": ["number", "date", "currency"],
        "seller": ["name", "address", "tax_id"],          # tax_id = SST registration no.
        "buyer": ["name", "address"],
        "line": ["description", "qty", "unit_price", "tax_rate", "tax_amount"],
    },
}


def dec(value, where, errors):
    if isinstance(value, float):
        errors.append(f"{where}: float money value {value!r}; use a string")
    try:
        return Decimal(str(value))
    except (InvalidOperation, TypeError):
        errors.append(f"{where}: not a number: {value!r}")
        return Decimal("0")


def money(x):
    return x.quantize(CENT, rounding=ROUND_HALF_UP)


def check(inv, profile):
    errors, warns = [], []
    p = PROFILES[profile]
    for k in p["invoice"]:
        if inv.get(k) in (None, ""):
            errors.append(f"missing invoice.{k}")
    for party in ("seller", "buyer"):
        for k in p[party]:
            if not inv.get(party, {}).get(k):
                errors.append(f"missing {party}.{k}")

    if profile == "in-gst":
        num = str(inv.get("number", ""))
        if len(num) > 16 or not re.fullmatch(r"[A-Za-z0-9/-]*", num):
            errors.append("invoice number: max 16 chars, only letters, digits, '-' and '/' (rule 46(b))")
        gstin = inv.get("seller", {}).get("tax_id", "")
        if gstin and not re.fullmatch(r"\d{2}[A-Z]{5}\d{4}[A-Z][1-9A-Z]Z[0-9A-Z]", gstin):
            warns.append("seller GSTIN does not match the 15-character pattern")
        if not inv.get("buyer", {}).get("tax_id"):
            warns.append("buyer has no GSTIN: B2C rules apply (check the unregistered-recipient value threshold)")

    taxable_sum = Decimal("0")
    tax_sum = Decimal("0")
    for i, line in enumerate(inv.get("lines", []), 1):
        for k in p["line"]:
            if line.get(k) in (None, ""):
                errors.append(f"line {i}: missing {k}")
        qty = dec(line.get("qty", "0"), f"line {i} qty", errors)
        price = dec(line.get("unit_price", "0"), f"line {i} unit_price", errors)
        disc = dec(line.get("discount", "0"), f"line {i} discount", errors)
        rate = dec(line.get("tax_rate", "0"), f"line {i} tax_rate", errors)
        taxable = money(qty * price - disc)
        expected_tax = money(taxable * rate / 100)
        if "tax_amount" in line:
            got = dec(line["tax_amount"], f"line {i} tax_amount", errors)
            if got != expected_tax:
                errors.append(f"line {i}: tax_amount {got} != {expected_tax} (taxable {taxable} x {rate}%)")
        if "line_total" in line:
            got = dec(line["line_total"], f"line {i} line_total", errors)
            if got != taxable + expected_tax:
                errors.append(f"line {i}: line_total {got} != {taxable + expected_tax}")
        if profile == "in-gst":
            hsn = str(line.get("hsn", ""))
            if hsn and not re.fullmatch(r"\d{4}|\d{6}|\d{8}", hsn):
                warns.append(f"line {i}: HSN/SAC '{hsn}' should be 4, 6 or 8 digits per turnover rule")
        taxable_sum += taxable
        tax_sum += expected_tax

    if not inv.get("lines"):
        errors.append("no lines")
    t = inv.get("totals", {})
    if t:
        if "taxable" in t and dec(t["taxable"], "totals.taxable", errors) != taxable_sum:
            errors.append(f"totals.taxable {t['taxable']} != sum of lines {taxable_sum}")
        if "tax" in t and dec(t["tax"], "totals.tax", errors) != tax_sum:
            errors.append(f"totals.tax {t['tax']} != sum of lines {tax_sum}")
        ro = dec(t.get("round_off", "0"), "totals.round_off", errors)
        if abs(ro) >= Decimal("1"):
            warns.append(f"round_off {ro} is 1.00 or more; check rounding rule")
        if "grand_total" in t:
            gt = dec(t["grand_total"], "totals.grand_total", errors)
            if gt != taxable_sum + tax_sum + ro:
                errors.append(f"grand_total {gt} != taxable + tax + round_off = {taxable_sum + tax_sum + ro}")
    else:
        errors.append("missing totals")
    return errors, warns


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    profile = "generic"
    if "--profile" in argv:
        profile = argv[argv.index("--profile") + 1]
        if profile not in PROFILES:
            print(f"unknown profile {profile}; use one of {sorted(PROFILES)}")
            return 2
    with open(argv[1], encoding="utf-8") as fh:
        inv = json.load(fh)
    errors, warns = check(inv, profile)
    for e in errors:
        print("ERROR:", e)
    for w in warns:
        print("WARN: ", w)
    print(f"\nprofile={profile}: {len(errors)} error(s), {len(warns)} warning(s)")
    print("Checklist only - confirm requirements with a qualified accountant or tax adviser.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
