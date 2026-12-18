#!/usr/bin/env python3
"""Find likely duplicate records in a CSV. Standard library only, read-only.

It never merges or edits the input. It writes candidate pairs (with per-field
scores) and clusters, for a human or a survivorship step to act on.

Matching:
  * each --field gets a normaliser: text (casefold, strip accents/punctuation,
    collapse spaces, drop legal suffixes like ltd/inc), digits (keep digits,
    compare last 9), exact (trim + casefold), url (host without www)
  * text similarity = max(SequenceMatcher ratio, token-sort ratio)
  * weighted average across fields that are non-blank on BOTH records
  * blocking: only records sharing a block key are compared (keeps it O(n*block))

Usage:
  python3 fuzzy_dedup.py in.csv --id id \
      --field name:text:3 --field postcode:exact:2 --field website:url:2 \
      --block name:3 --block postcode:0 --threshold 0.85 --out pairs.csv
  --field COL:KIND:WEIGHT   KIND in text|digits|exact|url
  --block COL:N            block on first N chars of the normalised value
                           (N=0 = whole value). Repeat: a pair is compared if
                           it shares ANY block key.
  --out                     new file for pairs; refuses to overwrite.
Exit code 0. Prints clusters to stdout.
"""
import argparse
import csv
import os
import re
import sys
import unicodedata
from collections import defaultdict
from difflib import SequenceMatcher
from itertools import combinations
from urllib.parse import urlsplit

LEGAL = {"ltd", "limited", "inc", "incorporated", "llc", "plc", "co", "corp",
         "corporation", "company", "gmbh", "pvt", "private", "sdn", "bhd", "the", "and"}


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def n_text(v):
    v = strip_accents(v).casefold().replace("&", " and ")
    v = re.sub(r"[^\w\s]", " ", v)
    toks = [t for t in v.split() if t not in LEGAL]
    return " ".join(toks)


def n_digits(v):
    d = re.sub(r"\D", "", v)
    return d[-9:] if d else ""


def n_exact(v):
    return " ".join(v.split()).casefold()


def n_url(v):
    v = v.strip().casefold()
    if not v:
        return ""
    if "//" not in v:
        v = "//" + v
    host = urlsplit(v).hostname or ""
    return host[4:] if host.startswith("www.") else host


NORM = {"text": n_text, "digits": n_digits, "exact": n_exact, "url": n_url}


def sim(kind, a, b):
    if not a or not b:
        return None
    if a == b:
        return 1.0
    if kind != "text":
        return 0.0
    r1 = SequenceMatcher(None, a, b).ratio()
    r2 = SequenceMatcher(None, " ".join(sorted(a.split())), " ".join(sorted(b.split()))).ratio()
    return max(r1, r2)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path")
    ap.add_argument("--id", required=True)
    ap.add_argument("--field", action="append", required=True)
    ap.add_argument("--block", action="append", default=[])
    ap.add_argument("--threshold", type=float, default=0.85)
    ap.add_argument("--min-fields", type=int, default=2, help="fields that must be comparable (non-blank both sides)")
    ap.add_argument("--out")
    ap.add_argument("--encoding", default="utf-8-sig")
    a = ap.parse_args()
    if a.out and os.path.exists(a.out):
        sys.exit(f"refusing to overwrite existing file: {a.out}")

    fields = []
    for f in a.field:
        col, kind, w = (f.split(":") + ["text", "1"])[:3]
        if kind not in NORM:
            sys.exit(f"unknown kind {kind}")
        fields.append((col, kind, float(w)))

    with open(a.path, newline="", encoding=a.encoding) as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        sys.exit("no rows")
    for col in [a.id] + [c for c, _, _ in fields]:
        if col not in rows[0]:
            sys.exit(f"column not found: {col}")

    kinds = {c: k for c, k, _ in fields}
    normed = [{c: NORM[k](r.get(c) or "") for c, k, _ in fields} for r in rows]

    blocks = defaultdict(set)
    for b in a.block or [f"{fields[0][0]}:3"]:
        col, _, n = b.partition(":")
        n = int(n or 0)
        kind = kinds.get(col, "text")
        for i, r in enumerate(rows):
            v = NORM[kind](r.get(col) or "")
            if v:
                blocks[(col, v[:n] if n else v)].add(i)

    pairs = set()
    for members in blocks.values():
        if len(members) > 2000:
            print(f"warning: block of {len(members)} skipped; tighten --block", file=sys.stderr)
            continue
        pairs.update(combinations(sorted(members), 2))

    results = []
    for i, j in sorted(pairs):
        tot = wsum = 0.0
        detail = {}
        for c, k, w in fields:
            s = sim(k, normed[i][c], normed[j][c])
            detail[c] = "" if s is None else f"{s:.2f}"
            if s is not None:
                tot += s * w
                wsum += w
        comparable = sum(1 for v in detail.values() if v != "")
        if wsum and comparable >= a.min_fields:
            score = tot / wsum
            if score >= a.threshold:
                results.append((score, rows[i][a.id], rows[j][a.id], detail))

    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for _, x, y, _ in results:
        parent[find(x)] = find(y)
    clusters = defaultdict(list)
    for x in parent:
        clusters[find(x)].append(x)

    print(f"records={len(rows)} compared_pairs={len(pairs)} matches>={a.threshold}: {len(results)} clusters: {len(clusters)}")
    for n, members in enumerate(sorted(clusters.values(), key=len, reverse=True), 1):
        print(f"cluster {n}: {sorted(members)}")

    if a.out:
        if os.path.exists(a.out):
            sys.exit(f"refusing to overwrite existing file: {a.out}")
        with open(a.out, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["score", "id_a", "id_b"] + [f"sim_{c}" for c, _, _ in fields] + ["decision"])
            for score, x, y, d in sorted(results, key=lambda t: -t[0]):
                w.writerow([f"{score:.3f}", x, y] + [d[c] for c, _, _ in fields] + [""])
        print(f"pairs written to {a.out} (fill 'decision' with merge / not-dup / review)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
