#!/usr/bin/env python3
"""Find missing, empty and suspicious frames in rendered image sequences.

Read-only: it lists a folder, never writes, moves or deletes anything.

Usage:
  python3 frame_sequence_gaps.py RENDER_DIR [--start N] [--end N] [--json]
                                 [--small-ratio 0.5]

What it reports, per sequence (files grouped by name prefix, padding and extension,
for example shot010_####.exr):
  - missing frame numbers between start and end (default: first..last found)
  - zero-byte files (crashed or interrupted writes)
  - files much smaller than the median size (default < 50%): often black,
    partially written or failed-texture frames; open them and look
  - duplicate frame numbers written with different padding

Exit code: 0 when every sequence is complete and no file is empty, 1 when
anything is missing or empty, 2 on usage errors.
"""
import argparse
import json
import os
import re
import statistics
import sys

FRAME_RE = re.compile(r"^(?P<prefix>.*?)(?P<num>\d+)(?P<ext>\.[A-Za-z0-9]+)$")
IMAGE_EXT = {".exr", ".png", ".jpg", ".jpeg", ".tif", ".tiff", ".dpx", ".tga", ".bmp", ".webp", ".hdr"}


def compress_ranges(nums):
    """[1,2,3,7,9,10] -> '1-3, 7, 9-10'."""
    if not nums:
        return ""
    nums = sorted(nums)
    parts, start, prev = [], nums[0], nums[0]
    for n in nums[1:]:
        if n == prev + 1:
            prev = n
            continue
        parts.append(f"{start}-{prev}" if start != prev else f"{start}")
        start = prev = n
    parts.append(f"{start}-{prev}" if start != prev else f"{start}")
    return ", ".join(parts)


def scan(folder, start=None, end=None, small_ratio=0.5):
    groups = {}
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        if not os.path.isfile(path):
            continue
        m = FRAME_RE.match(name)
        if not m or m.group("ext").lower() not in IMAGE_EXT:
            continue
        key = (m.group("prefix"), m.group("ext").lower())
        num_str = m.group("num")
        groups.setdefault(key, []).append((int(num_str), len(num_str), name, os.path.getsize(path)))

    results = []
    for (prefix, ext), frames in sorted(groups.items()):
        pads = sorted({f[1] for f in frames})
        pattern = f"{prefix}{'#' * pads[0]}{ext}" if len(pads) == 1 else f"{prefix}<mixed padding>{ext}"
        numbers = sorted({f[0] for f in frames})
        lo = start if start is not None else numbers[0]
        hi = end if end is not None else numbers[-1]
        frames = [f for f in frames if lo <= f[0] <= hi]
        numbers = sorted({f[0] for f in frames})
        present = set(numbers)
        missing = [n for n in range(lo, hi + 1) if n not in present]
        empty = sorted(f[2] for f in frames if f[3] == 0)
        sizes = [f[3] for f in frames if f[3] > 0]
        median = statistics.median(sizes) if sizes else 0
        small = sorted(f[2] for f in frames if 0 < f[3] < median * small_ratio) if median else []
        seen, dupes = {}, []
        for n, pad, name, _ in frames:
            if n in seen:
                dupes.append(f"{seen[n]} / {name}")
            else:
                seen[n] = name
        results.append({
            "sequence": pattern,
            "range_checked": [lo, hi],
            "found": len(numbers),
            "expected": hi - lo + 1,
            "missing": missing,
            "missing_ranges": compress_ranges(missing),
            "empty_files": empty,
            "suspiciously_small": small,
            "median_bytes": int(median),
            "duplicate_numbers": dupes,
        })
    return results


def main(argv=None):
    ap = argparse.ArgumentParser(description="Find gaps in rendered image sequences (read-only).")
    ap.add_argument("folder")
    ap.add_argument("--start", type=int, help="first expected frame (default: first found)")
    ap.add_argument("--end", type=int, help="last expected frame (default: last found)")
    ap.add_argument("--small-ratio", type=float, default=0.5,
                    help="flag files smaller than this fraction of the median size (default 0.5)")
    ap.add_argument("--json", action="store_true", help="print JSON instead of a bulleted list")
    args = ap.parse_args(argv)

    if not os.path.isdir(args.folder):
        print(f"Not a folder: {args.folder}", file=sys.stderr)
        return 2
    if args.start is not None and args.end is not None and args.start > args.end:
        print("--start must be <= --end", file=sys.stderr)
        return 2

    results = scan(args.folder, args.start, args.end, args.small_ratio)
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        if not results:
            print("- No numbered image sequences found.")
        for r in results:
            ok = not r["missing"] and not r["empty_files"]
            print(f"- Sequence {r['sequence']}: {r['found']}/{r['expected']} frames "
                  f"({r['range_checked'][0]}-{r['range_checked'][1]}) -> {'COMPLETE' if ok else 'INCOMPLETE'}")
            if r["missing"]:
                print(f"  - Missing ({len(r['missing'])}): {r['missing_ranges']}")
            if r["empty_files"]:
                print(f"  - Zero-byte files ({len(r['empty_files'])}): {', '.join(r['empty_files'][:20])}")
            if r["suspiciously_small"]:
                print(f"  - Smaller than {int(args.small_ratio * 100)}% of median ({len(r['suspiciously_small'])}), open and check: "
                      f"{', '.join(r['suspiciously_small'][:20])}")
            if r["duplicate_numbers"]:
                print(f"  - Same frame number twice: {'; '.join(r['duplicate_numbers'][:10])}")
    bad = any(r["missing"] or r["empty_files"] for r in results)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
