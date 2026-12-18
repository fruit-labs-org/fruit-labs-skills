#!/usr/bin/env python3
"""Build a Markdown quotation from a service catalogue and a selection (JSON).

Stdlib only. Python 3.8+. Money maths uses Decimal, rounded half-up to 2 places.

Usage:
  python3 build_quote.py catalogue.json selection.json            # print to stdout
  python3 build_quote.py catalogue.json selection.json --tax-rate 18
  python3 build_quote.py catalogue.json selection.json --out quote.md   # refuses to overwrite
  python3 build_quote.py catalogue.json selection.json --out quote.md --overwrite

The tax rate is NOT looked up anywhere. The user supplies it (--tax-rate or
selection.tax.rate_percent) after confirming it with their accountant. With no
rate, the quote shows totals "excluding tax" and a "tax as applicable" line.

Exit codes: 0 ok, 1 bad input, 2 output file exists (no --overwrite).
"""
import argparse
import json
import os
import sys
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

CENT = Decimal("0.01")

PAYMENT_PRESETS = {
    "advance": [("100% on acceptance, before work starts", 100)],
    "split-50-50": [("On acceptance (advance)", 50), ("On delivery, before source files are released", 50)],
    "milestone-40-30-30": [
        ("On acceptance (advance)", 40),
        ("On approval of milestone 1", 30),
        ("On final delivery, before source files are released", 30),
    ],
    "on-delivery": [("100% on delivery, before source files are released", 100)],
}


class QuoteError(Exception):
    pass


def num(value):
    """Plain number text without exponent: 10 -> '10', 12.50 -> '12.5'."""
    text = format(value.normalize(), "f")
    return text

def money(value):
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


def dec(value, field):
    try:
        d = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise QuoteError("'%s' is not a number: %r" % (field, value))
    if d < 0:
        raise QuoteError("'%s' must not be negative: %r" % (field, value))
    return d


def fmt(amount, cur):
    s = "{:,.2f}".format(amount)
    return "%s %s" % (cur, s) if cur else s


def load_json(path):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        raise QuoteError("file not found: %s" % path)
    except json.JSONDecodeError as exc:
        raise QuoteError("invalid JSON in %s: %s" % (path, exc))


def build_lines(catalogue, selection):
    index = {}
    for item in catalogue.get("items", []):
        if "id" not in item or "unit_price" not in item:
            raise QuoteError("every catalogue item needs 'id' and 'unit_price'")
        index[item["id"]] = item
    picked = selection.get("items") or []
    if not picked:
        raise QuoteError("selection.items is empty")
    lines = []
    for pick in picked:
        item = index.get(pick.get("id"))
        if item is None:
            raise QuoteError("selection id %r not in catalogue" % pick.get("id"))
        qty = dec(pick.get("qty", 1), "qty")
        price = dec(pick.get("unit_price", item["unit_price"]), "unit_price")
        lines.append({
            "name": item.get("name", item["id"]),
            "desc": pick.get("note") or item.get("description", ""),
            "unit": item.get("unit", "item"),
            "qty": qty,
            "price": price,
            "amount": money(qty * price),
        })
    return lines


def payment_plan(selection):
    plan = selection.get("payment_plan", "split-50-50")
    if isinstance(plan, str):
        if plan not in PAYMENT_PRESETS:
            raise QuoteError("unknown payment_plan %r; use one of %s or a list"
                             % (plan, ", ".join(sorted(PAYMENT_PRESETS))))
        return [(label, Decimal(p)) for label, p in PAYMENT_PRESETS[plan]]
    stages = [(s["label"], dec(s["percent"], "percent")) for s in plan]
    total = sum(p for _, p in stages)
    if total != 100:
        raise QuoteError("payment_plan percents add up to %s, not 100" % total)
    return stages


def compute(catalogue, selection, tax_rate_arg):
    lines = build_lines(catalogue, selection)
    subtotal = money(sum(l["amount"] for l in lines))

    disc = selection.get("discount") or {}
    discount = Decimal("0")
    disc_label = ""
    if disc:
        value = dec(disc.get("value", 0), "discount.value")
        if disc.get("type") == "percent":
            if value > 100:
                raise QuoteError("discount percent > 100")
            discount = money(subtotal * value / 100)
            disc_label = "Discount (%s%%)" % num(value)
        else:
            discount = money(value)
            disc_label = "Discount"
        if disc.get("reason"):
            disc_label += " - " + disc["reason"]
        if discount > subtotal:
            raise QuoteError("discount is larger than the subtotal")
    taxable = subtotal - discount

    tax_cfg = selection.get("tax") or {}
    rate = tax_rate_arg if tax_rate_arg is not None else tax_cfg.get("rate_percent")
    tax_label = tax_cfg.get("label", "Tax (GST/VAT/sales tax)")
    if rate is None:
        tax = None
        total = taxable
    else:
        rate = dec(rate, "tax rate")
        tax = money(taxable * rate / 100)
        total = taxable + tax
        tax_label = "%s @ %s%%" % (tax_label, num(rate))

    stages = payment_plan(selection)
    schedule, running = [], Decimal("0")
    for i, (label, pct) in enumerate(stages):
        if i == len(stages) - 1:
            amt = total - running  # last stage absorbs rounding so the sum is exact
        else:
            amt = money(total * pct / 100)
        running += amt
        schedule.append((label, pct, amt))
    return {
        "lines": lines, "subtotal": subtotal, "discount": discount,
        "disc_label": disc_label, "taxable": taxable, "tax": tax,
        "tax_label": tax_label, "total": total, "schedule": schedule,
    }


