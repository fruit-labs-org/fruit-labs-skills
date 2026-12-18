# Safe zones and specs (1080x1920)

## One safe box for all platforms
Based on Meta's Reels guidance (keep 14 % top, 35 % bottom, 6 % each side free of text and logos):
| Edge | % | px at 1080x1920 |
|---|---|---|
| Top | 14 % | 269 |
| Bottom | 35 % | 672 |
| Left / right | 6 % | 65 |
Text/logo box: **x 65–1015, y 269–1248**. Faces can extend outside it; words and logos can't.

Make an overlay to check stills (ffmpeg, no drawtext needed):
```
ffmpeg -f lavfi -i "color=c=black@0:s=1080x1920,format=rgba,geq=r=255:g=0:b=0:a='if(between(X\,65\,1015)*between(Y\,269\,1248)\,0\,90)'" -frames:v 1 safe_overlay.png
ffmpeg -ss 1 -i reel.mp4 -i safe_overlay.png -filter_complex overlay -frames:v 1 check_1s.png
```
Anything readable inside the red tint is at risk.

TikTok and YouTube Shorts UIs (right-side action buttons, bottom caption) are covered by this box in practice. Their exact official pixel numbers could not be verified for 2026; check one test upload in the app's preview before a campaign.

## Platform notes
- **YouTube Shorts:** square or vertical uploads up to 3 minutes are classified as Shorts (rule applies to uploads from 15 Oct 2024). Use 16:9 to keep a video long-form.
- **Instagram Reels ads (Meta):** 9:16, recommended 1440x2560, files up to 4 GB, ads up to 15 minutes.
- **Organic Reels/TikTok length limits change often:** check in the app before promising a length.
- Same fps as the source; H.264 High, AAC 48 kHz, `+faststart`.

## Caption style (default)
- 2–4 words per cue, 1–2 lines, cues 0.7–2.0 s.
- Semibold sans, ~64–80 px cap height at 1080 wide, white with a soft shadow (no thick outlines); key word in the brand colour.
- Position: upper-middle of the safe box (y ≈ 900–1150) or just under the speaker's chin; never over the mouth.
- Static captions or a gentle fade/slide; no bouncing.

## Cover frame
- Face + ≤ 5 words of hook text, inside the centre 1080x1350 (4:5) area, ideally the centre 1080x1080 too.
