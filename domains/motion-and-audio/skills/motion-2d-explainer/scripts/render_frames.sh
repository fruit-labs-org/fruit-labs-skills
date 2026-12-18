#!/bin/bash
# Render a time-driven HTML animation to a PNG sequence with headless Chrome, then a ProRes 422 HQ movie.
# render_frames.sh <page.html> <out_dir> <seconds> [fps=30] [width=1920] [height=1080]
#   The page must compute every visual from the query parameter ?t=<seconds> (no CSS timers),
#   see examples/kinetic_title.html. Writes <out_dir>/frames/00001.png ... and <out_dir>/anim.mov.
#   Refuses to write into an existing non-empty frames folder.
set -euo pipefail
[ $# -ge 3 ] || { sed -n '2,6p' "$0"; exit 2; }
SRC="$1"; OUT="$2"; SECS="$3"; FPS="${4:-30}"; W="${5:-1920}"; H="${6:-1080}"
[ -f "$SRC" ] || { echo "no such file: $SRC" >&2; exit 1; }
HTML="$(cd "$(dirname "$SRC")" && pwd)/$(basename "$SRC")"
mkdir -p "$OUT/frames"
OUT_ABS="$(cd "$OUT" && pwd)"
if [ -n "$(ls -A "$OUT_ABS/frames" 2>/dev/null)" ]; then echo "frames folder not empty: $OUT_ABS/frames" >&2; exit 1; fi
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
[ -x "$CHROME" ] || CHROME="$(command -v google-chrome || command -v chromium || true)"
[ -n "$CHROME" ] || { echo "Chrome not found; set CHROME=" >&2; exit 1; }
N=$(awk -v s="$SECS" -v f="$FPS" 'BEGIN{printf "%d", s*f + 0.5}')
for ((i=1; i<=N; i++)); do
  t=$(awk -v i="$i" -v f="$FPS" 'BEGIN{printf "%.5f", (i-1)/f}')
  png=$(printf '%s/frames/%05d.png' "$OUT_ABS" "$i")
  args=(--headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1
        "--window-size=${W},${H}" "--screenshot=${png}")
  "$CHROME" "${args[@]}" "file://${HTML}?t=${t}" >/dev/null 2>&1 || true
  [ -s "$png" ] || { echo "frame $i failed" >&2; exit 1; }
done
ffmpeg -v error -y -framerate "$FPS" -i "$OUT_ABS/frames/%05d.png" \
  -c:v prores_ks -profile:v 3 -vendor apl0 -pix_fmt yuv422p10le \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 "$OUT_ABS/anim.mov"
echo "FRAMES $N  MOV $OUT_ABS/anim.mov"
