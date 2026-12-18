#!/usr/bin/env python3
"""Check a web game build folder against common portal limits.

Read-only: it never modifies or deletes anything.

Usage:
  python3 check_web_build.py dist [--initial FILE ...]

--initial lists files (relative to the build folder) loaded before gameplay
starts; their total is compared with first-load budgets. Without it, the
whole build is treated as the initial download (worst case).

Limits checked (verify current values in references/portals.md):
  itch.io: index.html at root, <=1000 files, <=500 MB extracted,
           <=200 MB per file, path <=240 chars
  CrazyGames: initial <=50 MB (<=20 MB for mobile homepage),
              total <=250 MB, <=1500 files
  Poki guidance: ~8-10 MB first load
"""
import argparse
import os
import sys

MB = 1024 * 1024


def human(n):
    return f"{n / MB:.2f} MB"


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("build_dir")
    ap.add_argument("--initial", nargs="*", default=None,
                    help="files loaded before gameplay start")
    ap.add_argument("--top", type=int, default=10, help="show N largest files")
    args = ap.parse_args()

    root = os.path.abspath(args.build_dir)
    if not os.path.isdir(root):
        print(f"ERROR: not a folder: {root}")
        return 2

    files = []
    for dirpath, _dirs, names in os.walk(root):
        for n in names:
            p = os.path.join(dirpath, n)
            if os.path.islink(p):
                continue
            rel = os.path.relpath(p, root)
            files.append((rel, os.path.getsize(p)))

    total = sum(s for _, s in files)
    fails, warns = [], []

    if not os.path.isfile(os.path.join(root, "index.html")):
        fails.append("index.html missing at build root (itch.io requires it)")
    if len(files) > 1000:
        fails.append(f"{len(files)} files > 1000 (itch.io)")
    if len(files) > 1500:
        fails.append(f"{len(files)} files > 1500 (CrazyGames)")
    if total > 500 * MB:
        fails.append(f"total {human(total)} > 500 MB (itch.io)")
    if total > 250 * MB:
        warns.append(f"total {human(total)} > 250 MB (CrazyGames total with SDK)")
    for rel, size in files:
        if size > 200 * MB:
            fails.append(f"{rel} is {human(size)} > 200 MB (itch.io per-file)")
        if len(rel) > 240:
            fails.append(f"path longer than 240 chars: {rel[:60]}...")
        if " " in rel:
            warns.append(f"space in path (fragile in URLs): {rel}")

    if args.initial:
        lookup = dict(files)
        missing = [f for f in args.initial if f not in lookup]
        for m in missing:
            warns.append(f"--initial file not found: {m}")
        initial = sum(lookup.get(f, 0) for f in args.initial)
        label = "initial (listed files)"
    else:
        initial = total
        label = "initial (whole build, worst case)"

    if initial > 50 * MB:
        fails.append(f"{label} {human(initial)} > 50 MB (CrazyGames)")
    elif initial > 20 * MB:
        warns.append(f"{label} {human(initial)} > 20 MB (no CrazyGames mobile homepage)")
    elif initial > 10 * MB:
        warns.append(f"{label} {human(initial)} > 10 MB (above Poki 8-10 MB guidance)")

    print(f"Build: {root}")
    print(f"Files: {len(files)}   Total: {human(total)}   {label}: {human(initial)}")
    print(f"Largest {args.top}:")
    for rel, size in sorted(files, key=lambda x: -x[1])[: args.top]:
        print(f"  {human(size):>10}  {rel}")
    for w in warns:
        print(f"WARN: {w}")
    for f in fails:
        print(f"FAIL: {f}")
    print("RESULT:", "FAIL" if fails else ("PASS with warnings" if warns else "PASS"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
