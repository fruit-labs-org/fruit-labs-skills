# Thumbnail and cover specs (checked 2026-12-18)

## YouTube long-form thumbnail
- Aspect 16:9. YouTube Help now recommends **3840x2160**; minimum width 640 px. 1280x720 is the long-standing floor that still works everywhere.
- Formats: JPG or PNG (GIF/BMP also accepted historically).
- File size: YouTube Help lists **up to 50 MB** (desktop and mobile). Older official guidance and many third-party tools still say **2 MB**. Keep JPEGs under 2 MB unless you know the upload path accepts more.
- Custom thumbnails need a verified channel. Daily custom-thumbnail limits apply ("Daily custom thumbnail limit reached": wait 24 h).
- Thumbnails must follow Community Guidelines (no sexual, violent, hateful or harmful imagery); violations can remove the feature for 30 days.
- Vertical videos with a 16:9 custom thumbnail may be shown with an auto-generated 4:5 thumbnail on Home/Subscriptions.

## YouTube Shorts thumbnail
- 9:16, recommended 2160x3840, minimum height 640 px.

## Safe zones (practical, from the UI, not an official spec)
- Bottom-right ~16 % width x 12 % height: duration badge.
- Bottom ~5 %: red progress bar on watched videos.
- Top-right corner: "watch later"/queue icons on hover (desktop).

## Social covers made from the same template
| Use | Size | Keep text inside |
|---|---|---|
| Instagram feed post 4:5 | 1080x1350 | central 1010x1280 |
| Reel / Shorts / TikTok cover 9:16 | 1080x1920 | centre 1080x1420 (top 250 px and bottom 250 px have UI); profile grid crops to the centre 3:4 |
| Square | 1080x1080 | central 1000x1000 |

## Rendering
- Headless Chrome screenshot is pixel-exact when `--force-device-scale-factor=1` and `--window-size=W,H` are passed as separate, correctly split arguments.
- JPEG: `ffmpeg -i in.png -q:v 2 out.jpg` (q 2–4 is visually lossless for thumbnails).
