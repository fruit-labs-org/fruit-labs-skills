# Delivery and publishing

## Files
- `<Film>_4K_ProRes.mov`: the master.
- `<Film>_1080p_instagram.mp4`: x264, CRF 16, from the master.
- `youtube_thumbnail.jpg` (1920x1080), `instagram_post_4x5.jpg` (1080x1350), `instagram_reel_cover_9x16.jpg` (1080x1920). Render these from HTML with headless Chrome, over a hero frame.

## Copy
- **YouTube title:** brand + product + "3D Product Film | Blender".
- **Description:** what it is, the tools used, a music credit with the exact artist and track name, and "watch in 4K with headphones".
- **Instagram:** 2–3 short lines, a music credit and at most 5 hashtags.
- **Messages to people (WhatsApp, LinkedIn):** polite, minimal, no emoji, the link, and "watch in 4K with headphones".

## Posting
- Only post or send when the user asks, every time.
- **Posting to Instagram from a computer over ADB:**
  - `adb push` the video
  - open Android's share sheet with a `content://media` URI
  - tap through, checking `adb exec-out screencap` after every step
- **ADB typing pitfalls:**
  - `input text` drops `#` (and autocomplete eats hashtags)
  - the keyboard autocorrects brand names
  - type the caption, then check it on a screenshot
