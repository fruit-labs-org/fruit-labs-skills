#!/usr/bin/env python3
"""Profile a CSV before or after a migration. Read-only; prints to stdout.

Reports: row count, column count, per-column blank rate, distinct count,
max length, inferred type mix, top values, duplicate keys, and an
order-independent SHA-256 fingerprint of the (normalised) rows so two
exports of the same data can be compared quickly.

Usage:
  python3 csv_profile.py data.csv --key id
  python3 csv_profile.py data.csv --key sku --key locale --json
Standard library only. Exit code 2 if duplicate keys or blank keys are found.
"""
import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter

INT_RE = re.compile(r"^[+-]?\d+$")
DEC_RE = re.compile(r"^[+-]?(\d+\.\d*|\.\d+)$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}([ T]\d{2}:\d{2}(:\d{2})?.*)?$")
OTHER_DATE_RE = re.compile(r"^\d{1,2}[/.-]\d{1,2}[/.-]\d{2,4}$")


def infer(value):
    v = value.strip()
    if v == "":
        return "blank"
    if INT_RE.match(v):
        return "int"
    if DEC_RE.match(v):
        return "decimal"
    if DATE_RE.match(v):
        return "iso-date"
    if OTHER_DATE_RE.match(v):
        return "ambiguous-date"
    if "," in v and re.match(r"^[+-]?[\d,]+(\.\d+)?$", v):
        return "number-with-commas"
    return "text"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path")
    ap.add_argument("--key", action="append", default=[], help="key column (repeat for composite key)")
    ap.add_argument("--delimiter", default=",")
    ap.add_argument("--encoding", default="utf-8-sig", help="default utf-8-sig strips an Excel BOM")
    ap.add_argument("--top", type=int, default=3, help="top N values per column")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = ap.parse_args()

    with open(args.path, newline="", encoding=args.encoding) as fh:
        reader = csv.reader(fh, delimiter=args.delimiter)
        try:
            header = next(reader)
        except StopIteration:
            print("empty file", file=sys.stderr)
            return 1
        header = [h.strip() for h in header]
        dup_headers = [h for h, c in Counter(header).items() if c > 1]
        for k in args.key:
            if k not in header:
                print(f"key column not found: {k}", file=sys.stderr)
                return 1
        key_idx = [header.index(k) for k in args.key]

        ncol = len(header)
        blanks = [0] * ncol
        maxlen = [0] * ncol
        types = [Counter() for _ in range(ncol)]
        values = [Counter() for _ in range(ncol)]
        keys = Counter()
        blank_keys = 0
        ragged = []
        row_hashes = []
        rows = 0
        for lineno, row in enumerate(reader, start=2):
            if not any(c.strip() for c in row):
                continue  # skip fully empty lines, common at end of Excel exports
            rows += 1
            if len(row) != ncol:
                ragged.append(lineno)
                row = (row + [""] * ncol)[:ncol]
            for i, cell in enumerate(row):
                t = infer(cell)
                types[i][t] += 1
                if t == "blank":
                    blanks[i] += 1
                else:
                    values[i][cell.strip()] += 1
                    maxlen[i] = max(maxlen[i], len(cell))
            if key_idx:
                k = tuple(row[i].strip() for i in key_idx)
                if any(p == "" for p in k):
                    blank_keys += 1
                else:
                    keys[k] += 1
            norm = "\x1f".join(c.strip() for c in row)
            row_hashes.append(hashlib.sha256(norm.encode("utf-8")).hexdigest())

    fingerprint = hashlib.sha256("".join(sorted(row_hashes)).encode()).hexdigest()
    dups = {"|".join(k): c for k, c in keys.items() if c > 1}
    cols = []
    for i, name in enumerate(header):
        cols.append({
            "column": name,
            "blank": blanks[i],
            "blank_rate": round(blanks[i] / rows, 4) if rows else 0,
            "distinct": len(values[i]),
            "max_len": maxlen[i],
            "types": dict(types[i]),
            "top": values[i].most_common(args.top),
        })
    report = {
        "file": args.path,
        "rows": rows,
        "columns": ncol,
        "duplicate_headers": dup_headers,
        "ragged_lines": ragged[:20],
        "ragged_count": len(ragged),
        "key": args.key,
        "blank_keys": blank_keys,
        "duplicate_keys": len(dups),
        "duplicate_key_examples": dict(list(dups.items())[:10]),
        "fingerprint_sha256": fingerprint,
        "column_profile": cols,
    }
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"file: {args.path}\nrows: {rows}  columns: {ncol}  fingerprint: {fingerprint[:16]}")
        if dup_headers:
            print(f"DUPLICATE HEADERS: {dup_headers}")
        if ragged:
            print(f"RAGGED ROWS (wrong column count): {len(ragged)} e.g. lines {ragged[:5]}")
        if args.key:
            print(f"key {args.key}: blank={blank_keys} duplicate={len(dups)} {dict(list(dups.items())[:5])}")
        print(f"{'column':<24}{'blank%':>8}{'distinct':>10}{'maxlen':>8}  types / top values")
        for c in cols:
            mix = ",".join(f"{k}:{v}" for k, v in c["types"].items())
            top = "; ".join(f"{v!r}x{n}" for v, n in c["top"])
            print(f"{c['column'][:23]:<24}{c['blank_rate']*100:>7.1f}%{c['distinct']:>10}{c['max_len']:>8}  {mix}  | {top}")
    return 2 if (dups or blank_keys or dup_headers) else 0


if __name__ == "__main__":
    sys.exit(main())
