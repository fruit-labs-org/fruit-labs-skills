#!/bin/bash
# Grade in 16-bit, overlay timed title PNGs (alpha), add the final mix, write a ProRes 422 HQ master.
#
# grade_master.sh <input> <titles.txt|-> <audio.wav|-> <out.mov>
#   input       a PNG sequence folder (000001.png ...) or any video file
#   titles.txt  one title per line:  <png> <start frame> <end frame> [fade-in s] [hold]
#               frames are 1-based at FPS; "hold" = no fade-out (end card). "-" = no titles.
#   audio.wav   final mix (48 kHz). "-" = keep the input's audio if any, else silent master.
# env: FPS=30  SIZE=3840x2160  GRADE=<ffmpeg filter chain or "none">  FORCE=1 (overwrite out)
#      THREADS=<n>  DRY_RUN=1 (print the ffmpeg command only)
set -euo pipefail
[ $# -eq 4 ] || { sed -n '2,12p' "$0"; exit 2; }
IN="$1"; TITLES="$2"; AUDIO="$3"; OUT="$4"
FPS="${FPS:-30}"; SIZE="${SIZE:-3840x2160}"; W="${SIZE%x*}"; H="${SIZE#*x}"
# Gentle print-like curve: lifted blacks, soft highlight roll-off, slightly cool shadows.
DEFAULT_GRADE="curves=all='0/0.012 0.04/0.058 0.15/0.175 0.4/0.425 0.75/0.765 0.92/0.925 1/0.975',colorbalance=bs=0.008:bm=0.004:rh=0.004"
GRADE="${GRADE:-$DEFAULT_GRADE}"
command -v ffmpeg >/dev/null || { echo "ffmpeg not found" >&2; exit 1; }
if [ -e "$OUT" ] && [ "${FORCE:-0}" != 1 ]; then echo "$OUT exists; set FORCE=1 to overwrite" >&2; exit 1; fi

if [ -d "$IN" ]; then
  n=$(find "$IN" -maxdepth 1 -name '[0-9][0-9][0-9][0-9][0-9][0-9].png' | wc -l | tr -d ' ')
  [ "$n" -gt 0 ] || { echo "no 000001.png-style frames in $IN" >&2; exit 1; }
  echo "sequence: $n frames = $(awk -v n="$n" -v f="$FPS" 'BEGIN{printf "%.2f", n/f}') s at $FPS fps"
  src=(-framerate "$FPS" -i "$IN/%06d.png")
else
  [ -f "$IN" ] || { echo "input not found: $IN" >&2; exit 1; }
  src=(-i "$IN")
fi

g=""; [ "$GRADE" != none ] && g=",$GRADE"
fc="[0:v]format=gbrp16le,scale=${W}:${H}:flags=lanczos:force_original_aspect_ratio=decrease,pad=${W}:${H}:(ow-iw)/2:(oh-ih)/2,fps=${FPS}${g},scale=out_color_matrix=bt709:out_range=tv,format=yuv444p10le[v0];"
inputs=(); i=1; prev=v0
if [ "$TITLES" != - ]; then
  while read -r png a b fin hold _; do
    [ -z "${png:-}" ] && continue
    case "$png" in \#*) continue;; esac
    [ -f "$png" ] || { echo "title not found: $png" >&2; exit 1; }
    d=$(awk -v a="$a" -v b="$b" -v f="$FPS" 'BEGIN{print (b-a+1)/f}')
    st=$(awk -v a="$a" -v f="$FPS" 'BEGIN{print (a-1)/f}')
    fo=$(awk -v d="$d" 'BEGIN{x=d-0.4; print (x<0?0:x)}')
    fade="fade=in:st=0:d=${fin:-0.4}:alpha=1"
    [ "${hold:-}" = hold ] || fade="$fade,fade=out:st=$fo:d=0.4:alpha=1"
    inputs+=(-loop 1 -framerate "$FPS" -t "$d" -i "$png")
    fc+="[$i:v]format=rgba,scale=${W}:${H},$fade,setpts=PTS+$st/TB[o$i];"
    fc+="[$prev][o$i]overlay=eof_action=pass:format=yuv444p10[v$i];"
    prev=v$i; i=$((i+1))
  done < "$TITLES"
fi
fc+="[$prev]format=yuv422p10le,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv[vout]"

amap=(); ain=()
if [ "$AUDIO" != - ]; then ain=(-i "$AUDIO"); amap=(-map "$i:a" -c:a pcm_s24le -ar 48000 -shortest)
elif [ ! -d "$IN" ]; then amap=(-map '0:a?' -c:a pcm_s24le -ar 48000); fi

cmd=(ffmpeg -hide_banner -y ${THREADS:+-threads "$THREADS"} "${src[@]}" ${inputs[@]+"${inputs[@]}"} ${ain[@]+"${ain[@]}"}
  -filter_complex "$fc" -map "[vout]" ${amap[@]+"${amap[@]}"}
  -c:v prores_ks -profile:v hq -vendor apl0 -pix_fmt yuv422p10le
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +write_colr "$OUT")
if [ "${DRY_RUN:-0}" = 1 ]; then printf '%q ' "${cmd[@]}"; echo; exit 0; fi
"${cmd[@]}"
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,profile,width,height,pix_fmt,color_primaries,r_frame_rate:format=duration -of default=nw=1 "$OUT"
echo "MASTER_DONE $OUT"
