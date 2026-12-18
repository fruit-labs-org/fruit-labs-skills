#!/bin/bash
# Two-pass EBU R128 loudness normalisation with ffmpeg's loudnorm filter, then a verification pass.
# loudnorm_2pass.sh <in> <out.wav> [target_LUFS=-16] [true_peak_dBTP=-1] [LRA=11]
#   Writes 24-bit 48 kHz stereo WAV (Apple wants stereo even for mono speech: identical L/R).
#   Encode MP3/AAC from this WAV afterwards (normalise first, then encode).
# Refuses to overwrite <out> unless FORCE=1.
set -euo pipefail
[ $# -ge 2 ] || { sed -n '2,6p' "$0"; exit 2; }
IN="$1"; OUT="$2"; I="${3:--16}"; TP="${4:--1}"; LRA="${5:-11}"
[ -f "$IN" ] || { echo "no such file: $IN" >&2; exit 1; }
if [ -e "$OUT" ] && [ "${FORCE:-0}" != "1" ]; then echo "refusing to overwrite $OUT (set FORCE=1)" >&2; exit 1; fi

# Pass 1: measure. loudnorm prints a JSON block at the end of stderr.
json=$(ffmpeg -hide_banner -nostats -i "$IN" \
  -af "loudnorm=I=${I}:TP=${TP}:LRA=${LRA}:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
get() { printf '%s\n' "$json" | sed -n "s/.*\"$1\" *: *\"\([^\"]*\)\".*/\1/p"; }
mI=$(get input_i); mTP=$(get input_tp); mLRA=$(get input_lra); mTH=$(get input_thresh); OFF=$(get target_offset)
[ -n "$mI" ] || { echo "pass 1 failed to measure" >&2; exit 1; }
case "$mI" in -inf|inf|"") echo "input is silent (I=$mI)" >&2; exit 1;; esac
echo "MEASURED I=$mI LUFS TP=$mTP dBTP LRA=$mLRA LU"

# Pass 2: apply with the measured values. linear=true keeps dynamics when possible;
# loudnorm falls back to dynamic mode if the targets can't be met linearly.
ffmpeg -hide_banner -v error -y -i "$IN" \
  -af "loudnorm=I=${I}:TP=${TP}:LRA=${LRA}:measured_I=${mI}:measured_TP=${mTP}:measured_LRA=${mLRA}:measured_thresh=${mTH}:offset=${OFF}:linear=true,aresample=48000" \
  -ac 2 -ar 48000 -c:a pcm_s24le "$OUT"

# Pass 3: verify with ebur128 (true peak on).
sum=$(ffmpeg -hide_banner -nostats -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary:/,$p')
oI=$(printf '%s\n' "$sum" | awk '/ I:/{print $2; exit}')
oP=$(printf '%s\n' "$sum" | awk '/Peak:/{print $2; exit}')
echo "RESULT I=${oI} LUFS truepeak=${oP} dBTP -> $OUT"
awk -v i="$oI" -v t="$I" -v p="$oP" -v tp="$TP" 'BEGIN{
  ok=1; if (i-t>1 || t-i>1) {print "WARN: integrated loudness off target by more than 1 LU"; ok=0}
  if (p>tp+0.05) {print "WARN: true peak above ceiling"; ok=0}
  if (ok) print "PASS"; else exit 1 }'
