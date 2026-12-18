# Render low, AI-upscale to 4K

A measured test (December 2026): a 10 s clip with 12 models and 3D text, EEVEE, rendered on an M1 Max and an RTX 3050.

| Route | Time for 300 frames | Quality |
|---|---|---|
| Native 4K | about 15.4 s per frame on the Mac, about 40 min on 2 machines | Reference |
| 720p + Real-ESRGAN `realesr-animevideov3` x3 | 8 min render + 1.5 min upscale | Big shapes, reflections, glass and large text are clean. Tiny text gets garbled. Fine textures turn slightly plastic. |
| 720p + `realesrgan-x4plus` x4, downscaled | about 9 s per frame to upscale | Over-sharpened and heavy edges. Not worth it. |
| 720p + Lanczos resize | instant | Visibly soft |

## Recommendation
- Render the 3D at **1080p** and upscale **x2**. It should keep most of the texture at an estimated 2–3× the speed of native 4K (interpolated, not timed).
- **Never upscale text.** Render titles as separate native-4K overlays (`scripts/render_title.sh`) and composite them in the edit.
- Use native 4K or Cycles 1440p for hero close-ups with fine micro-texture, such as jewellery or watch dials.

## Running it
- Real-ESRGAN ncnn-vulkan (a portable exe) runs on the Windows GPU box. Keep third-party AI binaries off the main laptop.
- Run it **from its own folder**, because it finds `models/` relative to the current directory.
- PowerShell `.ps1` files may be blocked by execution policy, so call the exe directly over SSH.
- Frames travel over the SMB share. Encoding happens on the Mac with ffmpeg (`hevc_videotoolbox`, 10-bit, 80 Mb/s for previews).

`scripts/upscale_remote.sh <in_dir_on_share> <out_dir_on_share> [model] [scale]`