def render(catalogue, selection, r):
    cur = selection.get("currency_label") or catalogue.get("currency_label", "")
    t = selection.get("terms", {})
    rounds = t.get("revision_rounds_included", 2)
    out = []
    add = out.append
    add("# Quotation %s" % selection.get("quote_no", "<quote-no>"))
    add("")
    add("- Prepared for: %s" % selection.get("client", "<client>"))
    add("- Prepared by: %s" % catalogue.get("provider", "<provider>"))
    add("- Date: %s" % selection.get("date", "<YYYY-MM-DD>"))
    add("- Valid for: %s days from the date above" % t.get("validity_days", 30))
    if selection.get("project"):
        add("- Project: %s" % selection["project"])
    add("")
    add("## Scope and price")
    add("")
    add("| # | Item | Qty | Unit price | Amount |")
    add("|---|---|---:|---:|---:|")
    for i, l in enumerate(r["lines"], 1):
        name = l["name"] + (" - " + l["desc"] if l["desc"] else "")
        add("| %d | %s | %s %s | %s | %s |" % (
            i, name, num(l["qty"]), l["unit"], fmt(l["price"], cur), fmt(l["amount"], cur)))
    add("")
    add("| | Amount |")
    add("|---|---:|")
    add("| Subtotal | %s |" % fmt(r["subtotal"], cur))
    if r["discount"]:
        add("| %s | -%s |" % (r["disc_label"], fmt(r["discount"], cur)))
        add("| Taxable amount | %s |" % fmt(r["taxable"], cur))
    if r["tax"] is None:
        add("| Tax (GST/VAT/sales tax) | as applicable, added at invoice |")
        add("| **Total (excluding tax)** | **%s** |" % fmt(r["total"], cur))
    else:
        add("| %s | %s |" % (r["tax_label"], fmt(r["tax"], cur)))
        add("| **Total** | **%s** |" % fmt(r["total"], cur))
    add("")
    add("## Payment schedule")
    add("")
    for label, pct, amt in r["schedule"]:
        add("- %s%%: %s - %s" % (num(pct), fmt(amt, cur), label))
    add("")
    ms = selection.get("milestones") or []
    if ms:
        add("## Timeline and milestones")
        add("")
        for m in ms:
            add("- %s: %s" % (m.get("when", "<week n>"), m.get("name", "<milestone>")))
        add("- Dates assume feedback within %s working days at each review." % t.get("feedback_days", 3))
        add("")
    add("## Terms")
    add("")
    add("- Revisions: %s rounds included per deliverable. A round is one consolidated list of changes." % rounds)
    add("- Extra rounds: %s per round, quoted and approved before work." %
        t.get("extra_round_price", "<price>"))
    add("- Source files: released after full payment.")
    add("- Bug-fix window: %s days after delivery, free. A bug is something that does not work as "
        "agreed in this quote. New features, content or design changes are change requests and are "
        "quoted separately." % t.get("bugfix_days", 30))
    add("- Tax: shown separately, at the rate applicable on the invoice date.")
    for extra in t.get("extra", []):
        add("- %s" % extra)
    add("")
    for head, key in (("Assumptions", "assumptions"), ("Not included", "exclusions")):
        vals = selection.get(key) or []
        if vals:
            add("## %s" % head)
            add("")
            out.extend("- %s" % v for v in vals)
            add("")
    add("## Acceptance")
    add("")
    add("Reply \"Approved\" in writing, or sign below, to accept this quote and its terms. "
        "Work is scheduled after acceptance and the first payment.")
    add("")
    add("- Name: ____________________")
    add("- Signature: ____________________")
    add("- Date: ____________________")
    add("")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("catalogue")
    ap.add_argument("selection")
    ap.add_argument("--tax-rate", type=str, default=None,
                    help="tax percent confirmed by the user's accountant, e.g. 18")
    ap.add_argument("--out", help="write to this file instead of stdout")
    ap.add_argument("--overwrite", action="store_true", help="allow replacing --out")
    a = ap.parse_args(argv)
    try:
        cat = load_json(a.catalogue)
        sel = load_json(a.selection)
        result = compute(cat, sel, a.tax_rate)
        text = render(cat, sel, result)
    except QuoteError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    if a.out:
        if os.path.exists(a.out) and not a.overwrite:
            print("error: %s exists; pass --overwrite to replace it" % a.out, file=sys.stderr)
            return 2
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print("wrote %s (total %s)" % (a.out, result["total"]), file=sys.stderr)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
