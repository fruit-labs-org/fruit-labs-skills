# Export and checks

## Masters
```bash
# ProRes 422 HQ, BT.709, from a PNG sequence
ffmpeg -framerate 30 -i f/%05d.png -c:v prores_ks -profile:v 3 -vendor apl0 -pix_fmt yuv422p10le \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 logo_intro_3s.mov
# ProRes 4444 with alpha (PNG sequence must be RGBA)
ffmpeg -framerate 30 -i f/%05d.png -c:v prores_ks -profile:v 4 -pix_fmt yuva444p10le logo_intro_alpha.mov
# Web
ffmpeg -i logo_intro_3s.mov -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -movflags +faststart logo_intro_3s.mp4
```
Add the sound logo: `-i sound_logo.wav -c:a pcm_s24le` for ProRes, `-c:a aac -b:a 192k` for MP4.

## Checks
```bash
ffprobe -v error -show_entries stream=codec_name,profile,pix_fmt,width,height,r_frame_rate -of compact logo_intro_alpha.mov
# alpha over white and black
ffmpeg -f lavfi -i color=white:s=1920x1080 -i logo_intro_alpha.mov -filter_complex "[0][1]overlay=shortest=1" -update 1 -frames:v 1 on_white.png
ffmpeg -f lavfi -i color=black:s=1920x1080 -i logo_intro_alpha.mov -filter_complex "[0][1]overlay=shortest=1" -update 1 -frames:v 1 on_black.png
```
For a frame-accurate check of the hold, export the last frame: `ffmpeg -sseof -0.1 -i logo_intro_3s.mov -update 1 -frames:v 1 last.png`.

## Lottie / dotLottie
- Export from After Effects with the LottieFiles plugin (Lottie JSON, optimised JSON, dotLottie). dotLottie is smaller and can bundle images.
- Keep to shape layers, masks, trim paths, transforms; avoid effects and 3D layers that Lottie doesn't support.
- Preview in a Lottie player at the target size; check file size (aim well under 100 KB for a header animation).
- Respect `prefers-reduced-motion` on the website: show the static logo instead.
