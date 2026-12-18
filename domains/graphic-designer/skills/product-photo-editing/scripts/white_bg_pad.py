#!/usr/bin/env python3
"""Place a cut-out product (PNG with alpha) on a pure white square, sized and centred.

    python3 white_bg_pad.py cutout.png main.jpg --size 2000 --fill 0.85
    python3 white_bg_pad.py cutouts/*.png --outdir main/ --size 2000 --fill 0.85 --shadow

- Trims to the visible product (alpha > --alpha-threshold), scales it so its longest
  side is --fill of the canvas, centres it, and saves an sRGB JPEG (quality 92) or PNG.
- Background is exactly RGB 255,255,255 (checked after saving).
- --shadow adds a soft contact shadow under the product (off by default: many
  marketplaces want the main image plain; use shadows on secondary images).
- Never upscales by more than --max-upscale (default 1.0 = never) because enlarged
  cut-outs look soft; it warns instead and tells you the source size you need.
Never overwrites: existing outputs are skipped unless --force.
"""
import argparse
import glob
import os
import sys


def process(src, dst, a, Image, ImageFilter):
    im = Image.open(src)
    if "A" not in im.getbands():
        print("SKIP %s: no alpha channel (cut it out first, e.g. rembg)" % src)
        return False
    im = im.convert("RGBA")
    alpha = im.getchannel("A").point(lambda v: 255 if v > a.alpha_threshold else 0)
    box = alpha.getbbox()
    if not box:
        print("SKIP %s: fully transparent" % src)
        return False
    prod = im.crop(box)
    pw, ph = prod.size
    target = a.size * a.fill
    scale = target / max(pw, ph)
    if scale > a.max_upscale:
        need = int(round(target / a.max_upscale))
        print("WARN %s: product is %dpx, needs %dpx for %.0f%% fill at %dpx; using %.2fx"
              % (src, max(pw, ph), need, a.fill * 100, a.size, a.max_upscale))
        scale = a.max_upscale
    nw, nh = max(1, int(round(pw * scale))), max(1, int(round(ph * scale)))
    prod = prod.resize((nw, nh), Image.LANCZOS)

    canvas = Image.new("RGBA", (a.size, a.size), (255, 255, 255, 255))
    x = (a.size - nw) // 2
    y = (a.size - nh) // 2
    if a.shadow:
        sh = Image.new("L", (a.size, a.size), 0)
        from PIL import ImageDraw
        d = ImageDraw.Draw(sh)
        sw, shh = nw * 0.8, max(6, nh * 0.05)
        cx, cy = a.size / 2.0, y + nh - shh * 0.3
        d.ellipse([cx - sw / 2, cy - shh / 2, cx + sw / 2, cy + shh / 2], fill=int(255 * 0.35))
        sh = sh.filter(ImageFilter.GaussianBlur(max(4, shh)))
        grey = Image.new("RGBA", (a.size, a.size), (0, 0, 0, 255))
        grey.putalpha(sh)
        canvas.alpha_composite(grey)
    canvas.alpha_composite(prod, (x, y))
    out = canvas.convert("RGB")

    if dst.lower().endswith((".jpg", ".jpeg")):
        out.save(dst, quality=92, subsampling=0, optimize=True, dpi=(72, 72))
    else:
        out.save(dst, optimize=True)

    # Check: the four corners must be pure white after compression.
    chk = Image.open(dst).convert("RGB")
    s = a.size - 1
    corners = [chk.getpixel(p) for p in ((0, 0), (s, 0), (0, s), (s, s))]
    ok = all(c == (255, 255, 255) for c in corners)
    print("%s %s -> %s  %dx%d, product %dx%d (%.0f%% of frame)%s" % (
        "OK  " if ok else "WARN", src, dst, a.size, a.size, nw, nh,
        100.0 * max(nw, nh) / a.size, "" if ok else " corners not pure white: %s" % corners))
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+", help="cut-out PNGs, or one PNG plus an output path")
    ap.add_argument("--outdir", help="folder for batch output (JPEGs named like the inputs)")
    ap.add_argument("--size", type=int, default=2000, help="square canvas px (default 2000)")
    ap.add_argument("--fill", type=float, default=0.85, help="longest product side / canvas (default 0.85)")
    ap.add_argument("--shadow", action="store_true")
    ap.add_argument("--alpha-threshold", type=int, default=8)
    ap.add_argument("--max-upscale", type=float, default=1.0)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()

    try:
        from PIL import Image, ImageFilter
    except ImportError:
        sys.exit("Pillow is needed: python3 -m pip install --user pillow")
    if not 0.1 <= a.fill <= 1.0:
        sys.exit("--fill must be between 0.1 and 1.0")

    pairs = []
    if a.outdir:
        os.makedirs(a.outdir, exist_ok=True)
        files = []
        for p in a.inputs:
            files.extend(sorted(glob.glob(p)) or [p])
        for f in files:
            pairs.append((f, os.path.join(a.outdir, os.path.splitext(os.path.basename(f))[0] + ".jpg")))
    elif len(a.inputs) == 2:
        pairs.append((a.inputs[0], a.inputs[1]))
    else:
        sys.exit("give SRC DST, or several SRC with --outdir")

    bad = 0
    for src, dst in pairs:
        if not os.path.isfile(src):
            print("SKIP %s: not found" % src)
            bad += 1
            continue
        if os.path.exists(dst) and not a.force:
            print("SKIP %s: exists (use --force)" % dst)
            continue
        if not process(src, dst, a, Image, ImageFilter):
            bad += 1
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
