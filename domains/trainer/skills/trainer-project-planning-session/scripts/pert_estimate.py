#!/usr/bin/env python3
"""Three-point (PERT) effort estimator. Hours only, never currency.

Reads a CSV of tasks and prints per-task expected hours, the project total,
confidence levels and the contingency needed to reach a target confidence.

CSV columns (header row required, case-insensitive):
  task, optimistic, likely, pessimistic        required
  phase, moscow                                 optional (used for subtotals)

Formulas (PERT / beta approximation):
  expected  E  = (O + 4M + P) / 6
  std dev   SD = (P - O) / 6
  project E  = sum of task E
  project SD = sqrt(sum of task SD^2)   (assumes tasks are independent)
  P-level    = project E + z * project SD   (one-sided normal z)

Usage:
  python3 pert_estimate.py tasks.csv
  python3 pert_estimate.py tasks.csv --target 90 --format md
  python3 pert_estimate.py tasks.csv --exclude-moscow C,W --reserve-pct 10

The script only reads the CSV and prints to stdout. It writes no files.
Cost is hours x <rate>; the rate is applied by the user outside this tool.
"""
import argparse
import csv
import math
import sys
from collections import OrderedDict

# One-sided standard normal z-values for common confidence targets.
Z = OrderedDict([(50, 0.0), (80, 0.8416), (85, 1.0364), (90, 1.2816), (95, 1.6449)])
REQUIRED = ("task", "optimistic", "likely", "pessimistic")


def fail(msg):
    print("error: " + msg, file=sys.stderr)
    sys.exit(2)


def read_tasks(path, exclude):
    tasks = []
    try:
        fh = open(path, newline="", encoding="utf-8-sig")
    except OSError as exc:
        fail("cannot open %s: %s" % (path, exc))
    with fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames is None:
            fail("CSV is empty")
        cols = {c.strip().lower(): c for c in reader.fieldnames if c}
        missing = [c for c in REQUIRED if c not in cols]
        if missing:
            fail("missing column(s): " + ", ".join(missing))
        for line_no, row in enumerate(reader, start=2):
            name = (row.get(cols["task"]) or "").strip()
            if not name or name.startswith("#"):
                continue
            try:
                o, m, p = (float(row[cols[k]]) for k in ("optimistic", "likely", "pessimistic"))
            except (TypeError, ValueError):
                fail("line %d (%s): O/M/P must be numbers" % (line_no, name))
            if min(o, m, p) < 0:
                fail("line %d (%s): negative hours" % (line_no, name))
            if not (o <= m <= p):
                fail("line %d (%s): need optimistic <= likely <= pessimistic" % (line_no, name))
            phase = (row.get(cols["phase"]) or "").strip() if "phase" in cols else ""
            moscow = (row.get(cols["moscow"]) or "").strip().upper()[:1] if "moscow" in cols else ""
            if moscow and moscow in exclude:
                continue
            tasks.append({
                "task": name, "o": o, "m": m, "p": p,
                "phase": phase or "-", "moscow": moscow or "-",
                "e": (o + 4 * m + p) / 6.0, "sd": (p - o) / 6.0,
            })
    if not tasks:
        fail("no tasks found (after exclusions)")
    return tasks


def subtotal(tasks, key):
    out = OrderedDict()
    for t in tasks:
        g = out.setdefault(t[key], [0.0, 0.0, 0])
        g[0] += t["e"]
        g[1] += t["sd"] ** 2
        g[2] += 1
    return out


def fmt(x):
    return "%.1f" % x


