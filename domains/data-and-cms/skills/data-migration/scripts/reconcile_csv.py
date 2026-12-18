#!/usr/bin/env python3
"""Reconcile a source export against a target export after a (dry-run) load.

Read-only; prints a report to stdout. Checks:
  * row counts on each side
  * keys missing in target / unexpected in target / duplicated on either side
  * per-column value mismatches for mapped columns (after trimming)
  * column totals for numeric columns (control totals, over all rows)
  * --sum columns are also compared numerically per row ("12.00" == "12")

Usage:
  python3 reconcile_csv.py source.csv target.csv --key id \
      --map name=title --map price=price --sum price
  --map SRC=TGT  maps a source column to a target column (repeatable).
               Unmapped columns with the same name in both files are compared too.
  --key-target  target key column name if it differs from --key.
Exit code 0 = reconciled, 1 = discrepancies found.
"""
import argparse
import csv
import sys
from decimal import Decimal, InvalidOperation


def load(path, key, encoding):
    with open(path, newline="", encoding=encoding) as fh:
        rdr = csv.DictReader(fh)
        if key not in (rdr.fieldnames or []):
            sys.exit(f"key column {key!r} not in {path}")
        rows, dups, n, allrows = {}, set(), 0, []
        for r in rdr:
            if not any((v or "").strip() for v in r.values()):
                continue
            n += 1
            allrows.append(r)
            k = (r.get(key) or "").strip()
            if k in rows:
                dups.add(k)
            rows[k] = r
        return rows, dups, n, rdr.fieldnames, allrows


def num(v):
    v = (v or "").strip().replace(",", "")
    if v == "":
        return Decimal(0)
    try:
        return Decimal(v)
    except InvalidOperation:
        return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("target")
    ap.add_argument("--key", required=True)
    ap.add_argument("--key-target")
    ap.add_argument("--map", action="append", default=[], help="SRC=TGT column mapping")
    ap.add_argument("--sum", action="append", default=[], help="source numeric column to total (uses mapping)")
    ap.add_argument("--encoding", default="utf-8-sig")
    ap.add_argument("--show", type=int, default=5, help="examples to show per problem")
    a = ap.parse_args()

    src, sdup, sn, scols, sall = load(a.source, a.key, a.encoding)
    tkey = a.key_target or a.key
    tgt, tdup, tn, tcols, tall = load(a.target, tkey, a.encoding)

    mapping = {}
    for m in a.map:
        s, _, t = m.partition("=")
        mapping[s.strip()] = t.strip()
    for c in scols:
        if c in tcols and c not in mapping and c != a.key:
            mapping[c] = c
    missing_cols = [f"{s}->{t}" for s, t in mapping.items() if s not in scols or t not in tcols]

    missing = sorted(set(src) - set(tgt))
    extra = sorted(set(tgt) - set(src))
    problems = 0
    print(f"rows   source={sn} target={tn} diff={tn - sn}")
    for label, items in (("missing in target", missing), ("unexpected in target", extra),
                         ("duplicate keys in source", sorted(sdup)), ("duplicate keys in target", sorted(tdup)),
                         ("mapped columns not found", missing_cols)):
        if items:
            problems += 1
            print(f"FAIL {label}: {len(items)} e.g. {items[:a.show]}")
        else:
            print(f"ok   {label}: 0")

    common = sorted(set(src) & set(tgt))
    for s, t in mapping.items():
        if s not in scols or t not in tcols:
            continue
        if s in a.sum:  # numeric columns compare as numbers: "12.00" == "12"
            bad = [k for k in common if num(src[k].get(s)) != num(tgt[k].get(t))]
        else:
            bad = [k for k in common if (src[k].get(s) or "").strip() != (tgt[k].get(t) or "").strip()]
        if bad:
            problems += 1
            ex = [(k, src[k].get(s), tgt[k].get(t)) for k in bad[:a.show]]
            print(f"FAIL column {s}->{t}: {len(bad)} mismatched e.g. {ex}")
        else:
            print(f"ok   column {s}->{t}: all {len(common)} match")

    for s in a.sum:
        t = mapping.get(s, s)
        # totals use ALL rows (duplicates included) so lost or doubled rows show up
        stot = sum((num(r.get(s)) or Decimal(0)) for r in sall)
        ttot = sum((num(r.get(t)) or Decimal(0)) for r in tall)
        bad_num = sum(1 for r in sall if num(r.get(s)) is None)
        if bad_num:
            problems += 1
            print(f"FAIL column {s}: {bad_num} non-numeric value(s) in source")
        flag = "ok  " if stot == ttot else "FAIL"
        if stot != ttot:
            problems += 1
        print(f"{flag} total {s}->{t}: source={stot} target={ttot}")

    print("RESULT:", "RECONCILED" if problems == 0 else f"{problems} check(s) failed")
    return 0 if problems == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
