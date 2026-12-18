# Sources (checked 2026-12-18)

- Real-ESRGAN (BSD-3-Clause; models incl. `realesr-general-x4v3`, portable ncnn builds in release v0.2.5.0): https://github.com/xinntao/Real-ESRGAN
- Real-ESRGAN ncnn-vulkan (MIT licence; `-n` models realesr-animevideov3, realesrgan-x4plus, realesrgan-x4plus-anime, realesrnet-x4plus; runs on Intel/AMD/NVIDIA via Vulkan): https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan , licence: https://raw.githubusercontent.com/xinntao/Real-ESRGAN-ncnn-vulkan/master/LICENSE
- animevideov3 model notes (trained at x4, usable at x1–x3; frame-extract → upscale → reassemble workflow): https://raw.githubusercontent.com/xinntao/Real-ESRGAN/master/docs/anime_video_model.md
- FFmpeg codecs (ProRes, HEVC VideoToolbox): https://ffmpeg.org/ffmpeg-codecs.html
- YouTube recommended upload settings (4K SDR 35–45 Mb/s at 24–30 fps): https://support.google.com/youtube/answer/1722171

## Proven on real work
- All timings and quality observations come from the measured test described in `upscale-test.md` (December 2026).
