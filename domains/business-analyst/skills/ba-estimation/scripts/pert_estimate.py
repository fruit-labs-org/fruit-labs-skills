#!/usr/bin/env python3
"""Three-point (PERT) estimate roll-up with P50/P80/P90 ranges.

Reads a CSV of tasks with optimistic / likely / pessimistic values and prints
per-task expected value and standard deviation, project totals, and
percentiles from (a) the normal approximation and (b) an optional Monte Carlo
simulation with a fixed seed so results are reproducible.

Standard library only. Python 3.8+. Reads input, never modifies it. Writes an
output file only when --out is given, and refuses to overwrite an existing file.

CSV columns (header names are case-insensitive):
  id, task, optimistic, likely, pessimistic        required
  unit                                             optional, informational
Values may be hours, days or points, but must use ONE unit across the file.

Usage:
  python3 pert_estimate.py tasks.csv
  python3 pert_estimate.py tasks.csv --mc 20000 --seed 42
  python3 pert_estimate.py tasks.csv --mc 20000 --dist triangular --format md
  python3 pert_estimate.py tasks.csv --format csv --out estimate.csv
"""
import argparse
import csv
import math
import os
import random
import statistics
import sys

PERCENTILES = (50, 80, 90)
REQUIRED = ("id", "task", "optimistic", "likely", "pessimistic")


def fail(msg):
    sys.stderr.write("error: " + msg + "\n")
    sys.exit(2)


def read_tasks(path):
    if not os.path.isfile(path):
        fail("input file not found: " + path)
    tasks = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames is None:
            fail("empty CSV")
        cols = {c.strip().lower(): c for c in reader.fieldnames}
        missing = [c for c in REQUIRED if c not in cols]
        if missing:
            fail("missing column(s): " + ", ".join(missing))
        for n, row in enumerate(reader, start=2):
            if not any((v or "").strip() for v in row.values()):
                continue  # skip blank lines
            try:
                o = float(row[cols["optimistic"]])
                m = float(row[cols["likely"]])
                p = float(row[cols["pessimistic"]])
            except (TypeError, ValueError):
                fail("line %d: optimistic/likely/pessimistic must be numbers" % n)
            if min(o, m, p) < 0:
                fail("line %d: negative estimate" % n)
            if not (o <= m <= p):
                fail("line %d: need optimistic <= likely <= pessimistic (got %g, %g, %g)" % (n, o, m, p))
            tasks.append({
                "id": (row[cols["id"]] or "").strip() or "line%d" % n,
                "task": (row[cols["task"]] or "").strip(),
                "o": o, "m": m, "p": p,
                "unit": (row.get(cols["unit"]) if "unit" in cols else "") or "",
            })
    if not tasks:
        fail("no tasks found")
    units = {t["unit"].strip().lower() for t in tasks if t["unit"].strip()}
    if len(units) > 1:
        fail("mixed units in file: " + ", ".join(sorted(units)) + " (convert to one unit first)")
    return tasks, (units.pop() if units else "units")


def pert(t):
    mean = (t["o"] + 4 * t["m"] + t["p"]) / 6.0
    sd = (t["p"] - t["o"]) / 6.0
    return mean, sd


def sample(t, dist, rng):
    o, m, p = t["o"], t["m"], t["p"]
    if p == o:
        return o
    if dist == "triangular":
        return rng.triangular(o, p, m)
    # PERT-Beta with lambda = 4
    alpha = 1 + 4 * (m - o) / (p - o)
    beta = 1 + 4 * (p - m) / (p - o)
    return o + rng.betavariate(alpha, beta) * (p - o)


def percentile(sorted_vals, pct):
    # nearest-rank on a sorted list
    k = max(0, min(len(sorted_vals) - 1, int(math.ceil(pct / 100.0 * len(sorted_vals))) - 1))
    return sorted_vals[k]


