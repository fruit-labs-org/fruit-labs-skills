#!/bin/bash
# Make delivery files from a ProRes (or any) master. Never touches the master.
#
# deliverables.sh <master.mov> <out_dir> [targets...]
#   targets (default: yt4k h264_1080):
#     yt4k        H.264 2160p, CRF 16, AAC 320k   (YouTube upload)
#     h264_1080   H.264 1080p, CRF 16, AAC 320k   (Instagram / LinkedIn / client review)
#     hevc4k      HEVC 10-bit 2160p, CRF 18, hvc1 tag (Apple devices, small archive copy)
#     vertical    1080x1920 centre crop, H.264    (only if the framing allows it; check it)
#     speed=1.13  re-timed copy of the master (video setpts + audio atempo), ProRes 422 HQ
# env: FORCE=1 overwrite, DRY_RUN=1 print commands only, HW=1 use VideoToolbox (fast drafts, macOS)
set -euo pipefail
[ $# -ge 2 ] || { sed -n '2,13p' "$0"; exit 2; }
M="$1"; D="$2"; shift 2
[ $# -gt 0 ] || set -- yt4k h264_1080
[ -f "$M" ] || { echo "master not found: $M" >&2; exit 1; }
mkdir -p "$D"
base=$(basename "${M%.*}")
SETP="setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv"
TAGS=(-color_primaries bt709 -color_trc bt709 -colorspace bt709)
AAC=(-c:a aac -b:a 320k -ar 48000)
FPS=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$M")
GOP=$(awk -v r="$FPS" 'BEGIN{split(r,a,"/"); f=(a[2]?a[1]/a[2]:a[1]); g=int(f/2+0.5); print (g<1?1:g)}')

h264() { # <scale filter> <out>
  if [ "${HW:-0}" = 1 ]; then v=(-c:v h264_videotoolbox -q:v 70 -profile:v high)
  else v=(-c:v libx264 -preset slow -crf 16 -profile:v high -x264-params "keyint=$GOP:min-keyint=$GOP:scenecut=0:open-gop=0"); fi
  run -i "$M" -vf "$1,format=yuv420p,$SETP" "${v[@]}" -pix_fmt yuv420p "${TAGS[@]}" "${AAC[@]}" -movflags +faststart "$2"
}
run() {
  local out="${*: -1}"
  if [ -e "$out" ] && [ "${FORCE:-0}" != 1 ]; then echo "skip (exists, FORCE=1 to overwrite): $out" >&2; return 0; fi
  local cmd=(ffmpeg -hide_banner -y "$@")
  if [ "${DRY_RUN:-0}" = 1 ]; then printf '%q ' "${cmd[@]}"; echo; return 0; fi
  "${cmd[@]}"
  ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt:format=duration,bit_rate -of compact=p=0 "$out"
}

for t in "$@"; do
  case "$t" in
    yt4k)      h264 "scale=3840:2160:flags=lanczos" "$D/${base}_2160p_h264.mp4" ;;
    h264_1080) h264 "scale=1920:1080:flags=lanczos" "$D/${base}_1080p_h264.mp4" ;;
    hevc4k)
      if [ "${HW:-0}" = 1 ]; then v=(-c:v hevc_videotoolbox -q:v 65 -profile:v main10)
      else v=(-c:v libx265 -preset slow -crf 18 -x265-params "log-level=error"); fi
      run -i "$M" -vf "scale=3840:2160:flags=lanczos,format=yuv420p10le,$SETP" "${v[@]}" -tag:v hvc1 \
        -pix_fmt yuv420p10le "${TAGS[@]}" "${AAC[@]}" -movflags +faststart "$D/${base}_2160p_hevc.mp4" ;;
    vertical)
      h264 "crop=ih*9/16:ih,scale=1080:1920:flags=lanczos" "$D/${base}_1080x1920_h264.mp4" ;;
    speed=*)
      s="${t#speed=}"
      awk -v s="$s" 'BEGIN{exit !(s>=0.5 && s<=2.0)}' || { echo "speed must be 0.5..2.0 (atempo range per stage)" >&2; exit 1; }
      run -i "$M" -filter_complex "[0:v]setpts=PTS/$s,$SETP[v];[0:a]atempo=$s[a]" -map "[v]" -map "[a]" \
        -c:v prores_ks -profile:v hq -vendor apl0 -pix_fmt yuv422p10le "${TAGS[@]}" \
        -c:a pcm_s24le -ar 48000 "$D/${base}_x${s}.mov" ;;
    *) echo "unknown target: $t" >&2; exit 1 ;;
  esac
done
echo "DELIVERABLES_DONE $D"
