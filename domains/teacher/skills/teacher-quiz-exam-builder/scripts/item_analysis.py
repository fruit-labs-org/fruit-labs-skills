#!/usr/bin/env python3
"""Classical item analysis for a multiple-choice test (standard library only).

Input: a CSV with one row per student.
  - First column: student id (any text; anonymise before use).
  - Remaining columns: one per item (header = item label, e.g. Q1).
  - Either include a row whose id is KEY holding the correct option for each
    item (responses are letters/options, e.g. A-D), OR omit the KEY row and
    give pre-scored 0/1 values.

Output: a Markdown report (stdout by default) with, per item:
  difficulty p, corrected item-total correlation (point-biserial vs rest score),
  upper-lower discrimination D (27% groups), option counts, mean rest score by
  option, and flags. Test level: n, k, mean, SD, KR-20.

Flags use the University of Washington ScorePak guidelines:
  difficulty: easy >= 85%, hard <= 50%; discrimination r: good > .30,
  fair .10-.30, poor < .10; negative r -> check the key.

Safety: reads one file, writes only to stdout or to --out (refuses to
overwrite an existing file unless --force). No network access.

Usage:
  python3 item_analysis.py responses.csv
  python3 item_analysis.py responses.csv --out report.md
"""
import argparse
import csv
import math
import os
import sys


def pearson(xs, ys):
    n = len(xs)
    if n < 2:
        return float("nan")
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    if sxx == 0 or syy == 0:
        return float("nan")
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return sxy / math.sqrt(sxx * syy)


def fmt(v, nd=2):
    return "n/a" if v is None or (isinstance(v, float) and math.isnan(v)) else f"{v:.{nd}f}"


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = [r for r in csv.reader(fh) if r and any(c.strip() for c in r)]
    if len(rows) < 3:
        sys.exit("error: need a header row and at least 2 student rows")
    header = [h.strip() for h in rows[0]]
    items = header[1:]
    key = None
    students = []
    for r in rows[1:]:
        r = [c.strip() for c in r] + [""] * (len(header) - len(r))
        if r[0].upper() == "KEY":
            key = [c.upper() for c in r[1:len(header)]]
        else:
            students.append((r[0], [c.upper() for c in r[1:len(header)]]))
    return items, key, students


def score(items, key, students):
    scored = []
    for sid, resp in students:
        if key:
            s = [1 if (a != "" and a == k) else 0 for a, k in zip(resp, key)]
        else:
            s = []
            for a in resp:
                if a not in ("0", "1"):
                    sys.exit(f"error: no KEY row and non 0/1 value '{a}' for student {sid}")
                s.append(int(a))
        scored.append(s)
    return scored


def analyse(items, key, students, scored):
    n, k = len(scored), len(items)
    totals = [sum(s) for s in scored]
    mean = sum(totals) / n
    var = sum((t - mean) ** 2 for t in totals) / n  # population variance (KR-20)
    sd = math.sqrt(var)
    order = sorted(range(n), key=lambda i: totals[i])
    g = max(1, round(0.27 * n))
    lower, upper = set(order[:g]), set(order[-g:])

    sum_pq = 0.0
    results = []
    for j in range(k):
        col = [scored[i][j] for i in range(n)]
        p = sum(col) / n
        sum_pq += p * (1 - p)
        rest = [totals[i] - col[i] for i in range(n)]
        r = pearson(col, rest)
        d = sum(col[i] for i in upper) / g - sum(col[i] for i in lower) / g
        opts = {}
        if key:
            for i, (_, resp) in enumerate(students):
                a = resp[j] or "(blank)"
                opts.setdefault(a, []).append(rest[i])
        flags = []
        if p >= 0.85:
            flags.append("easy")
        elif p <= 0.50:
            flags.append("hard")
        if math.isnan(r):
            flags.append("no variance")
        elif r < 0:
            flags.append("NEGATIVE r: check key/wording")
        elif r < 0.10:
            flags.append("poor discrimination")
        elif r <= 0.30:
            flags.append("fair discrimination")
        if key:
            correct = key[j]
            for opt, rs in opts.items():
                if opt != correct and opt != "(blank)" and correct in opts:
                    if sum(rs) / len(rs) > sum(opts[correct]) / len(opts[correct]):
                        flags.append(f"distractor {opt} attracts stronger students")
            # distractors from the key's option set that nobody chose are not
            # detectable without the full option list; report chosen ones only
        results.append(dict(item=items[j], p=p, r=r, d=d, opts=opts, flags=flags,
                            key=key[j] if key else None))
    kr20 = (k / (k - 1)) * (1 - sum_pq / var) if k > 1 and var > 0 else float("nan")
    return dict(n=n, k=k, mean=mean, sd=sd, kr20=kr20, g=g, items=results)


def report(a, has_key):
    out = []
    out.append("# Item analysis report\n")
    out.append(f"Students: {a['n']} · Items: {a['k']} · Mean: {fmt(a['mean'])} "
               f"({fmt(100 * a['mean'] / a['k'], 1)}%) · SD: {fmt(a['sd'])} · "
               f"KR-20: {fmt(a['kr20'])} · Upper/lower group size (27%): {a['g']}\n")
    if a["n"] < 30:
        out.append("> Caution: fewer than 30 students; indices are unstable. Treat flags as prompts to re-read the item, not verdicts.\n")
    out.append("| Item | Key | p (difficulty) | r (corrected item-total) | D (upper-lower) | Flags |")
    out.append("|---|---|---|---|---|---|")
    for it in a["items"]:
        out.append(f"| {it['item']} | {it['key'] or '-'} | {fmt(it['p'])} | {fmt(it['r'])} | "
                   f"{fmt(it['d'])} | {'; '.join(it['flags']) or 'ok'} |")
    if has_key:
        out.append("\n## Option analysis (count, mean rest score)\n")
        for it in a["items"]:
            parts = []
            for opt in sorted(it["opts"]):
                rs = it["opts"][opt]
                mark = "*" if opt == it["key"] else ""
                parts.append(f"{opt}{mark}: {len(rs)} ({fmt(sum(rs) / len(rs), 1)})")
            out.append(f"- **{it['item']}**: " + " · ".join(parts))
        out.append("\n`*` = keyed answer. A distractor chosen by almost nobody is not doing its job; one chosen by high scorers may be a second correct answer.")
    out.append("\nGuidelines (UW ScorePak): difficulty easy ≥ 85%, hard ≤ 50%; r good > .30, fair .10–.30, poor < .10. "
               "KR-20: ≥ .80 very good for a classroom test, .70–.80 good, < .60 low.")
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv", help="responses CSV (see docstring)")
    ap.add_argument("--out", help="write report to this file instead of stdout")
    ap.add_argument("--force", action="store_true", help="allow overwriting --out")
    args = ap.parse_args()

    items, key, students = load(args.csv)
    if key and len(key) != len(items):
        sys.exit("error: KEY row length differs from header")
    scored = score(items, key, students)
    a = analyse(items, key, students, scored)
    text = report(a, bool(key))
    if args.out:
        if os.path.exists(args.out) and not args.force:
            sys.exit(f"error: {args.out} exists; pass --force to overwrite")
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"wrote {args.out}")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
