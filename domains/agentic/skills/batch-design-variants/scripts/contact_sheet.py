#!/usr/bin/env python3
"""Make a labelled contact sheet (grid) from a folder or list of images.

Backends, picked in this order unless --backend is given:
  magick   ImageMagick 7 `magick montage` (or IM6 `montage`), if on PATH
  pillow   Python Pillow (PIL), if importable
  ffmpeg   ffmpeg `tile` filter (no labels: the file order is printed instead)
Nothing is installed or downloaded. The output file is never overwritten
unless --force is given.

Usage:
  python3 contact_sheet.py out/variants -o review/sheet_v01.png
  python3 contact_sheet.py a.png b.png c.png -o sheet.jpg --cols 3 --tile 480
  python3 contact_sheet.py out/variants -o sheet.png --title "Logo round 1" --dry-run

Labels are the file names without extension, so name variants with their
parameters (e.g. v03_warm_serif_s1234.png) and the sheet documents itself.
"""
import argparse
import math
import os
import shutil
import subprocess
import sys
import tempfile

EXTS = {".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff", ".bmp", ".gif"}


def collect(inputs):
    files = []
    for item in inputs:
        if os.path.isdir(item):
            for name in sorted(os.listdir(item)):
                p = os.path.join(item, name)
                if os.path.isfile(p) and os.path.splitext(name)[1].lower() in EXTS:
                    files.append(p)
        elif os.path.isfile(item):
            files.append(item)
        else:
            sys.stderr.write("skip (not found): %s\n" % item)
    return files


def have_pillow():
    try:
        import PIL  # noqa: F401
        return True
    except ImportError:
        return False


def magick_cmd():
    if shutil.which("magick"):
        return ["magick", "montage"]
    if shutil.which("montage"):
        return ["montage"]
    return None


def choose(backend):
    if backend != "auto":
        return backend
    if magick_cmd():
        return "magick"
    if have_pillow():
        return "pillow"
    if shutil.which("ffmpeg"):
        return "ffmpeg"
    return None


def label_of(path):
    return os.path.splitext(os.path.basename(path))[0]


def run_magick(files, out, cols, rows, tile, title, bg):
    cmd = magick_cmd() + [
        "-label", "%t", "-tile", "%dx%d" % (cols, rows),
        "-geometry", "%dx%d+8+8" % (tile, tile), "-background", bg,
        "-pointsize", "14"]
    if title:
        cmd += ["-title", title]
    cmd += files + [out]
    return cmd, lambda: subprocess.run(cmd, check=True)


