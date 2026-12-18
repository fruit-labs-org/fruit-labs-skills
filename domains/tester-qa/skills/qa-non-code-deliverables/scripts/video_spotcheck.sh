#!/usr/bin/env bash
# video_spotcheck.sh - QA spot-check for a finished video file.
#
# Writes to OUTPUT_DIR:
#   specs.txt          ffprobe container + stream specs (resolution, fps, codec, colour tags, audio)
#   stills/            one still every INTERVAL seconds
#   cuts/              one still at the first frame and at every detected cut
#   contact_sheet_*.jpg  tiled sheets (6x5) of the interval stills
#   loudness.txt       EBU R128 measurement (integrated LUFS, LRA, true peak)
#   summary.md         plain bulleted summary, ready to paste into a message
#
# Usage:
#   video_spotcheck.sh INPUT OUTPUT_DIR [--interval SECONDS] [--scene 0.0-1.0]
#                      [--target-lufs N] [--max-tp N]
# Defaults: --interval 10  --scene 0.3  --target-lufs -14  --max-tp -1
#
# Safety: reads INPUT only. Never overwrites: if OUTPUT_DIR exists and is not
# empty it asks first (and refuses when not run interactively). ffmpeg runs with -n.
# No downloads, no deletes.

set -u

usage() {
  sed -n '2,20p' "$0" | sed 's/^# \{0,1\}//'
  exit "${1:-0}"
}

INTERVAL=10
SCENE=0.3
TARGET_LUFS=-14
MAX_TP=-1
POSITIONAL=()

while [ $# -gt 0 ]; do
  case "$1" in
    -h|--help) usage 0 ;;
    --interval) INTERVAL="${2:-}"; shift 2 ;;
    --scene) SCENE="${2:-}"; shift 2 ;;
    --target-lufs) TARGET_LUFS="${2:-}"; shift 2 ;;
    --max-tp) MAX_TP="${2:-}"; shift 2 ;;
    --) shift; while [ $# -gt 0 ]; do POSITIONAL+=("$1"); shift; done ;;
    -*) echo "Unknown option: $1" >&2; usage 2 ;;
    *) POSITIONAL+=("$1"); shift ;;
  esac
done

if [ "${#POSITIONAL[@]}" -ne 2 ]; then
  echo "Need exactly two arguments: INPUT OUTPUT_DIR" >&2
  usage 2
fi
INPUT="${POSITIONAL[0]}"
OUT="${POSITIONAL[1]}"

# ---- tool checks: exit politely if missing ---------------------------------
for tool in ffmpeg ffprobe; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    echo "This check needs $tool, which is not installed or not on PATH."
    echo "Install FFmpeg from your package manager or https://ffmpeg.org/download.html, then run again."
    echo "Nothing was changed."
    exit 1
  fi
done

is_number() { printf '%s' "$1" | grep -Eq '^-?[0-9]+([.][0-9]+)?$'; }
for v in "$INTERVAL" "$SCENE" "$TARGET_LUFS" "$MAX_TP"; do
  if ! is_number "$v"; then echo "Not a number: $v" >&2; exit 2; fi
done

if [ ! -f "$INPUT" ]; then
  echo "Input file not found: $INPUT" >&2
  exit 2
fi

# ---- output dir: never overwrite without asking ----------------------------
if [ -e "$OUT" ] && [ ! -d "$OUT" ]; then
  echo "OUTPUT_DIR exists and is not a directory: $OUT" >&2
  exit 2
fi
if [ -d "$OUT" ] && [ -n "$(ls -A "$OUT" 2>/dev/null)" ]; then
  if [ -t 0 ]; then
    printf 'Output folder %s is not empty. Files with the same names will be skipped, not overwritten. Continue? [y/N] ' "$OUT"
    read -r answer
    case "$answer" in y|Y|yes|YES) ;; *) echo "Stopped. Nothing was changed."; exit 0 ;; esac
  else
    echo "Output folder $OUT is not empty and this is not an interactive shell." >&2
    echo "Pass a new, empty folder instead. Nothing was changed." >&2
    exit 2
  fi
fi
mkdir -p "$OUT/stills" "$OUT/cuts" || exit 2

FF="ffmpeg -hide_banner -nostdin -n"
log() { printf '%s\n' "$*"; }

# ---- 1. specs ---------------------------------------------------------------
log "1/6 Reading specs with ffprobe..."
ffprobe -v error \
  -show_entries format=filename,format_name,duration,size,bit_rate \
  -show_entries stream=index,codec_type,codec_name,profile,width,height,sample_aspect_ratio,display_aspect_ratio,r_frame_rate,avg_frame_rate,pix_fmt,color_range,color_space,color_transfer,color_primaries,field_order,sample_rate,channels,channel_layout,bit_rate \
  -of default=noprint_wrappers=0 "$INPUT" > "$OUT/specs.txt" 2>&1
