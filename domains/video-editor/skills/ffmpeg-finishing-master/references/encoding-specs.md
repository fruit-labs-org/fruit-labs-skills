# Encoding specs

## Master (archival)
| Item | Setting | ffmpeg |
|---|---|---|
| Codec | ProRes 422 HQ | `-c:v prores_ks -profile:v hq -vendor apl0` |
| Pixels | 10-bit 4:2:2 | `-pix_fmt yuv422p10le` |
| Colour | BT.709, limited range | `setparams=...` + `-color_primaries bt709 -color_trc bt709 -colorspace bt709` |
| Audio | PCM 24-bit, 48 kHz | `-c:a pcm_s24le -ar 48000` |
| Size | about 4 GB per 108 s at 3840x2160 30 fps (measured) | |

prores_ks profiles: `proxy`, `lt`, `standard`, `hq`, `4444`, `4444xq`. Use `4444` (`-pix_fmt yuva444p10le`) only when the client needs alpha.

## Choosing a delivery codec
- **H.264 (libx264)**: plays everywhere, the upload format YouTube recommends. CRF 16 slow for finals, CRF 20 for review links.
- **HEVC (libx265)**: about half the size at equal quality, 10-bit, Apple-friendly with `-tag:v hvc1`. Some web/social pipelines re-encode it anyway, so upload H.264 to them.
- **VideoToolbox (`h264_videotoolbox`, `hevc_videotoolbox`)**: very fast on Apple silicon, quality via `-q:v` (1–100). Use for drafts; software encoders win per bit for finals.
- Never deliver ProRes to social platforms; never archive only H.264.

## YouTube recommended upload (SDR)
- MP4, moov atom at the front (`-movflags +faststart`), no edit lists.
- H.264 High profile, CABAC, progressive, closed GOP of half the frame rate, 4:2:0.
- AAC-LC (or Opus) 48 kHz.
- Bitrates (VBR, no hard limit): 1080p 8 Mbps (24–30 fps) / 12 Mbps (48–60); 1440p 16 / 24; 2160p 35–45 / 53–68.
- BT.709 primaries, transfer and matrix.
- Upload at the recorded frame rate (24, 25, 30, 48, 50, 60).
- Uploading 4K even for a 1080p film gets the higher-bitrate VP9/AV1 ladder on YouTube's side; this is common practice, not an official promise.

## Vertical / social
- 1080x1920 (9:16). Meta's Reels ad spec lists 1440x2560 as the recommended resolution, files up to 4 GB.
- Keep text out of the top 14 %, bottom 35 % and 6 % on each side (Meta Reels guidance).
- YouTube treats square or vertical uploads up to 3 minutes as Shorts.

## Speed variants
- `setpts=PTS/<s>` + `atempo=<s>`; `atempo` takes 0.5–2.0 per instance (chain two for more).
- Output fps stays the same, frames are dropped (faster) or duplicated (slower). For slow motion use optical flow (`minterpolate`) or re-render; duplicates judder.
- If music must stay on a bar grid, re-time the edit to the new BPM instead and re-mix.

## Probing
```
ffprobe -v error -show_entries stream=codec_name,codec_tag_string,profile,width,height,pix_fmt,color_primaries,color_transfer,color_space,r_frame_rate:format=duration,bit_rate -of default=nw=1 file
ffmpeg -nostats -i file -af ebur128=peak=true -f null - 2>&1 | tail -12
```
