#!/bin/bash
# AI-upscale a PNG sequence on a Windows GPU node over SSH with Real-ESRGAN ncnn-vulkan.
# upscale_remote.sh <in_dir> <out_dir> [model] [scale]
#   Directories are Windows paths on the node, usually inside the shared farm folder.
#   model: realesr-animevideov3 (fast, video-stable; scale 2/3/4) or realesrgan-x4plus (slow, x4 only)
# Env:
#   UPSCALE_HOST    ssh alias of the GPU node (default: gpu-box)
#   REALESRGAN_DIR  folder that holds realesrgan-ncnn-vulkan.exe and models\
#                   (default: C:\tools\realesrgan)
# 720p x3 = exactly 3840x2160. For 1080p use scale 2.
set -euo pipefail
IN="$1"; OUT="$2"; MODEL="${3:-realesr-animevideov3}"; SCALE="${4:-3}"
HOST="${UPSCALE_HOST:-gpu-box}"; DIR="${REALESRGAN_DIR:-C:\\tools\\realesrgan}"
# The exe finds models\ relative to the current directory, so cd into it first.
ssh "$HOST" "cd '$DIR'; New-Item -ItemType Directory -Force '$OUT' | Out-Null; \
  \$t = Get-Date; .\\realesrgan-ncnn-vulkan.exe -i '$IN' -o '$OUT' -n $MODEL -s $SCALE -f png -j 2:2:2 2>&1 | Out-Null; \
  'UPSCALE_DONE {0} files in {1:n1} s' -f (Get-ChildItem '$OUT').Count, ((Get-Date) - \$t).TotalSeconds"
