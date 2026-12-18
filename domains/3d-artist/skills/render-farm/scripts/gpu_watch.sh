#!/bin/bash
# Sample GPU use once per second across at least one whole frame, on the local Mac and/or an NVIDIA node over SSH.
# gpu_watch.sh [seconds=60] [ssh_host]
#   NVIDIA node: nvidia-smi utilisation, VRAM and temperature per second, then min/avg/max.
#   A single sample lies: EEVEE/Cycles idle between frames, and CPU denoise leaves the GPU idle for seconds.
#   macOS: prints the Blender processes' CPU share (Apple GPU use needs sudo powermetrics; not run here).
set -uo pipefail
SECS="${1:-60}"; HOST="${2:-}"
if [ -n "$HOST" ]; then
  ssh "$HOST" "nvidia-smi --query-gpu=utilization.gpu,memory.used,temperature.gpu --format=csv,noheader,nounits -l 1" 2>/dev/null \
  | head -n "$SECS" | awk -F', ' '{u=$1+0; n++; s+=u; if(n==1||u<mn)mn=u; if(u>mx)mx=u; if($2+0>vm)vm=$2+0; if($3+0>tm)tm=$3+0; printf "%3ds gpu %3d%%  vram %5d MiB  %2d C\n", n, u, $2, $3}
    END{ if(n) printf "SUMMARY %s samples=%d gpu min/avg/max = %d/%.0f/%d %%  vram peak %d MiB  temp peak %d C\n", "'"$HOST"'", n, mn, s/n, mx, vm, tm; else print "no samples (ssh or nvidia-smi failed)"}'
else
  for i in $(seq 1 "$SECS"); do
    ps -Ao pcpu,comm | awk '/[Bb]lender/{s+=$1} END{printf "%3ds blender cpu %5.0f%%\n", '"$i"', s}'
    sleep 1
  done
fi
