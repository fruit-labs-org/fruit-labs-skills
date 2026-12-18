#!/usr/bin/env python3
"""Check app-store image assets (PNG/JPEG) against store size presets.

Stdlib only. Reads image headers; never modifies files.

Usage:
  python3 check_store_assets.py --list-stores
  python3 check_store_assets.py --store apple-iphone-6.9 shots/*.png
Exit code 0 when every file passes, 1 otherwise.

Presets reflect official specs checked 2026-12-18; re-check the store pages
(see references/sources.md) before a large shoot.
"""
import argparse
import os
import struct
import sys


def _exact(*sizes):
    allowed = set()
    for w, h in sizes:
        allowed.add((w, h))
        allowed.add((h, w))  # landscape
    return allowed


PRESETS = {
    "apple-iphone-6.9": {
        "desc": "App Store iPhone 6.9-inch screenshots (portrait or landscape)",
        "exact": _exact((1320, 2868), (1290, 2796), (1260, 2736)),
        "formats": {"png", "jpeg"}, "alpha_ok": True, "count": (1, 10),
    },
    "apple-ipad-13": {
        "desc": "App Store iPad 13-inch screenshots (portrait or landscape)",
        "exact": _exact((2064, 2752), (2048, 2732)),
        "formats": {"png", "jpeg"}, "alpha_ok": True, "count": (1, 10),
    },
    "apple-icon": {
        "desc": "App Store marketing icon 1024x1024, no alpha",
        "exact": {(1024, 1024)}, "formats": {"png"}, "alpha_ok": False,
    },
    "play-phone": {
        "desc": "Google Play phone screenshots: sides 320-3840 px, long side <= 2x short side, no alpha",
        "range": (320, 3840), "max_ratio": 2.0,
        "formats": {"png", "jpeg"}, "alpha_ok": False, "count": (2, 8),
    },
    "play-feature-graphic": {
        "desc": "Google Play feature graphic 1024x500, JPEG or 24-bit PNG, no alpha",
        "exact": {(1024, 500)}, "formats": {"png", "jpeg"}, "alpha_ok": False,
    },
    "play-icon": {
        "desc": "Google Play icon 512x512 32-bit PNG, max 1024 KB",
        "exact": {(512, 512)}, "formats": {"png"}, "alpha_ok": True,
        "max_bytes": 1024 * 1024,
    },
}


def read_image_info(path):
    """Return (format, width, height, has_alpha) or raise ValueError."""
    with open(path, "rb") as f:
        head = f.read(32)
        if head[:8] == b"\x89PNG\r\n\x1a\n":
            if head[12:16] != b"IHDR":
                raise ValueError("PNG without IHDR")
            w, h = struct.unpack(">II", head[16:24])
            color_type = head[25]
            has_alpha = color_type in (4, 6)
            if not has_alpha:
                # palette/greyscale/RGB images may carry a tRNS chunk
                f.seek(8)
                while True:
                    hdr = f.read(8)
                    if len(hdr) < 8:
                        break
                    length, ctype = struct.unpack(">I4s", hdr)
                    if ctype == b"tRNS":
                        has_alpha = True
                        break
                    if ctype == b"IDAT" or ctype == b"IEND":
                        break
                    f.seek(length + 4, os.SEEK_CUR)
            return "png", w, h, has_alpha
        if head[:2] == b"\xff\xd8":
            f.seek(2)
            while True:
                b = f.read(1)
                while b and b != b"\xff":
                    b = f.read(1)
                while b == b"\xff":
                    b = f.read(1)
                if not b:
                    raise ValueError("JPEG without SOF marker")
                marker = b[0]
                if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                    continue
                seg_len = struct.unpack(">H", f.read(2))[0]
                if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                              0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                    _precision, h, w = struct.unpack(">BHH", f.read(5))
                    return "jpeg", w, h, False
                f.seek(seg_len - 2, os.SEEK_CUR)
    raise ValueError("not a PNG or JPEG file")


def check(path, preset):
    problems = []
    try:
        fmt, w, h, alpha = read_image_info(path)
    except (OSError, ValueError, struct.error) as e:
        return [f"unreadable: {e}"], None
    if fmt not in preset["formats"]:
        problems.append(f"format {fmt} not allowed ({', '.join(sorted(preset['formats']))})")
    if "exact" in preset and (w, h) not in preset["exact"]:
        allowed = ", ".join(f"{a}x{b}" for a, b in sorted(preset["exact"]))
        problems.append(f"size {w}x{h} not in accepted sizes: {allowed}")
    if "range" in preset:
        lo, hi = preset["range"]
        if not (lo <= w <= hi and lo <= h <= hi):
            problems.append(f"size {w}x{h}: each side must be {lo}-{hi} px")
        if max(w, h) > preset["max_ratio"] * min(w, h):
            problems.append(f"size {w}x{h}: long side exceeds {preset['max_ratio']}x short side")
    if alpha and not preset["alpha_ok"]:
        problems.append("has alpha/transparency; export without alpha")
    if "max_bytes" in preset:
        size = os.path.getsize(path)
        if size > preset["max_bytes"]:
            problems.append(f"file is {size} bytes; max {preset['max_bytes']}")
    return problems, (fmt, w, h, alpha)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--store", choices=sorted(PRESETS))
    p.add_argument("--list-stores", action="store_true")
    p.add_argument("files", nargs="*")
    a = p.parse_args(argv)
    if a.list_stores:
        for k in sorted(PRESETS):
            print(f"{k:22} {PRESETS[k]['desc']}")
        return 0
    if not a.store or not a.files:
        p.error("--store and at least one file are required")
    preset = PRESETS[a.store]
    failed = 0
    for path in a.files:
        problems, info = check(path, preset)
        if problems:
            failed += 1
            print(f"FAIL {path}: " + "; ".join(problems))
        else:
            fmt, w, h, alpha = info
            print(f"OK   {path}: {fmt} {w}x{h}{' alpha' if alpha else ''}")
    set_problem = False
    if "count" in preset:
        lo, hi = preset["count"]
        if not lo <= len(a.files) <= hi:
            set_problem = True
            print(f"FAIL set: {len(a.files)} files; {a.store} needs {lo}-{hi}")
    print(f"{len(a.files) - failed} of {len(a.files)} files passed"
          + ("; set count wrong" if set_problem else ""))
    return 1 if failed or set_problem else 0


if __name__ == "__main__":
    sys.exit(main())
