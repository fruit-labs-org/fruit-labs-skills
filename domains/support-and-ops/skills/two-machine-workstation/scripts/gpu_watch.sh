#!/usr/bin/env bash
# gpu_watch.sh - sample GPU utilisation on the remote box once per second for a whole job,
# log it to CSV and print a summary that proves (or disproves) the GPU was really busy.
# Read-only: it only runs nvidia-smi --query-gpu on the remote machine.
#
#   gpu_watch.sh [HOST] [SECONDS] [CSV_OUT]
#   gpu_watch.sh gpu-box 600 gpu_job.csv      # 10 minutes; Ctrl-C stops early and still summarises
#
# One SSH connection streams samples (nvidia-smi -l 1) instead of opening a connection per second.
# Needs key-based SSH (BatchMode=yes: it fails instead of prompting for a password).
# For testing without a GPU box: GPU_WATCH_CMD='your fake generator' gpu_watch.sh
#   (the command must print CSV lines: timestamp, util %, mem used MiB, mem total MiB, temp C, power W)

set -u
HOST=${1:-gpu-box}
SECS=${2:-300}
OUT=${3:-gpu_watch_$(date +%Y%m%d_%H%M%S).csv}
FIELDS="timestamp,utilization.gpu,memory.used,memory.total,temperature.gpu,power.draw"
case "$SECS" in ''|*[!0-9]*) echo "SECONDS must be a whole number" >&2; exit 2 ;; esac
[ -e "$OUT" ] && { echo "refusing to overwrite existing $OUT" >&2; exit 2; }

if [ -n "${GPU_WATCH_CMD:-}" ]; then
  CMD=$GPU_WATCH_CMD
else
  CMD="ssh -o BatchMode=yes -o ConnectTimeout=10 $HOST nvidia-smi --query-gpu=$FIELDS --format=csv,noheader,nounits -l 1"
fi

echo "$FIELDS" > "$OUT"
echo "Sampling $HOST every 1 s for up to $SECS s -> $OUT (Ctrl-C to stop early)"
FIFO=$(mktemp -u "${TMPDIR:-/tmp}/gpu_watch.XXXXXX"); mkfifo "$FIFO" || exit 1
sh -c "$CMD" > "$FIFO" 2>/dev/null &
SRC_PID=$!
cleanup() { kill "$SRC_PID" 2>/dev/null; rm -f -- "$FIFO"; }
trap 'cleanup' EXIT
trap 'STOP=1' INT TERM
STOP=0; N=0
exec 3< "$FIFO"
while [ "$STOP" -eq 0 ] && [ "$N" -lt "$SECS" ] && IFS= read -r line <&3; do
  case "$line" in ''|*timestamp*) continue ;; esac
  echo "$line" >> "$OUT"; N=$((N+1))
  # live line: util and memory of GPU 0 (multi-GPU rows are all logged)
  printf '\r%5d samples | %s' "$N" "$(echo "$line" | awk -F', *' '{printf "util %3s%%  mem %s/%s MiB  %s C  %s W", $2,$3,$4,$5,$6}')"
done
exec 3<&-
echo
[ "$N" -gt 0 ] || { echo "No samples. Check: ssh $HOST nvidia-smi   (keys, PATH, driver)"; exit 1; }

awk -F', *' 'NR>1 && $2 !~ /^[0-9.]+$/ { bad++ }
NR>1 && $2 ~ /^[0-9.]+$/ {
  n++; s+=$2; if ($2>mx) mx=$2; if ($2<10) idle++; if ($2>=80) busy++; if ($3>mm) mm=$3; tot=$4; if ($5>mt) mt=$5
} END {
  if (bad) printf "Note: %d sample(s) unreadable ([Unknown Error]/[N/A]); common when a hybrid-graphics GPU is asleep/idle.\n", bad
  if (!n) { print "no numeric samples"; exit 1 }
  printf "Summary: %d samples | avg util %.0f%% | max %d%% | >=80%%: %.0f%% of time | <10%% (idle): %.0f%% of time\n", n, s/n, mx, 100*busy/n, 100*idle/n
  printf "         peak memory %d/%d MiB | peak temp %d C\n", mm, tot, mt
  if (s/n < 50) print "Verdict: GPU mostly waiting -> look for a CPU/IO bottleneck, CPU fallback, or too-small batches."
  else          print "Verdict: GPU is doing the work."
}' "$OUT"
