#!/usr/bin/env python3
"""Write a starter HTML page for print work: trim size, bleed, safe zone, optional crop marks.

    python3 print_page.py --trim 85x55 --bleed 3 --safe 4 --pages 2 --out card.html
    python3 print_page.py --trim 210x297 --bleed 3 --safe 10 --marks --out poster.html

Then put your design inside each <section class="page">, and render the PDF:
    render_html.sh card.html card.pdf
Open  card.html#guides  in a browser to see the trim (red), safe (blue) and bleed edge.

Page size = trim + 2 x bleed (+ 2 x 6 mm slug when --marks is on).
Units are millimetres. Without --marks the PDF page IS the bleed box, which most
online printers want. Turn --marks on only when the printer asks for crop marks.
"""
import argparse
import os
import sys

SLUG = 6.0  # mm of space outside the bleed for crop marks


def parse_size(text):
    try:
        w, h = text.lower().split("x")
        return float(w), float(h)
    except ValueError:
        raise argparse.ArgumentTypeError("use WIDTHxHEIGHT in mm, e.g. 85x55")


def build(trim_w, trim_h, bleed, safe, pages, marks, title):
    slug = SLUG if marks else 0.0
    page_w = trim_w + 2 * (bleed + slug)
    page_h = trim_h + 2 * (bleed + slug)
    off = bleed + slug  # trim edge offset from the page edge
    sections = []
    for i in range(1, pages + 1):
        crop = ""
        if marks:
            # Eight short lines, starting outside the bleed so they never print on the piece.
            gap = bleed + 1.0  # mm from trim to the start of each mark
            ln = slug - 1.0
            x0, x1, y0, y1 = off, off + trim_w, off, off + trim_h
            lines = []
            for x in (x0, x1):
                lines.append((x, y0 - gap - ln, x, y0 - gap))
                lines.append((x, y1 + gap, x, y1 + gap + ln))
            for y in (y0, y1):
                lines.append((x0 - gap - ln, y, x0 - gap, y))
                lines.append((x1 + gap, y, x1 + gap + ln, y))
            segs = "".join(
                '<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f"/>' % l for l in lines)
            crop = ('<svg class="marks" viewBox="0 0 %.2f %.2f" width="%.2fmm" height="%.2fmm">'
                    '<g stroke="#000" stroke-width="0.25">%s</g></svg>'
                    % (page_w, page_h, page_w, page_h, segs))
        sections.append("""  <section class="page" id="page-%d">
    %s
    <div class="bleed">
      <!-- Backgrounds and images that run off the edge go here: they fill the bleed. -->
    </div>
    <div class="safe">
      <!-- Text, logos and anything that must not be cut go here. -->
      <p class="placeholder">Page %d: real text in the real font here, never lorem ipsum.</p>
    </div>
    <div class="guide-trim"></div><div class="guide-safe"></div>
  </section>""" % (i, crop, i))

    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>%(title)s</title>
<style>
  /* Load fonts from files next to this page so every render is identical:
  @font-face { font-family: "Brand"; src: url("fonts/Brand-Regular.woff2") format("woff2"); font-weight: 400; }
  */
  :root {
    --trim-w: %(tw)smm; --trim-h: %(th)smm;
    --bleed: %(bleed)smm; --slug: %(slug)smm; --safe: %(safe)smm;
    --off: calc(var(--bleed) + var(--slug));
  }
  @page { size: %(pw)smm %(ph)smm; margin: 0; }
  * { box-sizing: border-box; }
  html, body { margin: 0; padding: 0; }
  body { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  .page { position: relative; width: %(pw)smm; height: %(ph)smm; overflow: hidden;
          page-break-after: always; break-after: page; }
  .page:last-child { page-break-after: auto; break-after: auto; }
  .marks { position: absolute; inset: 0; }
  .bleed { position: absolute; left: var(--slug); top: var(--slug);
           width: calc(var(--trim-w) + 2 * var(--bleed)); height: calc(var(--trim-h) + 2 * var(--bleed));
           background: #fff; }
  .safe { position: absolute; left: calc(var(--off) + var(--safe)); top: calc(var(--off) + var(--safe));
          width: calc(var(--trim-w) - 2 * var(--safe)); height: calc(var(--trim-h) - 2 * var(--safe)); }
  .placeholder { font: 9pt/1.3 system-ui, sans-serif; margin: 0; }
  .guide-trim, .guide-safe { display: none; position: absolute; pointer-events: none; }
  .guides .guide-trim { display: block; left: var(--off); top: var(--off);
                        width: var(--trim-w); height: var(--trim-h); outline: 0.2mm solid red; }
  .guides .guide-safe { display: block; left: calc(var(--off) + var(--safe)); top: calc(var(--off) + var(--safe));
                        width: calc(var(--trim-w) - 2 * var(--safe)); height: calc(var(--trim-h) - 2 * var(--safe));
                        outline: 0.2mm dashed blue; }
</style>
<script>if (location.hash === "#guides") document.documentElement.classList.add("guides");</script>
</head>
<body>
%(sections)s
</body>
</html>
""" % {
        "title": title, "tw": fmt(trim_w), "th": fmt(trim_h), "bleed": fmt(bleed),
        "slug": fmt(slug), "safe": fmt(safe), "pw": fmt(page_w), "ph": fmt(page_h),
        "sections": "\n".join(sections),
    }


def fmt(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--trim", type=parse_size, required=True, help="finished size in mm, e.g. 85x55")
    ap.add_argument("--bleed", type=float, default=3.0, help="bleed in mm (default 3)")
    ap.add_argument("--safe", type=float, default=4.0, help="safe margin inside the trim in mm (default 4)")
    ap.add_argument("--pages", type=int, default=1, help="number of pages/sides (default 1)")
    ap.add_argument("--marks", action="store_true", help="add a 6 mm slug with crop marks")
    ap.add_argument("--title", default="Print page")
    ap.add_argument("--out", required=True)
    ap.add_argument("--force", action="store_true", help="overwrite an existing file")
    a = ap.parse_args()

    if a.pages < 1 or a.bleed < 0 or a.safe < 0:
        sys.exit("pages must be >= 1, bleed and safe must be >= 0")
    if os.path.exists(a.out) and not a.force:
        sys.exit("%s exists; pass --force to overwrite" % a.out)
    tw, th = a.trim
    html = build(tw, th, a.bleed, a.safe, a.pages, a.marks, a.title)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(html)
    slug = SLUG if a.marks else 0
    print("WROTE %s  page %s x %s mm (trim %s x %s, bleed %s%s)" % (
        a.out, fmt(tw + 2 * (a.bleed + slug)), fmt(th + 2 * (a.bleed + slug)),
        fmt(tw), fmt(th), fmt(a.bleed), ", crop marks" if a.marks else ""))


if __name__ == "__main__":
    main()
