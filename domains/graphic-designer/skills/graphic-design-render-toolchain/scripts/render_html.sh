#!/bin/bash
# Render an HTML or SVG file to PNG or PDF with headless Chrome.
#
#   render_html.sh <in.html|in.svg> <out.png> [width] [height] [scale]
#   render_html.sh <in.html> <out.pdf>
#
# PNG: width/height are CSS pixels (default 1080x1350), scale is the device pixel
#      ratio (default 1). 1080x1350 at scale 2 gives a 2160x2700 PNG.
#      TRANSPARENT=1 gives a transparent background (the page must not paint one).
# PDF: the page size comes from the CSS rule  @page { size: 91mm 61mm; margin: 0 }
#      Chrome PDFs are RGB with no TrimBox/BleedBox. See references/print-specs.md
#      for the CMYK / PDF/X step.
# Fonts: load them with @font-face from files next to the HTML, so the render
#      never depends on what is installed. WAIT_MS (default 3000) gives fonts and
#      images time to load.
set -euo pipefail

if [ $# -lt 2 ]; then
  sed -n '2,16p' "$0"; exit 1
fi

IN="$1"; OUT="$2"; W="${3:-1080}"; H="${4:-1350}"; SCALE="${5:-1}"
WAIT_MS="${WAIT_MS:-3000}"
[ -f "$IN" ] || { echo "No such input: $IN" >&2; exit 1; }
ABS_IN="$(cd "$(dirname "$IN")" && pwd)/$(basename "$IN")"
OUT_DIR="$(cd "$(dirname "$OUT")" && pwd)"
ABS_OUT="$OUT_DIR/$(basename "$OUT")"

if [ -e "$ABS_OUT" ] && [ "${OVERWRITE:-0}" != "1" ]; then
  echo "Refusing to overwrite $ABS_OUT (set OVERWRITE=1 to allow)" >&2; exit 1
fi

CHROME="${CHROME:-}"
if [ -z "$CHROME" ]; then
  for c in google-chrome google-chrome-stable chromium chromium-browser; do
    if command -v "$c" >/dev/null 2>&1; then CHROME="$c"; break; fi
  done
fi
[ -z "$CHROME" ] && CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
if ! command -v "$CHROME" >/dev/null 2>&1 && [ ! -x "$CHROME" ]; then
  echo "Chrome not found. Set CHROME=/path/to/chrome" >&2; exit 1
fi

# A throwaway profile keeps the user's Chrome profile and extensions out of it.
PROFILE="$(mktemp -d "${TMPDIR:-/tmp}/render_html.XXXXXX")"
cleanup() { case "$PROFILE" in */render_html.*) rm -rf "$PROFILE";; esac; }
trap cleanup EXIT

COMMON=(--headless=new --disable-gpu --hide-scrollbars --no-first-run
        --no-default-browser-check "--user-data-dir=$PROFILE"
        "--virtual-time-budget=$WAIT_MS")

case "$ABS_OUT" in
  *.png|*.PNG)
    EXTRA=()
    [ "${TRANSPARENT:-0}" = "1" ] && EXTRA+=(--default-background-color=00000000)
    # Pass the size as ONE literal argument: zsh does not word-split variables.
    "$CHROME" "${COMMON[@]}" ${EXTRA[@]+"${EXTRA[@]}"} "--window-size=$W,$H" \
      "--force-device-scale-factor=$SCALE" "--screenshot=$ABS_OUT" "file://$ABS_IN" >/dev/null 2>&1
    ;;
  *.pdf|*.PDF)
    "$CHROME" "${COMMON[@]}" --no-pdf-header-footer "--print-to-pdf=$ABS_OUT" \
      "file://$ABS_IN" >/dev/null 2>&1
    ;;
  *) echo "Output must end in .png or .pdf" >&2; exit 1;;
esac

[ -s "$ABS_OUT" ] || { echo "Render failed: $ABS_OUT is missing or empty" >&2; exit 1; }
echo "RENDERED $ABS_OUT"
