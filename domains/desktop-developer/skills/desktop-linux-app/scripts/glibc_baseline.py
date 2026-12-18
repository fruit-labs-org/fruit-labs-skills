#!/usr/bin/env python3
"""Report the highest GLIBC / GLIBCXX / CXXABI symbol versions a Linux binary needs.

Usage:
  glibc_baseline.py BINARY [BINARY ...] [--max 2.39]
  objdump -T BINARY > syms.txt; glibc_baseline.py --from-file syms.txt [--max 2.39]

Runs `objdump -T` (binutils) read-only when given binaries. Changes nothing.
Exit code 1 if the highest GLIBC version is above --max, 2 on usage errors.
"""
import argparse
import re
import shutil
import subprocess
import sys

PATTERN = re.compile(r"\b(GLIBC|GLIBCXX|CXXABI)_(\d+(?:\.\d+)*)\b")


def parse(text):
    found = {}
    for lib, ver in PATTERN.findall(text):
        key = tuple(int(p) for p in ver.split("."))
        if lib not in found or key > found[lib]:
            found[lib] = key
    return found


def fmt(v):
    return ".".join(str(p) for p in v)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("binaries", nargs="*", help="ELF files to inspect")
    ap.add_argument("--from-file", help="read saved `objdump -T` output instead of running objdump")
    ap.add_argument("--max", help="highest GLIBC version allowed, e.g. 2.39 for Ubuntu 24.04")
    args = ap.parse_args()

    texts = []
    if args.from_file:
        with open(args.from_file, encoding="utf-8", errors="replace") as fh:
            texts.append((args.from_file, fh.read()))
    if args.binaries:
        if not shutil.which("objdump"):
            print("objdump not found; install binutils on the Linux build host, or use --from-file", file=sys.stderr)
            return 2
        for b in args.binaries:
            res = subprocess.run(["objdump", "-T", b], capture_output=True, text=True)
            if res.returncode != 0:
                print(f"{b}: objdump failed: {res.stderr.strip()}", file=sys.stderr)
                return 2
            texts.append((b, res.stdout))
    if not texts:
        ap.print_usage(sys.stderr)
        return 2

    limit = tuple(int(p) for p in args.max.split(".")) if args.max else None
    status = 0
    for name, text in texts:
        found = parse(text)
        if not found:
            print(f"{name}: no versioned glibc symbols (static, non-ELF, or not dynamically linked)")
            continue
        parts = ", ".join(f"{lib} {fmt(v)}" for lib, v in sorted(found.items()))
        print(f"{name}: needs {parts}")
        if limit and "GLIBC" in found:
            if found["GLIBC"] > limit:
                print(f"  FAIL: GLIBC {fmt(found['GLIBC'])} > allowed {args.max}. Build on an older base.")
                status = 1
            else:
                print(f"  PASS: GLIBC {fmt(found['GLIBC'])} <= {args.max}")
    return status


if __name__ == "__main__":
    sys.exit(main())
