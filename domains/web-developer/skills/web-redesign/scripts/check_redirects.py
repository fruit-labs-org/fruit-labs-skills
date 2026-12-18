#!/usr/bin/env python3
"""Validate a redesign redirect map, and optionally test it against a live site.

CSV columns: old_url,new_url  (header row required; absolute or root-relative paths)

Offline checks (always):
  - duplicate old URLs, self-redirects, chains (A->B, B->C), loops
  - new URLs that are themselves listed as old URLs (chain)
Live checks (--base https://staging.example.com):
  - requests each old URL without following redirects
  - expects 301/308 and a Location matching new_url (after resolving against --base)

Read-only: sends HEAD/GET requests only. Writes nothing unless --report is given.

Usage:
  python3 check_redirects.py redirects.csv
  python3 check_redirects.py redirects.csv --base https://staging.example.com --report out.csv
"""
import argparse
import csv
import sys
import urllib.error
import urllib.parse
import urllib.request


def norm(u: str) -> str:
    p = urllib.parse.urlsplit(u.strip())
    path = p.path or "/"
    if len(path) > 1 and path.endswith("/"):
        path = path.rstrip("/")
    q = ("?" + p.query) if p.query else ""
    return path + q


def load(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        if not r.fieldnames or "old_url" not in r.fieldnames or "new_url" not in r.fieldnames:
            sys.exit("CSV needs header: old_url,new_url")
        for i, row in enumerate(r, start=2):
            if not (row.get("old_url") or "").strip():
                continue
            rows.append((i, row["old_url"].strip(), (row["new_url"] or "").strip()))
    return rows


def offline(rows):
    problems = []
    seen = {}
    mapping = {}
    for line, old, new in rows:
        o, n = norm(old), norm(new) if new else ""
        if not new:
            problems.append((line, old, "missing new_url (decide: redirect or 410)"))
            continue
        if o in seen:
            problems.append((line, old, f"duplicate of line {seen[o]}"))
        seen[o] = line
        if o == n:
            problems.append((line, old, "redirects to itself"))
        mapping[o] = n
    for o, n in mapping.items():
        if o == n:
            continue  # already reported as self-redirect
        hops, cur, visited = 0, n, {o}
        while cur in mapping:
            if cur in visited:
                problems.append((seen[o], o, "redirect loop"))
                break
            visited.add(cur)
            cur = mapping[cur]
            hops += 1
        else:
            if hops:
                problems.append((seen[o], o, f"chain of {hops + 1} hops; point straight to {cur}"))
    return problems


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def live(rows, base, timeout):
    opener = urllib.request.build_opener(NoRedirect)
    results = []
    for line, old, new in rows:
        if not new:
            continue
        url = urllib.parse.urljoin(base, norm(old))
        expected = norm(urllib.parse.urljoin(base, new))
        status, loc = None, ""
        try:
            req = urllib.request.Request(url, method="GET", headers={"User-Agent": "redirect-check/1.0"})
            resp = opener.open(req, timeout=timeout)
            status = resp.status
        except urllib.error.HTTPError as e:
            status, loc = e.code, e.headers.get("Location", "")
        except Exception as e:  # network errors
            results.append((line, old, "ERROR", "", str(e)))
            continue
        got = norm(urllib.parse.urljoin(url, loc)) if loc else ""
        if status not in (301, 308):
            verdict = f"expected 301/308, got {status}"
        elif got != expected:
            verdict = f"Location {got} != {expected}"
        else:
            verdict = "OK"
        results.append((line, old, status, got, verdict))
    return results


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--base", help="site to test, e.g. https://staging.example.com")
    ap.add_argument("--timeout", type=float, default=10)
    ap.add_argument("--report", help="write live results CSV here (asks before overwriting)")
    a = ap.parse_args()

    rows = load(a.csv)
    probs = offline(rows)
    print(f"{len(rows)} rows, {len(probs)} map problems")
    for line, old, msg in probs:
        print(f"  line {line}: {old} -> {msg}")

    failed = len(probs)
    if a.base:
        res = live(rows, a.base, a.timeout)
        bad = [r for r in res if r[4] != "OK"]
        print(f"live: {len(res) - len(bad)} OK, {len(bad)} failing")
        for line, old, status, got, verdict in bad:
            print(f"  line {line}: {old} [{status}] {verdict}")
        failed += len(bad)
        if a.report:
            import os
            if os.path.exists(a.report):
                if input(f"{a.report} exists. Overwrite? [y/N] ").strip().lower() != "y":
                    sys.exit("Not overwritten.")
            with open(a.report, "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(["line", "old_url", "status", "location", "verdict"])
                w.writerows(res)
            print(f"report written: {a.report}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
