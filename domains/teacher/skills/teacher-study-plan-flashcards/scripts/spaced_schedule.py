#!/usr/bin/env python3
"""Generate a spaced-review study calendar up to an exam date (stdlib only).

This is a planning heuristic for *topics/chapters* (not a flashcard scheduler:
use Anki/FSRS for cards). Each topic is first studied on a study day, then
reviewed after expanding gaps (default 1, 3, 7, 14, 30, 60 days), skipping rest
days and dropping reviews that would land on or after the exam. Every topic
also gets a final review in the last days before the exam.

Input: a text file with one topic per line (order = study order), or a CSV
with a 'topic' column. Blank lines and lines starting with # are ignored.

Output: CSV (date, weekday, kind, topic) to stdout or --out, plus a load
summary on stderr (max items per day, days over --max-per-day).

Safety: reads one file; writes only stdout or a new --out file (refuses to
overwrite unless --force). No network access.

Usage:
  python3 spaced_schedule.py topics.txt --start 2027-01-04 --exam 2027-03-15
  python3 spaced_schedule.py topics.txt --start 2027-01-04 --exam 2027-03-15 \
      --new-per-day 2 --rest-days sun --intervals 1,4,10,25 --out plan.csv
"""
import argparse
import csv
import datetime as dt
import os
import sys
from collections import defaultdict

DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def read_topics(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        text = fh.read()
    lines = text.splitlines()
    if lines and lines[0].strip().lower().startswith("topic"):
        return [r["topic"].strip() for r in csv.DictReader(lines) if r.get("topic", "").strip()]
    return [l.strip() for l in lines if l.strip() and not l.strip().startswith("#")]


def next_study_day(d, rest):
    while DAYS[d.weekday()] in rest:
        d += dt.timedelta(days=1)
    return d


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("topics")
    ap.add_argument("--start", required=True, help="first study day, YYYY-MM-DD")
    ap.add_argument("--exam", required=True, help="exam date, YYYY-MM-DD (no study scheduled on it)")
    ap.add_argument("--new-per-day", type=int, default=1, help="new topics per study day (default 1)")
    ap.add_argument("--intervals", default="1,3,7,14,30,60", help="review gaps in days after first study")
    ap.add_argument("--rest-days", default="", help="comma list of weekdays off, e.g. sun or sat,sun")
    ap.add_argument("--final-window", type=int, default=3, help="days before exam for a final pass (default 3)")
    ap.add_argument("--max-per-day", type=int, default=6, help="warn when a day has more items than this")
    ap.add_argument("--out")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    start = dt.date.fromisoformat(args.start)
    exam = dt.date.fromisoformat(args.exam)
    if exam <= start:
        sys.exit("error: exam must be after start")
    rest = {d.strip().lower()[:3] for d in args.rest_days.split(",") if d.strip()}
    if rest - set(DAYS):
        sys.exit(f"error: unknown rest day(s) {sorted(rest - set(DAYS))}")
    if len(rest) == 7:
        sys.exit("error: every day is a rest day")
    intervals = [int(x) for x in args.intervals.split(",") if x.strip()]
    topics = read_topics(args.topics)
    if not topics:
        sys.exit("error: no topics found")

    plan = defaultdict(list)  # date -> [(kind, topic)]
    day = next_study_day(start, rest)
    final_start = exam - dt.timedelta(days=args.final_window)
    unscheduled = []
    for i in range(0, len(topics), args.new_per_day):
        batch = topics[i:i + args.new_per_day]
        if day >= final_start:
            unscheduled.extend(batch)
            continue
        for t in batch:
            plan[day].append(("learn", t))
            for gap in intervals:
                r = next_study_day(day + dt.timedelta(days=gap), rest)
                if r >= final_start:
                    break
                plan[r].append((f"review +{gap}d", t))
        day = next_study_day(day + dt.timedelta(days=1), rest)

    # final pass: spread all learned topics over the final window
    learned = [t for t in topics if t not in unscheduled]
    fdays = [final_start + dt.timedelta(days=k) for k in range(args.final_window)
             if final_start + dt.timedelta(days=k) < exam]
    fdays = [d for d in fdays if DAYS[d.weekday()] not in rest] or fdays
    for k, t in enumerate(learned):
        if fdays:
            plan[fdays[k % len(fdays)]].append(("final review", t))

    rows = []
    for d in sorted(plan):
        for kind, t in plan[d]:
            rows.append([d.isoformat(), DAYS[d.weekday()], kind, t])

    if args.out:
        if os.path.exists(args.out) and not args.force:
            sys.exit(f"error: {args.out} exists; pass --force to overwrite")
        fh = open(args.out, "w", encoding="utf-8", newline="")
    else:
        fh = sys.stdout
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["date", "weekday", "kind", "topic"])
    w.writerows(rows)
    if args.out:
        fh.close()

    loads = {d: len(v) for d, v in plan.items()}
    peak = max(loads.values())
    over = [d.isoformat() for d, n in sorted(loads.items()) if n > args.max_per_day]
    print(f"topics: {len(topics)} · scheduled: {len(learned)} · study days used: {len(loads)} · "
          f"peak items/day: {peak}", file=sys.stderr)
    if over:
        print(f"warning: {len(over)} day(s) above {args.max_per_day} items: {', '.join(over[:8])}"
              f"{' …' if len(over) > 8 else ''}", file=sys.stderr)
    if unscheduled:
        print(f"warning: {len(unscheduled)} topic(s) could not be first-studied before the final window: "
              f"{', '.join(unscheduled)}. Raise --new-per-day or start earlier.", file=sys.stderr)
    if args.out:
        print(f"wrote {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