if [ ! -f "$OUT/specs.txt" ]; then echo "ffprobe could not read the file." >&2; exit 3; fi

probe() { ffprobe -v error -select_streams "$1" -show_entries "$2" -of default=nw=1:nk=1 "$INPUT" 2>/dev/null | head -1; }
V_CODEC=$(probe v:0 stream=codec_name)
V_W=$(probe v:0 stream=width)
V_H=$(probe v:0 stream=height)
V_FPS=$(probe v:0 stream=avg_frame_rate)
V_PIX=$(probe v:0 stream=pix_fmt)
V_RANGE=$(probe v:0 stream=color_range)
V_SPACE=$(probe v:0 stream=color_space)
V_TRC=$(probe v:0 stream=color_transfer)
V_PRIM=$(probe v:0 stream=color_primaries)
A_CODEC=$(probe a:0 stream=codec_name)
A_RATE=$(probe a:0 stream=sample_rate)
A_CH=$(probe a:0 stream=channels)
DURATION=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$INPUT" 2>/dev/null | head -1)

if [ -z "$V_CODEC" ]; then echo "No video stream found in $INPUT." >&2; exit 3; fi

# ---- 2. interval stills -----------------------------------------------------
log "2/6 Extracting one still every ${INTERVAL}s..."
$FF -loglevel error -i "$INPUT" -vf "fps=1/${INTERVAL}" -q:v 2 "$OUT/stills/still_%04d.jpg"
N_STILLS=$(ls "$OUT/stills" 2>/dev/null | grep -c '\.jpg$')

# ---- 3. cut stills (first frame + scene changes) ----------------------------
log "3/6 Extracting a still at every cut (scene threshold ${SCENE})..."
$FF -loglevel info -i "$INPUT" \
  -vf "select='eq(n\,0)+gt(scene\,${SCENE})',showinfo" -fps_mode vfr -q:v 2 \
  "$OUT/cuts/cut_%04d.jpg" 2> "$OUT/.cuts.log"
grep -o 'pts_time:[0-9.]*' "$OUT/.cuts.log" | cut -d: -f2 > "$OUT/cut_times.txt"
rm -f "$OUT/.cuts.log"   # fixed name created by this script only
N_CUTS=$(grep -c . "$OUT/cut_times.txt" 2>/dev/null || echo 0)

# ---- 4. contact sheets ------------------------------------------------------
log "4/6 Building contact sheets (6x5, 30 stills per sheet)..."
if [ "$N_STILLS" -gt 0 ]; then
  $FF -loglevel error -framerate 1 -i "$OUT/stills/still_%04d.jpg" \
    -vf "scale=320:-2,tile=6x5:padding=4:margin=4" -q:v 3 "$OUT/contact_sheet_%02d.jpg"
fi
N_SHEETS=$(ls "$OUT" 2>/dev/null | grep -c '^contact_sheet_.*\.jpg$')

# ---- 5. loudness (EBU R128 / ITU-R BS.1770) ---------------------------------
I_LUFS=""; LRA=""; TP=""
if [ -n "$A_CODEC" ]; then
  log "5/6 Measuring loudness (ebur128, true peak)..."
  ffmpeg -hide_banner -nostdin -nostats -i "$INPUT" -map 0:a:0 \
    -af "ebur128=peak=true" -f null - 2>&1 | sed -n '/Summary:/,$p' > "$OUT/loudness.txt"
  I_LUFS=$(awk '/Integrated loudness:/{f=1} f&&/I:/{print $2; exit}' "$OUT/loudness.txt")
  LRA=$(awk '/Loudness range:/{f=1} f&&/LRA:/{print $2; exit}' "$OUT/loudness.txt")
  TP=$(awk '/True peak:/{f=1} f&&/Peak:/{print $2; exit}' "$OUT/loudness.txt")
else
  log "5/6 No audio stream: skipping loudness."
  echo "No audio stream." > "$OUT/loudness.txt"
fi

# ---- 6. levels, black frames, silence ---------------------------------------
log "6/6 Checking luma levels (1 frame/s), black segments and silence..."
LEVELS=$(ffmpeg -hide_banner -nostdin -i "$INPUT" -map 0:v:0 \
  -vf "fps=1,signalstats,metadata=print:key=lavfi.signalstats.YMIN,metadata=print:key=lavfi.signalstats.YMAX" \
  -f null - 2>&1)
