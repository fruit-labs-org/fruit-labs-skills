#!/bin/bash
# Render an HTML/CSS design to a PNG with headless Chrome, then (optionally) write a JPEG copy
# and a small-size preview so you can check readability at feed size.
#
# render_html_png.sh <page.html> <out.png> [width] [height] [--transparent] [--preview]
#   width x height   default 1280 x 720 (use 1920 1080 or 3840 2160 for sharper uploads)
#   --transparent    keep an alpha background (the HTML must set html,body{background:transparent})
#   --preview        also write <out>_preview_320.png (320 px wide, how it looks in a phone feed)
#
# Env: CHROME=/path/to/chrome to override auto-detection.
# Never overwrites an existing output unless FORCE=1.
set -euo pipefail

usage() { sed -n '2,10p' "$0"; exit 2; }
[ $# -ge 2 ] || usage
SRC="$1"; OUT="$2"; shift 2
W=1280; H=720; TRANSPARENT=0; PREVIEW=0
if [ $# -ge 2 ] && [[ "$1" =~ ^[0-9]+$ ]] && [[ "$2" =~ ^[0-9]+$ ]]; then W="$1"; H="$2"; shift 2; fi
for a in "$@"; do
  case "$a" in
    --transparent) TRANSPARENT=1 ;;
    --preview) PREVIEW=1 ;;
    *) echo "unknown option: $a" >&2; usage ;;
  esac
done

[ -f "$SRC" ] || { echo "no such file: $SRC" >&2; exit 1; }
if [ -e "$OUT" ] && [ "${FORCE:-0}" != "1" ]; then
  echo "refusing to overwrite $OUT (set FORCE=1)" >&2; exit 1
fi

HTML="$(cd "$(dirname "$SRC")" && pwd)/$(basename "$SRC")"
OUT_ABS="$(cd "$(dirname "$OUT")" && pwd)/$(basename "$OUT")"

CHROME="${CHROME:-}"
if [ -z "$CHROME" ]; then
  for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
           "/Applications/Chromium.app/Contents/MacOS/Chromium" \
           google-chrome google-chrome-stable chromium chromium-browser; do
    if [ -x "$c" ] || command -v "$c" >/dev/null 2>&1; then CHROME="$c"; break; fi
  done
fi
[ -n "$CHROME" ] || { echo "Chrome/Chromium not found; set CHROME=" >&2; exit 1; }

# Build the argument list as an array: in zsh/bash a single string variable is NOT word-split
# the way you expect, which silently gives a tiny default-size screenshot.
args=(--headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1
      "--window-size=${W},${H}" "--screenshot=${OUT_ABS}")
[ "$TRANSPARENT" = 1 ] && args+=(--default-background-color=00000000)
"$CHROME" "${args[@]}" "file://${HTML}" >/dev/null 2>&1 || true

[ -s "$OUT_ABS" ] || { echo "render failed: $OUT_ABS not written" >&2; exit 1; }

# Check the real pixel size (ffprobe if present, else sips on macOS).
size=""
if command -v ffprobe >/dev/null 2>&1; then
  size=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=s=x:p=0 "$OUT_ABS")
elif command -v sips >/dev/null 2>&1; then
  size=$(sips -g pixelWidth -g pixelHeight "$OUT_ABS" | awk '/pixel/{print $2}' | paste -sd x -)
fi
if [ -n "$size" ] && [ "$size" != "${W}x${H}" ]; then
  echo "WARNING: got $size, expected ${W}x${H}" >&2
fi

if [ "$PREVIEW" = 1 ] && command -v ffmpeg >/dev/null 2>&1; then
  ffmpeg -v error -y -i "$OUT_ABS" -vf scale=320:-2:flags=area "${OUT_ABS%.png}_preview_320.png"
  echo "PREVIEW ${OUT_ABS%.png}_preview_320.png"
fi
echo "PNG $OUT_ABS ${size:-?}"
