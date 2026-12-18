#!/usr/bin/env python3
"""Summarise tagged playtest notes into a ranked issue table.

Read-only: reads a CSV, prints Markdown. Optional --out writes a new file
and refuses to overwrite an existing one.

Input CSV columns (header required):
  player,timestamp,location,observation,quote,tag,severity[,issue]
  tag:      bug | usability | design | opinion
  severity: 1 cosmetic, 2 minor, 3 major, 4 blocker
  issue:    optional short key to merge duplicate observations
            (default: location + first 40 chars of observation)

Priority = max severity x number of distinct players affected.

Usage:
  python3 playtest_summary.py notes.csv [--out summary.md]
"""
import argparse
import csv
import os
import sys
from collections import defaultdict

TAGS = ("bug", "usability", "design", "opinion")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv_file")
    ap.add_argument("--out", help="write Markdown here (must not exist)")
    args = ap.parse_args()

    if not os.path.isfile(args.csv_file):
        print(f"ERROR: file not found: {args.csv_file}", file=sys.stderr)
        return 2

    issues = defaultdict(lambda: {"players": set(), "sev": 0, "tag": "", "n": 0,
                                  "example": ""})
    players, problems = set(), []
    with open(args.csv_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        need = {"player", "observation", "tag", "severity"}
        missing = need - set(reader.fieldnames or [])
        if missing:
            print(f"ERROR: missing columns: {', '.join(sorted(missing))}", file=sys.stderr)
            return 2
        for i, row in enumerate(reader, start=2):
            tag = (row.get("tag") or "").strip().lower()
            if tag not in TAGS:
                problems.append(f"line {i}: unknown tag '{tag}'")
                continue
            try:
                sev = int((row.get("severity") or "").strip())
                if not 1 <= sev <= 4:
                    raise ValueError
            except ValueError:
                problems.append(f"line {i}: severity must be 1-4")
                continue
            obs = (row.get("observation") or "").strip()
            key = (row.get("issue") or "").strip() or \
                f"{(row.get('location') or '').strip()} | {obs[:40]}"
            p = (row.get("player") or "").strip()
            players.add(p)
            it = issues[(tag, key)]
            it["players"].add(p)
            it["sev"] = max(it["sev"], sev)
            it["tag"] = tag
            it["n"] += 1
            it["example"] = it["example"] or obs

    lines = [f"# Playtest summary", "",
             f"Players: {len(players)}   Issues: {len(issues)}", ""]
    for tag in TAGS:
        rows = [(k[1], v) for k, v in issues.items() if k[0] == tag]
        if not rows:
            continue
        rows.sort(key=lambda kv: (-kv[1]["sev"] * len(kv[1]["players"]),
                                  -len(kv[1]["players"])))
        lines += [f"## {tag} ({len(rows)})", "",
                  "| Priority | Players | Max sev | Notes | Issue | Example |",
                  "|---|---|---|---|---|---|"]
        for key, v in rows:
            pr = v["sev"] * len(v["players"])
            ex = v["example"].replace("|", "/")[:80]
            lines.append(f"| {pr} | {len(v['players'])}/{len(players)} | {v['sev']} | "
                         f"{v['n']} | {key.replace('|', '/')} | {ex} |")
        lines.append("")
    if problems:
        lines += ["## Skipped rows", ""] + [f"- {p}" for p in problems] + [""]

    text = "\n".join(lines)
    if args.out:
        if os.path.exists(args.out):
            print(f"ERROR: {args.out} exists; choose another name", file=sys.stderr)
            return 1
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"Wrote {args.out}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
