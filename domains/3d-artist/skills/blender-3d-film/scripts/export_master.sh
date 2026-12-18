#!/bin/bash
# Grade a PNG sequence in 16-bit, overlay timed 4K title PNGs, add audio, write ProRes 422 HQ.
# export_master.sh <seq_dir> <titles.txt> <audio.wav> <out.mov> [fps]
#   seq_dir     000001.png ... (any resolution; it is scaled to 3840x2160 if needed)
#   titles.txt  one line per title: <png path> <start frame> <end frame> [fadein seconds]
#               frames are 1-based, at the film fps
set -euo pipefail
SEQ="$1"; TITLES="$2"; AUDIO="$3"; OUT="$4"; FPS="${5:-30}"
GRADE="curves=all='0/0.012 0.04/0.058 0.15/0.175 0.4/0.425 0.75/0.765 0.92/0.925 1/0.975',colorbalance=bs=0.008:bm=0.004:rh=0.004"
fc="[0]format=gbrp16le,scale=3840:2160:flags=lanczos,$GRADE,scale=out_color_matrix=bt709:out_range=tv,format=yuv444p10le[v0];"
inputs=(); i=1; prev=v0
while read -r png a b fin; do
  [ -z "${png:-}" ] && continue
  case "$png" in \#*) continue;; esac
  d=$(awk -v a="$a" -v b="$b" -v f="$FPS" 'BEGIN{print (b-a+1)/f}')
  st=$(awk -v a="$a" -v f="$FPS" 'BEGIN{print (a-1)/f}')
  fo=$(awk -v d="$d" 'BEGIN{x=d-0.4; print (x<0?0:x)}')
  inputs+=(-loop 1 -framerate "$FPS" -t "$d" -i "$png")
  fc+="[$i]format=rgba,fade=in:st=0:d=${fin:-0.4}:alpha=1,fade=out:st=$fo:d=0.4:alpha=1,setpts=PTS+$st/TB[o$i];"
  fc+="[$prev][o$i]overlay=eof_action=pass:format=yuv444p10[v$i];"
  prev=v$i; i=$((i+1))
done < "$TITLES"
fc+="[$prev]format=yuv422p10le[vout]"
ffmpeg -hide_banner -y -framerate "$FPS" -i "$SEQ/%06d.png" "${inputs[@]}" -i "$AUDIO" \
  -filter_complex "$fc" -map "[vout]" -map "$i:a" \
  -c:v prores_ks -profile:v 3 -vendor apl0 -pix_fmt yuv422p10le \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a pcm_s24le -ar 48000 -shortest "$OUT"
echo "MASTER_DONE $OUT"
