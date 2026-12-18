#!/usr/bin/env python3
"""Draw a reverse tuck end (RTE) folding-carton dieline as an SVG in millimetres.

    python3 tuck_box_dieline.py --length 60 --width 30 --depth 120 --out box.svg
    python3 tuck_box_dieline.py -L 60 -W 30 -D 120 --glue 14 --tuck 15 --bleed 3 --out box.svg

L = front panel width, W = side panel width (box depth front-to-back), D = panel height.
All inside dimensions in mm. Layout left to right:
    glue flap | back (L) | side (W) | front (L) | side (W)
Top lid + tuck hang off the BACK panel, bottom lid + tuck off the FRONT panel (that is
what makes it "reverse"). Dust flaps sit on the side panels.

Layers (SVG groups, named so DTP apps show them as layers):
    Dieline-Cut     solid lines, colour #ff00ff   (cut)
    Dieline-Crease  dashed lines, colour #00a651  (fold/score)
    Bleed-Guide     a translucent band showing where art must extend past the cut
    Labels          panel names (non-printing)
Rename the cut/crease colours to the spot-colour names your printer asks for, set them
to overprint, and keep them on their own layer, never in the artwork.

THIS IS A STARTING TEMPLATE, NOT A PRODUCTION DIE. It ignores board caliper
(thickness) allowances, lock slits and friction notches. Ask the printer/converter for
their die for your board, or have them check this one, and always make a white sample.
"""
import argparse
import os
import sys

CUT = "#ff00ff"
CREASE = "#00a651"