def run_pillow(files, out, cols, rows, tile, title, bg):
    def go():
        from PIL import Image, ImageDraw, ImageFont, ImageOps
        pad, label_h = 8, 22
        title_h = 40 if title else 0
        cell_w, cell_h = tile + 2 * pad, tile + label_h + 2 * pad
        sheet = Image.new("RGB", (cols * cell_w, rows * cell_h + title_h), bg)
        draw = ImageDraw.Draw(sheet)
        try:
            font = ImageFont.load_default(size=14)   # Pillow >= 10.1
            tfont = ImageFont.load_default(size=22)
        except TypeError:
            font = tfont = ImageFont.load_default()
        if title:
            draw.text((pad, 8), title, fill="white", font=tfont)
        for i, f in enumerate(files):
            r, c = divmod(i, cols)
            x, y = c * cell_w + pad, r * cell_h + pad + title_h
            try:
                with Image.open(f) as im:
                    im = ImageOps.exif_transpose(im).convert("RGB")
                    im = ImageOps.contain(im, (tile, tile))
            except Exception as exc:  # unreadable file: grey box, keep going
                sys.stderr.write("unreadable, grey tile: %s (%s)\n" % (f, exc))
                im = Image.new("RGB", (tile, tile), "#555555")
            sheet.paste(im, (x + (tile - im.width) // 2, y + (tile - im.height) // 2))
            text = label_of(f)
            while len(text) > 4 and draw.textlength(text, font=font) > tile:
                text = text[:-2]
            if text != label_of(f):
                text = text[:-1] + "…"
            draw.text((x, y + tile + 4), text, fill="white", font=font)
        save_kw = {"quality": 90} if out.lower().endswith((".jpg", ".jpeg")) else {}
        sheet.save(out, **save_kw)
    return ["<pillow>", "%d files" % len(files), "->", out], go


def run_ffmpeg(files, out, cols, rows, tile, title, bg):
    # ffmpeg's tile filter works on a frame sequence. Step 1 normalises every
    # input (any format/size) to a same-size numbered PNG in a temp folder;
    # step 2 reads that sequence and tiles it into one frame.
    def go():
        base = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
        fit = ("scale=%d:%d:force_original_aspect_ratio=decrease,"
               "pad=%d:%d:(ow-iw)/2:(oh-ih)/2:color=%s,setsar=1"
               % (tile, tile, tile, tile, bg))
        with tempfile.TemporaryDirectory() as tmp:
            for i, f in enumerate(files):
                subprocess.run(base + ["-i", f, "-vf", fit, "-frames:v", "1",
                                       os.path.join(tmp, "%04d.png" % i)], check=True)
            subprocess.run(base + ["-framerate", "1", "-start_number", "0",
                                   "-i", os.path.join(tmp, "%04d.png"),
                                   "-vf", "tile=%dx%d:padding=8:margin=8:color=%s"
                                   % (cols, rows, bg),
                                   "-frames:v", "1", "-update", "1", out], check=True)
        sys.stderr.write("ffmpeg backend has no labels; tile order (left-right, top-bottom):\n")
        for i, f in enumerate(files, 1):
            sys.stderr.write("  %2d %s\n" % (i, label_of(f)))
    return ["ffmpeg", "concat+scale+pad+tile=%dx%d" % (cols, rows), "->", out], go


def main(argv=None):
    ap = argparse.ArgumentParser(description="Make a labelled contact sheet.")
    ap.add_argument("inputs", nargs="+", help="image files and/or folders")
    ap.add_argument("-o", "--out", required=True, help="output image (.png or .jpg)")
    ap.add_argument("--cols", type=int, default=0, help="columns (default: near-square)")
    ap.add_argument("--tile", type=int, default=320, help="max tile edge in px (default 320)")
    ap.add_argument("--title", default="", help="title line (magick/pillow only)")
    ap.add_argument("--bg", default="#202020", help="background colour")
    ap.add_argument("--backend", choices=["auto", "magick", "pillow", "ffmpeg"], default="auto")
    ap.add_argument("--max", type=int, default=48, help="refuse more than this many images (default 48)")
    ap.add_argument("--force", action="store_true", help="overwrite the output file")
    ap.add_argument("--dry-run", action="store_true", help="print the plan, write nothing")
    a = ap.parse_args(argv)

    files = collect(a.inputs)
    if not files:
        ap.error("no images found")
    if len(files) > a.max:
        ap.error("%d images > --max %d; split into several sheets so each stays readable"
                 % (len(files), a.max))
    if os.path.exists(a.out) and not a.force and not a.dry_run:
        sys.stderr.write("refusing to overwrite %s (use --force)\n" % a.out)
        return 2
    cols = a.cols or math.ceil(math.sqrt(len(files)))
    rows = math.ceil(len(files) / cols)
    backend = choose(a.backend)
    if backend is None:
        sys.stderr.write("no backend: need ImageMagick, Pillow or ffmpeg (nothing is installed by this script)\n")
        return 3
    if backend == "magick" and not magick_cmd():
        ap.error("ImageMagick not found")
    if backend == "pillow" and not have_pillow():
        ap.error("Pillow not importable")
    if backend == "ffmpeg" and not shutil.which("ffmpeg"):
        ap.error("ffmpeg not found")

    builder = {"magick": run_magick, "pillow": run_pillow, "ffmpeg": run_ffmpeg}[backend]
    plan, go = builder(files, a.out, cols, rows, a.tile, a.title, a.bg)
    sys.stderr.write("backend=%s grid=%dx%d images=%d\n" % (backend, cols, rows, len(files)))
    if a.dry_run:
        print(" ".join(plan))
        return 0
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    go()
    print(a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
