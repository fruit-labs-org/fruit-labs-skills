#!/usr/bin/env python3
"""Prove that the copied frames equal the rendered ones, before the machine is destroyed.

On the render machine:  frame_manifest.py make FRAMES_DIR > manifest.sha256
At home:                frame_manifest.py verify HOME_DIR manifest.sha256 [--expect 1800] [--min-kb 50]

Exit 0 only if every listed file is present with the same checksum, none is under the size
floor, and the count matches --expect. It only reads files.
"""
import argparse, hashlib, sys
from pathlib import Path

EXT = {".png", ".exr", ".jpg", ".jpeg", ".tif", ".tiff"}


def digest(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("mode", choices=["make", "verify"])
ap.add_argument("folder", type=Path)
ap.add_argument("manifest", nargs="?", type=Path)
ap.add_argument("--expect", type=int)
ap.add_argument("--min-kb", type=float, default=1.0)
a = ap.parse_args()
if not a.folder.is_dir():
    sys.exit(f"not a folder: {a.folder}")

if a.mode == "make":
    files = sorted(p for p in a.folder.rglob("*") if p.is_file() and p.suffix.lower() in EXT)
    if not files:
        sys.exit("no frames found")
    for p in files:
        print(f"{digest(p)}  {p.relative_to(a.folder).as_posix()}")
    sys.exit(0)

if not a.manifest:
    ap.error("verify needs a manifest file")
want = dict(line.split("  ", 1)[::-1] for line in a.manifest.read_text().splitlines() if line.strip())
bad = []
for name, sha in want.items():
    p = a.folder / name
    if not p.is_file():
        bad.append(f"MISSING {name}")
    elif p.stat().st_size < a.min_kb * 1024:
        bad.append(f"SMALL   {name}")
    elif digest(p) != sha:
        bad.append(f"CHANGED {name}")
if not want:
    bad.append("EMPTY manifest")
if a.expect is not None and len(want) != a.expect:
    bad.append(f"COUNT   manifest has {len(want)}, expected {a.expect}")
print("\n".join(bad[:40]))
print(f"{len(want)} listed, {len(bad)} problems")
sys.exit(1 if bad else 0)