Y_MIN=$(printf '%s\n' "$LEVELS" | grep -o 'signalstats.YMIN=[0-9]*' | cut -d= -f2 | sort -n | head -1)
Y_MAX=$(printf '%s\n' "$LEVELS" | grep -o 'signalstats.YMAX=[0-9]*' | cut -d= -f2 | sort -n | tail -1)
BLACK=$(ffmpeg -hide_banner -nostdin -i "$INPUT" -map 0:v:0 -vf "blackdetect=d=0.5:pix_th=0.10" -an -f null - 2>&1 \
  | grep -o 'black_start:[0-9.]* black_end:[0-9.]*' )
SILENCE=""
if [ -n "$A_CODEC" ]; then
  SILENCE=$(ffmpeg -hide_banner -nostdin -i "$INPUT" -map 0:a:0 -af "silencedetect=n=-50dB:d=1" -f null - 2>&1 \
    | grep -o 'silence_start: [0-9.]*\|silence_end: [0-9.]*' | paste - - 2>/dev/null)
fi

# ---- verdict helpers --------------------------------------------------------
flag_lufs="n/a"; flag_tp="n/a"
if [ -n "$I_LUFS" ]; then
  flag_lufs=$(awk -v i="$I_LUFS" -v t="$TARGET_LUFS" 'BEGIN{d=i-t; if(d<0)d=-d; print (d<=1.0)?"OK (within 1 LU)":"CHECK (more than 1 LU off target)"}')
fi
if [ -n "$TP" ]; then
  flag_tp=$(awk -v p="$TP" -v m="$MAX_TP" 'BEGIN{print (p<=m)?"OK":"CHECK (above max)"}')
fi
levels_note="n/a"
if [ -n "$Y_MIN" ] && [ -n "$Y_MAX" ]; then
  levels_note=$(awk -v lo="$Y_MIN" -v hi="$Y_MAX" -v pix="$V_PIX" -v r="$V_RANGE" 'BEGIN{
    if (pix ~ /10/ ) { blo=64; bhi=940 } else { blo=16; bhi=235 }
    if (r=="pc") print "full range tagged; luma " lo "-" hi;
    else if (lo<blo || hi>bhi) print "luma " lo "-" hi " goes outside legal " blo "-" bhi " (check if delivering limited range)";
    else print "luma " lo "-" hi " within legal " blo "-" bhi }')
fi

# ---- summary ----------------------------------------------------------------
{
  echo "# Video spot-check summary"
  echo
  echo "- File: $(basename "$INPUT")"
  echo "- Duration: ${DURATION:-unknown} s"
  echo "- Video: ${V_CODEC} ${V_W}x${V_H} @ ${V_FPS} fps, ${V_PIX}"
  echo "- Colour tags: range=${V_RANGE:-unset}, space=${V_SPACE:-unset}, transfer=${V_TRC:-unset}, primaries=${V_PRIM:-unset}"
  echo "- Audio: ${A_CODEC:-none} ${A_RATE:+${A_RATE} Hz} ${A_CH:+${A_CH} ch}"
  echo "- Loudness: integrated ${I_LUFS:-n/a} LUFS (target ${TARGET_LUFS}) -> ${flag_lufs}"
  echo "- True peak: ${TP:-n/a} dBTP (max ${MAX_TP}) -> ${flag_tp}"
  echo "- Loudness range: ${LRA:-n/a} LU"
  echo "- Luma levels (sampled 1 frame/s): ${levels_note}"
  if [ -n "$BLACK" ]; then
    echo "- Black segments (>=0.5 s):"; printf '%s\n' "$BLACK" | sed 's/^/  - /'
  else
    echo "- Black segments (>=0.5 s): none"
  fi
  if [ -n "$A_CODEC" ]; then
    if [ -n "$SILENCE" ]; then
      echo "- Silence (< -50 dB, >=1 s):"; printf '%s\n' "$SILENCE" | sed 's/^/  - /'
    else
      echo "- Silence (< -50 dB, >=1 s): none"
    fi
  fi
  echo "- Stills: ${N_STILLS} (every ${INTERVAL} s) in stills/"
  echo "- Cut stills: ${N_CUTS} (first frame + cuts at scene>${SCENE}) in cuts/, times in cut_times.txt"
  echo "- Contact sheets: ${N_SHEETS}"
  echo "- Still to do by eye: view every contact sheet and cut still for typos, glitches, wrong shots, banding, logo/caption safe areas"
} > "$OUT/summary.md"

log ""
cat "$OUT/summary.md"
log ""
log "Done. Output in: $OUT"
