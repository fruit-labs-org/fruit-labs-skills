#!/bin/bash
# Export one SVG master to PNG, PDF, EPS and plain SVG with the Inkscape 1.x CLI.
#
#   svg_export.sh logo.svg out_dir [png_width_px]
#
# STATUS: syntax-checked only (bash -n). Inkscape was not installed on the test
# machine. Flags are from the Inkscape 1.4 man page; check `inkscape --help` on yours.
#
# Output (text converted to paths in PDF/EPS/SVG so no font is needed downstream):
#   out_dir/<name>.png        transparent, page area, given width (default 2000 px)
#   out_dir/<name>.pdf        vector, text as paths
#   out_dir/<name>.eps        vector, text as paths (for old print/sign workflows)
#   out_dir/<name>-plain.svg  plain SVG, no Inkscape namespaces, text as paths
# Inkscape keeps colours in RGB. For a CMYK or spot (Pantone) logo file, finish the
# PDF/EPS in a DTP app, or ask the printer to convert.
set -euo pipefail
if [ $# -lt 2 ]; then sed -n '2,6p' "$0"; exit 1; fi
SVG="$1"; OUT="$2"; PNGW="${3:-2000}"
command -v inkscape >/dev/null 2>&1 || { echo "inkscape not found" >&2; exit 1; }
[ -f "$SVG" ] || { echo "No such SVG: $SVG" >&2; exit 1; }
mkdir -p "$OUT"
NAME="$(basename "${SVG%.*}")"
for f in "$OUT/$NAME.png" "$OUT/$NAME.pdf" "$OUT/$NAME.eps" "$OUT/$NAME-plain.svg"; do
  if [ -e "$f" ] && [ "${OVERWRITE:-0}" != "1" ]; then
    echo "Refusing to overwrite $f (set OVERWRITE=1 to allow)" >&2; exit 1
  fi
done

inkscape "$SVG" --export-area-page --export-type=png --export-width="$PNGW" \
  --export-background-opacity=0 --export-filename="$OUT/$NAME.png"
inkscape "$SVG" --export-area-page --export-text-to-path --export-type=pdf \
  --export-filename="$OUT/$NAME.pdf"
inkscape "$SVG" --export-area-page --export-text-to-path --export-type=eps \
  --export-ps-level=3 --export-filename="$OUT/$NAME.eps"
inkscape "$SVG" --export-area-page --export-text-to-path --export-plain-svg \
  --export-type=svg --export-filename="$OUT/$NAME-plain.svg"
ls -l "$OUT"