def main():
    ap = argparse.ArgumentParser(description="PERT three-point estimate roll-up")
    ap.add_argument("csv", help="tasks CSV")
    ap.add_argument("--mc", type=int, default=0, help="Monte Carlo trials (0 = off; 10000+ recommended)")
    ap.add_argument("--seed", type=int, default=42, help="random seed for reproducible runs (default 42)")
    ap.add_argument("--dist", choices=("pert", "triangular"), default="pert", help="Monte Carlo task distribution")
    ap.add_argument("--format", choices=("text", "md", "csv"), default="text")
    ap.add_argument("--out", help="write report to this file (refuses to overwrite)")
    args = ap.parse_args()

    if args.mc < 0:
        fail("--mc must be >= 0")
    tasks, unit = read_tasks(args.csv)

    rows = []
    total_mean = 0.0
    total_var = 0.0
    for t in tasks:
        mean, sd = pert(t)
        total_mean += mean
        total_var += sd * sd
        rows.append((t["id"], t["task"], t["o"], t["m"], t["p"], mean, sd))
    total_sd = math.sqrt(total_var)
    nd = statistics.NormalDist(total_mean, total_sd) if total_sd > 0 else None
    normal = {}
    for q in PERCENTILES:
        normal[q] = nd.inv_cdf(q / 100.0) if nd else total_mean

    mc = {}
    if args.mc:
        rng = random.Random(args.seed)
        totals = sorted(sum(sample(t, args.dist, rng) for t in tasks) for _ in range(args.mc))
        for q in PERCENTILES:
            mc[q] = percentile(totals, q)
        mc["mean"] = statistics.fmean(totals) if hasattr(statistics, "fmean") else statistics.mean(totals)

    sum_o = sum(t["o"] for t in tasks)
    sum_m = sum(t["m"] for t in tasks)
    sum_p = sum(t["p"] for t in tasks)
    notes = []
    if len(tasks) < 20:
        notes.append("Only %d tasks: the normal approximation is rough below ~20-30 tasks; prefer the Monte Carlo figures." % len(tasks))
    notes.append("Assumes tasks are independent. Correlated risks (same team, same unknown) widen the real range.")
    notes.append("Sum of 'likely' values (%.1f) is usually below P50; never quote it as the estimate." % sum_m)

    out_lines = []
    w = out_lines.append
    if args.format == "csv":
        w("id,task,optimistic,likely,pessimistic,expected,sd")
        for r in rows:
            w("%s,%s,%g,%g,%g,%.2f,%.2f" % (r[0], '"%s"' % r[1].replace('"', '""'), r[2], r[3], r[4], r[5], r[6]))
        w("TOTAL,,%g,%g,%g,%.2f,%.2f" % (sum_o, sum_m, sum_p, total_mean, total_sd))
        for q in PERCENTILES:
            w("P%d_normal,,,,,%.2f," % (q, normal[q]))
        for q in PERCENTILES:
            if mc:
                w("P%d_montecarlo,,,,,%.2f," % (q, mc[q]))
    elif args.format == "md":
        w("| ID | Task | O | M | P | Expected | SD |")
        w("|---|---|---|---|---|---|---|")
        for r in rows:
            w("| %s | %s | %g | %g | %g | %.1f | %.1f |" % r)
        w("| **Total** | | %g | %g | %g | **%.1f** | **%.1f** |" % (sum_o, sum_m, sum_p, total_mean, total_sd))
        w("")
        w("- Unit: %s" % unit)
        for q in PERCENTILES:
            line = "- P%d: %.1f (normal approx)" % (q, normal[q])
            if mc:
                line += ", %.1f (Monte Carlo, %d trials, %s, seed %d)" % (mc[q], args.mc, args.dist, args.seed)
            w(line)
        for n in notes:
            w("- Note: " + n)
    else:
        w("%-8s %-34s %8s %8s %8s %9s %7s" % ("ID", "Task", "O", "M", "P", "Expected", "SD"))
        for r in rows:
            w("%-8s %-34s %8g %8g %8g %9.1f %7.1f" % (r[0][:8], r[1][:34], r[2], r[3], r[4], r[5], r[6]))
        w("-" * 88)
        w("%-43s %8g %8g %8g %9.1f %7.1f" % ("TOTAL (%d tasks, %s)" % (len(rows), unit), sum_o, sum_m, sum_p, total_mean, total_sd))
        w("")
        w("Normal approximation: " + "  ".join("P%d=%.1f" % (q, normal[q]) for q in PERCENTILES))
        if mc:
            w("Monte Carlo (%d trials, %s, seed %d): " % (args.mc, args.dist, args.seed)
              + "  ".join("P%d=%.1f" % (q, mc[q]) for q in PERCENTILES) + "  mean=%.1f" % mc["mean"])
        for n in notes:
            w("Note: " + n)

    text = "\n".join(out_lines) + "\n"
    if args.out:
        if os.path.exists(args.out):
            fail("output file exists, not overwriting: %s (choose another name or remove it yourself)" % args.out)
        with open(args.out, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        print("wrote " + args.out)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
