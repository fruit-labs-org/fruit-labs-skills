#!/bin/bash
# Side-by-side quality check for an upscale test: 2x2 grid of the same 4K crop.
# compare_crops.sh <native_4k.png> <ai_upscaled.png> <second_ai.png|-> <low_res_source.png> <out.png> [crop WxH+X+Y]
#   top-left native 4K | top-right AI | bottom-left second AI (or black) | bottom-right plain Lanczos resize of the source
#   Default crop 960x540+1440+810 (centre). Pick crops over small text, fine texture and glass.
set -euo pipefail
NAT="$1"; AI="$2"; AI2="$3"; LOW="$4"; OUT="$5"; CROP="${6:-960x540+1440+810}"
W="${CROP%%x*}"; R="${CROP#*x}"; H="${R%%+*}"; R="${R#*+}"; X="${R%%+*}"; Y="${R#*+}"
c="crop=$W:$H:$X:$Y"
if [ "$AI2" = "-" ]; then AI2IN=(-f lavfi -i "color=c=black:s=3840x2160:d=1"); else AI2IN=(-i "$AI2"); fi
ffmpeg -hide_banner -loglevel error -y -i "$NAT" -i "$AI" "${AI2IN[@]}" -i "$LOW" -filter_complex \
"[0]scale=3840:2160,$c,format=rgb24[a];[1]scale=3840:2160,$c,format=rgb24[b];[2]scale=3840:2160,$c,format=rgb24[d];[3]scale=3840:2160:flags=lanczos,$c,format=rgb24[e];\
[a][b]hstack[t];[d][e]hstack[u];[t][u]vstack" -frames:v 1 "$OUT"
echo "COMPARE $OUT  (TL native | TR AI | BL AI #2 | BR Lanczos)"
