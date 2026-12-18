#!/usr/bin/env python3
"""Build a logo delivery pack from SVG masters, using headless Chrome + Pillow.

    python3 logo_pack.py --name acme --out dist/acme-logo \
        --svg primary=logo-primary.svg --svg mono-black=logo-black.svg \
        --svg reversed=logo-white.svg --icon icon.svg --icon-bg "#0B1F3A"

For each --svg VARIANT=file it writes:
    svg/<name>-<variant>.svg                 the master (copy; outline text first!)
    png/<name>-<variant>-<W>.png             transparent PNGs, widths 512/1024/2048 (--widths)
    pdf/<name>-<variant>.pdf                 vector PDF (RGB) for print/sign shops
From --icon (or the first --svg) it writes favicon/app icons:
    favicon/favicon.svg, favicon.ico (16/32/48), apple-touch-icon.png (180, solid bg),
    icon-192.png, icon-512.png (solid bg, for web app manifests)
Plus README.txt with which file to use where.

EPS and CMYK/Pantone files are not made here: see svg_export.sh (Inkscape) and the
print notes in references/. Never overwrites: --out must not exist yet.
Needs: Python 3.8+, Pillow, Google Chrome or Chromium (set CHROME=/path if not found).
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET


def find_chrome():
    env = os.environ.get("CHROME")
    if env:
        return env
    for c in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        p = shutil.which(c)
        if p:
            return p
    mac = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if os.path.exists(mac):
        return mac
    sys.exit("Chrome/Chromium not found; set CHROME=/path/to/chrome")


def svg_size(path):
    root = ET.parse(path).getroot()
    vb = root.get("viewBox")
    if vb:
        parts = [float(v) for v in re.split(r"[ ,]+", vb.strip())]
        return parts[2], parts[3]
    w, h = root.get("width"), root.get("height")
    if w and h:
        num = lambda s: float(re.match(r"[\d.]+", s).group(0))
        return num(w), num(h)
    sys.exit("%s has no viewBox or width/height" % path)


def chrome(args, profile):
    cmd = [find_chrome(), "--headless=new", "--disable-gpu", "--hide-scrollbars",
           "--no-first-run", "--no-default-browser-check",
           "--user-data-dir=" + profile, "--virtual-time-budget=2000"] + args
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)


def raster(svg, out_png, width, tmp, profile, bg=None, square=False, pad=0.0):
    """Render svg to a PNG `width` px wide (square canvas if square=True)."""
    vw, vh = svg_size(svg)
    if square:
        cw = ch = width
        inner = width * (1 - 2 * pad)
        scale = min(inner / vw, inner / vh)
        iw, ih = vw * scale, vh * scale
    else:
        cw, iw = width, width
        ch = ih = int(round(width * vh / vw))
    html = os.path.join(tmp, "r.html")
    with open(html, "w") as f:
        f.write('<!doctype html><html><body style="margin:0;background:%s;width:%dpx;height:%dpx;'
                'display:flex;align-items:center;justify-content:center">'
                '<img src="file://%s" style="width:%.3fpx;height:%.3fpx;display:block"></body></html>'
                % (bg or "transparent", cw, ch, os.path.abspath(svg), iw, ih))
    args = ["--window-size=%d,%d" % (cw, ch), "--force-device-scale-factor=1",
            "--screenshot=" + out_png, "file://" + html]
    if not bg:
        args.insert(0, "--default-background-color=00000000")
    chrome(args, profile)
    if not os.path.exists(out_png):
        sys.exit("render failed: %s" % out_png)


def vector_pdf(svg, out_pdf, tmp, profile, width_mm=100.0):
    vw, vh = svg_size(svg)
    h_mm = width_mm * vh / vw
    with open(svg, encoding="utf-8") as f:
        markup = f.read()
    markup = re.sub(r"<\?xml[^>]*\?>", "", markup)
    html = os.path.join(tmp, "p.html")
    with open(html, "w", encoding="utf-8") as f:
        f.write('<!doctype html><html><head><style>@page{size:%.3fmm %.3fmm;margin:0}'
                'html,body{margin:0}svg{display:block;width:%.3fmm;height:%.3fmm}</style></head>'
                '<body>%s</body></html>' % (width_mm, h_mm, width_mm, h_mm, markup))
    chrome(["--no-pdf-header-footer", "--print-to-pdf=" + out_pdf, "file://" + html], profile)
    if not os.path.exists(out_pdf):
        sys.exit("PDF failed: %s" % out_pdf)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--name", required=True, help="file prefix, e.g. acme")
    ap.add_argument("--out", required=True, help="new output folder")
    ap.add_argument("--svg", action="append", required=True, metavar="VARIANT=FILE")
    ap.add_argument("--icon", help="square-ish symbol SVG for favicons (default: first --svg)")
    ap.add_argument("--icon-bg", default="#ffffff", help="background for apple-touch and PWA icons")
    ap.add_argument("--widths", default="512,1024,2048")
    a = ap.parse_args()

    try:
        from PIL import Image
    except ImportError:
        sys.exit("Pillow is needed: python3 -m pip install --user pillow")

    if os.path.exists(a.out):
        sys.exit("%s already exists; choose a new folder (nothing is overwritten)" % a.out)
    variants = []
    for spec in a.svg:
        if "=" not in spec:
            sys.exit("--svg needs VARIANT=FILE, got %s" % spec)
        v, f = spec.split("=", 1)
        if not re.match(r"^[a-z0-9-]+$", v):
            sys.exit("variant names are lowercase-kebab: %s" % v)
        if not os.path.isfile(f):
            sys.exit("not found: %s" % f)
        with open(f, encoding="utf-8") as fh:
            if "<text" in fh.read():
                print("WARN %s contains <text>: convert text to outlines before delivery" % f)
        variants.append((v, f))
    widths = [int(w) for w in a.widths.split(",")]
    icon = a.icon or variants[0][1]

    for sub in ("svg", "png", "pdf", "favicon"):
        os.makedirs(os.path.join(a.out, sub))
    tmp = tempfile.mkdtemp(prefix="logo_pack.")
    profile = os.path.join(tmp, "profile")
    try:
        for v, f in variants:
            base = "%s-%s" % (a.name, v)
            shutil.copyfile(f, os.path.join(a.out, "svg", base + ".svg"))
            for w in widths:
                raster(f, os.path.join(a.out, "png", "%s-%d.png" % (base, w)), w, tmp, profile)
            vector_pdf(f, os.path.join(a.out, "pdf", base + ".pdf"), tmp, profile)
            print("variant %s done" % v)

        fav = os.path.join(a.out, "favicon")
        shutil.copyfile(icon, os.path.join(fav, "favicon.svg"))
        big = os.path.join(tmp, "icon-256.png")
        raster(icon, big, 256, tmp, profile, square=True)
        Image.open(big).save(os.path.join(fav, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
        raster(icon, os.path.join(fav, "apple-touch-icon.png"), 180, tmp, profile,
               bg=a.icon_bg, square=True, pad=0.12)
        for s in (192, 512):
            raster(icon, os.path.join(fav, "icon-%d.png" % s), s, tmp, profile,
                   bg=a.icon_bg, square=True, pad=0.12)
    finally:
        if os.path.basename(tmp).startswith("logo_pack."):
            shutil.rmtree(tmp, ignore_errors=True)

    with open(os.path.join(a.out, "README.txt"), "w") as f:
        f.write("""%s logo files

svg/      Master vector files. Web, apps, and any size. First choice for designers.
pdf/      Vector PDF (RGB). Print shops, sign makers, documents.
png/      Transparent bitmaps at fixed widths. Office documents, slides, social media.
favicon/  Website icons:
          <link rel="icon" href="/favicon.ico" sizes="any">
          <link rel="icon" href="/favicon.svg" type="image/svg+xml">
          <link rel="apple-touch-icon" href="/apple-touch-icon.png">
          icon-192.png and icon-512.png go in the web app manifest.

Variants: %s
Keep clear space around the logo and don't stretch, recolour or add effects.
See the brand guidelines for colours (HEX/RGB/CMYK/Pantone) and minimum sizes.
""" % (a.name, ", ".join(v for v, _ in variants)))
    print("DONE %s" % a.out)


if __name__ == "__main__":
    main()