def render(tasks, target, md, reserve_pct=0.0):
    total_e = sum(t["e"] for t in tasks)
    total_sd = math.sqrt(sum(t["sd"] ** 2 for t in tasks))
    total_m = sum(t["m"] for t in tasks)
    sep = " | " if md else "  "
    lines = []

    def row(cells, widths=None):
        if md:
            lines.append("| " + " | ".join(cells) + " |")
        else:
            lines.append(sep.join(c.ljust(w) if i == 0 else c.rjust(w)
                                  for i, (c, w) in enumerate(zip(cells, widths))))

    head = ["Task", "Phase", "MoSCoW", "O", "M", "P", "E", "SD"]
    widths = [max(4, max(len(t["task"]) for t in tasks)),
              max(5, max(len(t["phase"]) for t in tasks)), 6, 6, 6, 6, 7, 6]
    lines.append("## Tasks" if md else "TASKS")
    row(head, widths)
    if md:
        lines.append("|" + "---|" * len(head))
    for t in tasks:
        row([t["task"], t["phase"], t["moscow"], fmt(t["o"]), fmt(t["m"]), fmt(t["p"]),
             fmt(t["e"]), fmt(t["sd"])], widths)

    for key, title in (("phase", "By phase"), ("moscow", "By MoSCoW")):
        groups = subtotal(tasks, key)
        if len(groups) <= 1 and list(groups)[0] == "-":
            continue
        lines.append("")
        lines.append(("## " + title) if md else title.upper())
        for g, (e, var, n) in groups.items():
            lines.append("%s%s: %s h expected (SD %s, %d tasks)"
                         % ("- " if md else "  ", g, fmt(e), fmt(math.sqrt(var)), n))

    lines.append("")
    lines.append("## Totals (hours)" if md else "TOTALS (hours)")
    b = "- " if md else "  "
    lines.append(b + "Tasks: %d" % len(tasks))
    lines.append(b + "Sum of most-likely (M): %s h  <- the naive estimate" % fmt(total_m))
    lines.append(b + "Expected (sum of E): %s h" % fmt(total_e))
    lines.append(b + "Standard deviation: %s h" % fmt(total_sd))
    for pct, z in Z.items():
        lines.append(b + "P%d: %s h" % (pct, fmt(total_e + z * total_sd)))
    z = Z[target]
    commit = total_e + z * total_sd
    contingency = commit - total_e
    pct = (contingency / total_e * 100.0) if total_e else 0.0
    lines.append("")
    lines.append(("## Commitment at P%d" % target) if md else "COMMITMENT AT P%d" % target)
    lines.append(b + "Commit: %s h = expected %s h + contingency %s h (%.0f%% of expected)"
                 % (fmt(commit), fmt(total_e), fmt(contingency), pct))
    lines.append(b + "Gap vs naive M estimate: +%s h" % fmt(commit - total_m))
    reserve = commit * reserve_pct / 100.0
    if reserve_pct:
        lines.append(b + "Risk reserve (+%.0f%%, for correlated or unlisted risks): %s h"
                     % (reserve_pct, fmt(reserve)))
    lines.append(b + "Plan total: %s h" % fmt(commit + reserve))
    lines.append(b + "Cost line: %s h x <rate> (apply the rate outside this tool)"
                 % fmt(commit + reserve))
    lines.append(b + "Caution: root-sum-of-squares assumes independent tasks, so it understates "
                     "shared risks (scope creep, slow feedback). Use --reserve-pct for those.")
    if len(tasks) < 20:
        lines.append(b + "Note: fewer than 20 tasks; the normal approximation is rough. "
                         "Treat P-levels as indicative.")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="PERT three-point estimator (hours only).")
    ap.add_argument("csv", help="task CSV: task,optimistic,likely,pessimistic[,phase,moscow]")
    ap.add_argument("--target", type=int, default=80, choices=list(Z),
                    help="confidence level to commit to (default 80)")
    ap.add_argument("--format", choices=("text", "md"), default="text")
    ap.add_argument("--reserve-pct", type=float, default=0.0,
                    help="extra risk reserve as %% of the commitment, e.g. 10 (default 0)")
    ap.add_argument("--exclude-moscow", default="",
                    help="comma list of MoSCoW letters to leave out, e.g. C,W")
    args = ap.parse_args()
    exclude = {x.strip().upper()[:1] for x in args.exclude_moscow.split(",") if x.strip()}
    if not 0 <= args.reserve_pct <= 100:
        fail("--reserve-pct must be between 0 and 100")
    tasks = read_tasks(args.csv, exclude)
    print(render(tasks, args.target, args.format == "md", args.reserve_pct))


if __name__ == "__main__":
    main()
