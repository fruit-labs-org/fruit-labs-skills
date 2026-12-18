#!/usr/bin/env python3
"""Preflight raster images and PDFs before you send them anywhere. Read-only.

Images (needs Pillow):
    python3 preflight_image.py photo.jpg --size-mm 91x61 --min-dpi 300
    python3 preflight_image.py post.png --px 1080x1350
    python3 preflight_image.py print.tif --size-mm 216x303 --cmyk --max-tac 300
PDFs (needs pdfinfo from poppler, optional):
    python3 preflight_image.py card.pdf --size-mm 91x61

Checks: pixel size, effective DPI at the given physical size, colour mode,
embedded ICC profile, alpha channel, and (for CMYK) total area coverage (TAC).
Exit code 0 = all PASS, 1 = at least one FAIL. WARN lines don't fail.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys

MM_PER_IN = 25.4
PT_PER_MM = 72 / 25.4


def size_arg(text):
    try:
        w, h = text.lower().split("x")
        return float(w), float(h)
    except ValueError:
        raise argparse.ArgumentTypeError("use WIDTHxHEIGHT, e.g. 91x61")


class Report:
    def __init__(self):
        self.failed = False

    def line(self, level, msg):
        if level == "FAIL":
            self.failed = True
        print("  %-4s %s" % (level, msg))


def icc_name(im):
    data = im.info.get("icc_profile")
    if not data:
        return None
    try:
        from io import BytesIO
        from PIL import ImageCms
        prof = ImageCms.ImageCmsProfile(BytesIO(data))
        return ImageCms.getProfileDescription(prof).strip()
    except Exception:
        return "embedded (unreadable)"


def check_image(path, a, r):
    from PIL import Image
    im = Image.open(path)
    w, h = im.size
    print("%s: %s %dx%d px, mode %s" % (path, im.format, w, h, im.mode))

    if a.px:
        tw, th = int(a.px[0]), int(a.px[1])
        r.line("PASS" if (w, h) == (tw, th) else "FAIL", "pixel size %dx%d (want %dx%d)" % (w, h, tw, th))

    if a.size_mm:
        mw, mh = a.size_mm
        # Compare orientation-agnostic so a rotated file still gets a sensible DPI.
        if (w >= h) != (mw >= mh):
            r.line("WARN", "image orientation differs from the target size; check rotation")
        dpi_w = w / (mw / MM_PER_IN)
        dpi_h = h / (mh / MM_PER_IN)
        eff = min(dpi_w, dpi_h)
        need_w = int(round(mw / MM_PER_IN * a.min_dpi))
        need_h = int(round(mh / MM_PER_IN * a.min_dpi))
        r.line("PASS" if eff >= a.min_dpi - 0.5 else "FAIL",
               "effective %.0f dpi at %gx%g mm (need %d; that is %dx%d px)" % (eff, mw, mh, a.min_dpi, need_w, need_h))
        ratio_img, ratio_tgt = w / float(h), mw / mh
        if abs(ratio_img - ratio_tgt) / ratio_tgt > 0.01:
            r.line("WARN", "aspect ratio %.3f vs target %.3f: it will be cropped or distorted" % (ratio_img, ratio_tgt))
        meta = im.info.get("dpi")
        if meta and abs(float(meta[0]) - eff) > 2:
            r.line("WARN", "metadata says %.0f dpi; printers go by pixels, but set it to avoid questions" % float(meta[0]))

    name = icc_name(im)
    r.line("PASS" if name else "WARN", "ICC profile: %s" % (name or "none (viewers assume sRGB)"))

    if a.cmyk:
        r.line("PASS" if im.mode == "CMYK" else "FAIL", "colour mode %s (want CMYK)" % im.mode)
    elif im.mode == "CMYK":
        r.line("WARN", "CMYK file: screens and social platforms expect sRGB")
    elif im.mode not in ("RGB", "RGBA", "L", "LA", "P"):
        r.line("WARN", "unusual mode %s" % im.mode)

    if "A" in im.getbands():
        alpha_min = im.getchannel("A").getextrema()[0]
        if alpha_min < 255:
            r.line("WARN" if not a.no_alpha else "FAIL", "has transparency (JPEG and most print RIPs need it flattened)")

    if im.mode == "CMYK":
        # Total area coverage: max of C+M+Y+K over the image, in percent.
        small = im.copy()
        small.thumbnail((800, 800))
        c, m, y, k = [list(ch.getdata()) for ch in small.split()]
        tac = max((c[i] + m[i] + y[i] + k[i]) for i in range(len(c))) * 100.0 / 255.0
        r.line("PASS" if tac <= a.max_tac + 0.5 else "FAIL",
               "max total ink %.0f%% (limit %d%%; ask the printer, often 300-340%% coated)" % (tac, a.max_tac))


def check_pdf(path, a, r):
    print("%s: PDF" % path)
    if not shutil.which("pdfinfo"):
        r.line("WARN", "pdfinfo not found; install poppler to check PDFs")
        return
    out = subprocess.run(["pdfinfo", "-box", path], capture_output=True, text=True).stdout
    pages = re.search(r"Pages:\s+(\d+)", out)
    size = re.search(r"Page size:\s+([\d.]+) x ([\d.]+) pts", out)
    if pages:
        r.line("INFO", "%s page(s)" % pages.group(1))
    if size:
        pw, ph = float(size.group(1)) / PT_PER_MM, float(size.group(2)) / PT_PER_MM
        msg = "page %.1f x %.1f mm" % (pw, ph)
        if a.size_mm:
            ok = abs(pw - a.size_mm[0]) <= 0.5 and abs(ph - a.size_mm[1]) <= 0.5
            r.line("PASS" if ok else "FAIL", msg + " (want %gx%g incl. bleed)" % a.size_mm)
        else:
            r.line("INFO", msg)
    trim = re.search(r"TrimBox:\s+([\d.\s-]+)", out)
    media = re.search(r"MediaBox:\s+([\d.\s-]+)", out)
    if trim and media and trim.group(1).split() == media.group(1).split():
        r.line("WARN", "TrimBox = MediaBox: fine if the page includes bleed and the printer knows the trim size")
    fonts = subprocess.run(["pdffonts", path], capture_output=True, text=True).stdout if shutil.which("pdffonts") else ""
    for row in fonts.splitlines()[2:]:
        cols = row.split()
        # pdffonts columns end with: emb sub uni object-num gen; emb is 5th from the end.
        if len(cols) >= 5 and cols[-5] == "no":
            r.line("FAIL", "font not embedded: %s" % cols[0])
        if "Type 3" in row:
            r.line("WARN", "Type 3 font %s (variable/system font?): some RIPs reject it; "
                   "use a static TTF/OTF via @font-face or outline the text" % cols[0])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--size-mm", type=size_arg, help="physical size incl. bleed, e.g. 91x61")
    ap.add_argument("--px", type=size_arg, help="exact pixel size wanted, e.g. 1080x1350")
    ap.add_argument("--min-dpi", type=int, default=300)
    ap.add_argument("--cmyk", action="store_true", help="require CMYK")
    ap.add_argument("--max-tac", type=int, default=300, help="total ink limit in %% (default 300)")
    ap.add_argument("--no-alpha", action="store_true", help="fail on transparency")
    a = ap.parse_args()

    r = Report()
    for f in a.files:
        if not os.path.isfile(f):
            print("%s: not found" % f)
            r.failed = True
            continue
        if f.lower().endswith(".pdf"):
            check_pdf(f, a, r)
        else:
            try:
                check_image(f, a, r)
            except ImportError:
                sys.exit("Pillow is needed: python3 -m pip install --user pillow")
    print("RESULT: %s" % ("FAIL" if r.failed else "PASS"))
    sys.exit(1 if r.failed else 0)


if __name__ == "__main__":
    main()
