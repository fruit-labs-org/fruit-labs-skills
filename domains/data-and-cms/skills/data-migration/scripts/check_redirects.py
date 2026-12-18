#!/usr/bin/env python3
"""Lint a redirect map (CSV with columns: old,new) before a site cutover.

Read-only. Finds: duplicate sources with different targets, self-redirects,
chains (target is itself redirected), loops, targets that are not in the
list of live new-site URLs (optional), and many-to-one dumps onto one page
(e.g. everything to the home page, which search engines treat as soft 404s).

Usage:
  python3 check_redirects.py redirects.csv
  python3 check_redirects.py redirects.csv --live new_urls.txt --dump-threshold 20
Paths are normalised: scheme+host dropped, lowercased host, trailing slash
removed (except "/"). Query strings are kept. Exit 1 on any error.
"""
import argparse
import csv
import sys
from collections import Counter, defaultdict
from urllib.parse import urlsplit


def norm(u):
    u = (u or "").strip()
    if not u:
        return ""
    parts = urlsplit(u)
    path = parts.path or "/"
    if len(path) > 1 and path.endswith("/"):
        path = path[:-1]
    return path + (("?" + parts.query) if parts.query else "")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--live", help="text file, one live new-site URL or path per line")
    ap.add_argument("--dump-threshold", type=int, default=20,
                    help="warn when more than N sources point at one target")
    ap.add_argument("--encoding", default="utf-8-sig")
    a = ap.parse_args()

    pairs = []
    with open(a.csv, newline="", encoding=a.encoding) as fh:
        rdr = csv.DictReader(fh)
        if not {"old", "new"} <= set(rdr.fieldnames or []):
            sys.exit("CSV needs header columns: old,new")
        for line, r in enumerate(rdr, start=2):
            o, n = norm(r["old"]), norm(r["new"])
            if o or n:
                pairs.append((line, o, n))

    errors, warns = [], []
    m = {}
    for line, o, n in pairs:
        if not o or not n:
            errors.append(f"line {line}: blank old or new")
            continue
        if o == n:
            errors.append(f"line {line}: self-redirect {o}")
            continue
        if o in m and m[o] != n:
            errors.append(f"line {line}: {o} already maps to {m[o]}, now {n}")
        m[o] = n

    for o, n in m.items():
        seen, cur, hops = {o}, n, 1
        while cur in m:
            hops += 1
            cur = m[cur]
            if cur in seen:
                errors.append(f"loop starting at {o}")
                break
            seen.add(cur)
        else:
            if hops > 1:
                errors.append(f"chain {o} -> ... -> {cur} ({hops} hops); point {o} straight at {cur}")

    if a.live:
        with open(a.live, encoding=a.encoding) as fh:
            live = {norm(x) for x in fh if x.strip()}
        for o, n in m.items():
            if n not in live and n not in m:
                errors.append(f"target not live: {o} -> {n}")
        still_live = [o for o in m if o in live]
        for o in still_live:
            warns.append(f"source is also a live page (redirect will hide it): {o}")

    fan_in = Counter(m.values())
    for tgt, c in fan_in.items():
        if c > a.dump_threshold:
            warns.append(f"{c} sources -> {tgt}: check these are true equivalents, not a dump")

    print(f"redirects: {len(m)} unique sources, {len(set(m.values()))} targets")
    for e in errors:
        print("ERROR", e)
    for w in warns:
        print("WARN ", w)
    print("RESULT:", "clean" if not errors else f"{len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