def fmt(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def path(points, close=False):
    d = "M" + " L".join("%s %s" % (fmt(x), fmt(y)) for x, y in points)
    return d + (" Z" if close else "")


def tuck(x0, x1, y, depth, up):
    """Tuck flap edge from (x0,y) to (x1,y), rounded, extending `depth` up (-) or down (+)."""
    s = -1 if up else 1
    r = min(depth * 0.6, (x1 - x0) * 0.2)
    inset = 1.5
    yt = y + s * depth
    return ("M%s %s L%s %s Q%s %s %s %s L%s %s Q%s %s %s %s L%s %s" % (
        fmt(x0), fmt(y),
        fmt(x0 + inset), fmt(yt - s * r),
        fmt(x0 + inset), fmt(yt), fmt(x0 + inset + r), fmt(yt),
        fmt(x1 - inset - r), fmt(yt),
        fmt(x1 - inset), fmt(yt), fmt(x1 - inset), fmt(yt - s * r),
        fmt(x1), fmt(y)))


def build(L, W, D, g, t, bleed, margin):
    dh = W * 0.85          # dust flap height (must stay below the lid depth W)
    dh2 = dh * 0.35        # dust flap height at its tapered end
    c = W * 0.35           # taper length
    ga = min(g * 0.6, D * 0.1)  # glue flap taper

    cuts = [
        # glue flap
        path([(0, 0), (-g, ga), (-g, D - ga), (0, D)]),
        # top lid sides + tuck (on back panel 0..L)
        path([(0, 0), (0, -W)]),
        path([(L, 0), (L, -W)]),
        tuck(0, L, -W, t, up=True),
        # top dust flap on side panel L..L+W (left edge shared with the lid cut)
        path([(L, -dh), (L + W - c, -dh), (L + W, -dh2), (L + W, 0)]),
        # top edge of front panel
        path([(L + W, 0), (2 * L + W, 0)]),
        # top dust flap on side panel 2L+W..2L+2W, then the right edge of the sheet
        path([(2 * L + W, 0), (2 * L + W, -dh2), (2 * L + W + c, -dh), (2 * L + 2 * W, -dh),
              (2 * L + 2 * W, D)]),
        # bottom edge of back panel
        path([(0, D), (L, D)]),
        # bottom dust flap on side L..L+W (right edge shared with the bottom lid cut)
        path([(L, D), (L, D + dh2), (L + c, D + dh), (L + W, D + dh)]),
        # bottom lid sides + tuck (on front panel L+W..2L+W)
        path([(L + W, D), (L + W, D + W)]),
        path([(2 * L + W, D), (2 * L + W, D + W)]),
        tuck(L + W, 2 * L + W, D + W, t, up=False),
        # bottom dust flap on side 2L+W..2L+2W (left edge shared with the lid cut)
        path([(2 * L + W, D + dh), (2 * L + 2 * W - c, D + dh), (2 * L + 2 * W, D + dh2),
              (2 * L + 2 * W, D)]),
    ]
    creases = [
        path([(0, 0), (0, D)]), path([(L, 0), (L, D)]),
        path([(L + W, 0), (L + W, D)]), path([(2 * L + W, 0), (2 * L + W, D)]),
        path([(0, 0), (L, 0)]), path([(0, -W), (L, -W)]),
        path([(L, 0), (L + W, 0)]), path([(2 * L + W, 0), (2 * L + 2 * W, 0)]),
        path([(L, D), (L + W, D)]), path([(L + W, D), (2 * L + W, D)]),
        path([(2 * L + W, D), (2 * L + 2 * W, D)]), path([(L + W, D + W), (2 * L + W, D + W)]),
    ]
    labels = [
        ("GLUE", -g / 2, D / 2, True), ("BACK", L / 2, D / 2, False),
        ("SIDE", L + W / 2, D / 2, True), ("FRONT", L + W + L / 2, D / 2, False),
        ("SIDE", 2 * L + W + W / 2, D / 2, True), ("TOP LID", L / 2, -W / 2, False),
        ("BOTTOM LID", L + W + L / 2, D + W / 2, False),
    ]

    minx, maxx = -g - margin - bleed, 2 * L + 2 * W + margin + bleed
    miny, maxy = -W - t - margin - bleed, D + W + t + margin + bleed
    vw, vh = maxx - minx, maxy - miny
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<svg xmlns="http://www.w3.org/2000/svg" width="%smm" height="%smm" viewBox="%s %s %s %s">'
           % (fmt(vw), fmt(vh), fmt(minx), fmt(miny), fmt(vw), fmt(vh)),
           '<title>RTE carton %sx%sx%s mm (LxWxD) - starting template, check with the printer</title>'
           % (fmt(L), fmt(W), fmt(D)),
           '<g id="Bleed-Guide" fill="none" stroke="#00aeef" stroke-opacity="0.18" stroke-width="%s" '
           'stroke-linejoin="round">' % fmt(2 * bleed)]
    out += ['  <path d="%s"/>' % d for d in cuts]
    out.append('</g>')
    out.append('<g id="Dieline-Crease" fill="none" stroke="%s" stroke-width="0.25" stroke-dasharray="3 2">' % CREASE)
    out += ['  <path d="%s"/>' % d for d in creases]
    out.append('</g>')
    out.append('<g id="Dieline-Cut" fill="none" stroke="%s" stroke-width="0.25" stroke-linejoin="round">' % CUT)
    out += ['  <path d="%s"/>' % d for d in cuts]
    out.append('</g>')
    out.append('<g id="Labels" font-family="sans-serif" font-size="4" fill="#888" text-anchor="middle">')
    for text, x, y, rot in labels:
        tr = ' transform="rotate(-90 %s %s)"' % (fmt(x), fmt(y)) if rot else ""
        out.append('  <text x="%s" y="%s"%s>%s</text>' % (fmt(x), fmt(y), tr, text))
    out.append('  <text x="%s" y="%s" text-anchor="start">%sx%sx%s mm RTE | cut #ff00ff | crease #00a651 dashed | bleed %s mm</text>'
               % (fmt(minx + 3), fmt(maxy - 3), fmt(L), fmt(W), fmt(D), fmt(bleed)))
    out.append('</g>')
    out.append('</svg>')
    sheet = (fmt(vw - 2 * margin), fmt(vh - 2 * margin))
    return "\n".join(out) + "\n", sheet


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-L", "--length", type=float, required=True, help="front panel width, mm")
    ap.add_argument("-W", "--width", type=float, required=True, help="side panel width, mm")
    ap.add_argument("-D", "--depth", type=float, required=True, help="panel height, mm")
    ap.add_argument("--glue", type=float, default=0, help="glue flap width (default: clamp(W*0.45, 10, 18))")
    ap.add_argument("--tuck", type=float, default=0, help="tuck flap depth (default: clamp(W*0.5, 10, 20))")
    ap.add_argument("--bleed", type=float, default=3.0)
    ap.add_argument("--margin", type=float, default=10.0, help="empty space around the layout")
    ap.add_argument("--out", required=True)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()

    L, W, D = a.length, a.width, a.depth
    if min(L, W, D) <= 0:
        sys.exit("dimensions must be positive")
    if W > L * 1.5:
        print("WARN: side panel wider than 1.5x the front; check the lid will close well")
    g = a.glue or max(10.0, min(18.0, W * 0.45))
    t = a.tuck or max(10.0, min(20.0, W * 0.5))
    if os.path.exists(a.out) and not a.force:
        sys.exit("%s exists; pass --force to overwrite" % a.out)
    svg, sheet = build(L, W, D, g, t, a.bleed, a.margin)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(svg)
    print("WROTE %s  flat size incl. bleed about %s x %s mm (glue %s, tuck %s)" % (
        a.out, sheet[0], sheet[1], fmt(g), fmt(t)))


if __name__ == "__main__":
    main()
