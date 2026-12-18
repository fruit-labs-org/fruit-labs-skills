#!/usr/bin/env python3
"""Morning check for a farm render: count frames per shot, find missing and suspiciously small files.

  python3 count_frames.py <render_root> --shots shots.csv [--min-kb 1024] [--ext png]
  python3 count_frames.py <render_root> --range s01=1-248 --range s02=233-488

<render_root>/<shot>/[<timestamp>/]######.png  (Flamenco's simple render adds a timestamp folder; the newest wins)
shots.csv: shot,first,last   (render range incl. handles)
Exit 1 if anything is missing or too small. Never deletes anything.
"""
import argparse, csv, os, re, sys

ap = argparse.ArgumentParser()
ap.add_argument("root"); ap.add_argument("--shots", default=""); ap.add_argument("--range", action="append", default=[])
ap.add_argument("--min-kb", type=int, default=1024, help="16-bit 4K PNGs are 20-60 MB; a 1 MB file is usually a black or broken frame")
ap.add_argument("--ext", default="png")
a = ap.parse_args()
shots = []
if a.shots:
    for row in csv.reader(open(a.shots)):
        if row and not row[0].startswith("#") and row[0] != "shot":
            shots.append((row[0], int(row[1]), int(row[2])))
for r in a.range:
    n, span = r.split("="); f, l = span.split("-"); shots.append((n, int(f), int(l)))
bad = 0
for name, first, last in shots:
    d = os.path.join(a.root, name)
    if not os.path.isdir(d):
        print(f"{name}: NO FOLDER {d}"); bad += 1; continue
    subs = sorted(x for x in os.listdir(d) if os.path.isdir(os.path.join(d, x)))
    if subs:
        d = os.path.join(d, subs[-1])
    have = {}
    for fn in os.listdir(d):
        m = re.match(r"^(\d+)\." + a.ext + "$", fn)
        if m:
            have[int(m.group(1))] = os.path.getsize(os.path.join(d, fn))
    want = range(first, last + 1)
    missing = [f for f in want if f not in have]
    small = [f for f in want if f in have and have[f] < a.min_kb * 1024]
    status = "OK" if not missing and not small else "CHECK"
    print(f"{name}: {len(want) - len(missing)}/{len(want)} frames  missing {len(missing)} {missing[:10]}  small {len(small)} {small[:10]}  {status}  ({d})")
    bad += bool(missing or small)
sys.exit(1 if bad else 0)
