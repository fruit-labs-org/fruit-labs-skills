---
name: youtube-thumbnail-design
description: Designs YouTube thumbnails (and matching Shorts, Instagram post and reel covers) as HTML/CSS rendered to PNG/JPEG with headless Chrome, at 1280x720 or larger, readable at phone-feed size. Use when the user asks for a YouTube thumbnail, video cover, "make a thumbnail for this video", a click-worthy cover image, a 16:9 or 9:16 cover, or a thumbnail A/B test set. Covers concept, hero-frame choice, text of three words or fewer, contrast, the duration-badge safe zone, a small-size readability check, and file-size limits.
license: MIT
metadata:
  author: Fruit Labs
  domain: motion-and-audio
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# YouTube thumbnail design

You get a thumbnail built as an HTML/CSS page and rendered to a pixel-exact PNG (plus a JPEG under the size limit), with a 320 px preview that proves it still reads in a phone feed. The method was used on real film releases: the thumbnail, the 4:5 post and the 9:16 reel cover all come from one hero frame and one HTML template, so the set looks consistent and re-rendering a text change takes seconds.

## Intake

1. **What is the video and the one promise of the click?** Default: take it from the title; the thumbnail shows the payoff, the title states it. Never repeat the title word for word.
2. **Hero image:** a frame from the video, a product render or a photo? Default: the sharpest, highest-contrast frame of the hero moment, exported at full resolution (`ffmpeg -ss <t> -i video -frames:v 1 hero.png`).
3. **Text on the image:** Default: 0–3 words, or none if the image tells the story.
4. **Brand look:** fonts, colours, logo. Default: system sans (SF Pro / Inter / Helvetica), white text, one accent colour taken from the hero image.
5. **Variants:** Default: 1 main design + 1 variant for YouTube's thumbnail test, plus 4:5 and 9:16 covers if the video is also posted on Instagram/Shorts.
6. **Output size:** Default: 1920x1080 PNG master, JPEG copy. 3840x2160 if the source is 4K (YouTube now recommends it; see references/specs.md).

## Output levels

- **quick:** one 1280x720 thumbnail with text, plus the 320 px preview.
- **standard (default):** a 1920x1080 master + JPEG, a variant for testing, a preview sheet, and the HTML source.
- **detailed:** standard plus 4:5 (1080x1350) post and 9:16 (1080x1920) reel/Shorts covers from the same template, and a channel-consistency check against the last 6 thumbnails.
- **expert:** detailed plus 3 concept directions (face/emotion, object/result, before/after), a test plan for YouTube's thumbnail test, and a reusable template with CSS variables for the series.
- **Audience:** `beginner` explains each design choice; `pro` gives files and the one-line rationale; `client-ready` adds a one-page board of the variants with the reason for each.

## Workflow

1. **Concept (2 min, before any pixels).** Write one sentence: "Viewer sees ___ and wants to know ___." Pick one focal point. Rules: one subject, one idea, max 3 words.
2. **Hero frame.** Scrub the video for the frame with the clearest subject and the strongest light. Export lossless:
   `ffmpeg -ss 00:01:23.4 -i master.mov -frames:v 1 -update 1 hero.png`
   For a face: eyes open, clear expression, not mid-blink. For a product: the hero angle with a clean silhouette.
3. **Layout from the template.** Copy `examples/thumbnail.html`. It uses `vw/vh` units, so one file renders at any size. Put the subject on one side and the text on the other. Keep the **bottom-right ~16% x 12% empty**: YouTube draws the duration badge there. Keep the bottom 10% free of key detail (progress bar on watched videos).
4. **Type.** Headline in a heavy weight at ≥ 8vw (≈ 150 px at 1920 wide). A secondary line, if any, can be thin (300) and small, right-aligned, matching the film's titles (the senior-reviewer look: calm, right-aligned, thin secondary text). Add a soft shadow or a dark gradient behind text; don't use heavy outlines.
5. **Contrast.** Text against its background must reach at least 4.5:1 (WCAG 2.2 contrast as a practical floor; aim higher). Separate the subject from the background with light, a rim or a darker vignette.
6. **Render:**
   `scripts/render_html_png.sh thumb.html out/thumb_1920.png 1920 1080 --preview`
   The script renders with headless Chrome, checks the real pixel size, refuses to overwrite (set `FORCE=1`), and writes `thumb_1920_preview_320.png`.
7. **JPEG under the limit:** `ffmpeg -i out/thumb_1920.png -q:v 2 out/thumb_1920.jpg`. Check the size: `ls -l`. Keep it under 2 MB to be safe on every upload path, even though YouTube's help page now allows larger files.
8. **Small-size check.** Open the 320 px preview at 100 %. Can you read every word? Is the subject recognisable in 1 second? If not, cut words, enlarge, simplify.
9. **Variants and covers.** Duplicate the HTML and change one variable at a time (text vs no text, crop, colour). For 9:16 covers, render 1080x1920 and keep text inside the centre 1080x1420 (UI covers the top and bottom).
10. **Hand over** with the HTML so later text changes are a re-render, not a redesign.

## Quality bar

- [ ] 16:9, at least 1280x720 (minimum width 640 per YouTube help); master at 1920x1080 or 3840x2160.
- [ ] JPEG/PNG under 2 MB (safe default; check current limit in references/specs.md).
- [ ] At most 3 words of text; readable on the 320 px preview.
- [ ] Text contrast ≥ 4.5:1 against its local background.
- [ ] Bottom-right duration badge zone empty of text and key detail.
- [ ] One focal point; the subject fills ≥ 40 % of the frame.
- [ ] Image is truthful to the video content (no misleading claims; follows YouTube Community Guidelines on thumbnails).
- [ ] Pixel size verified by the script output (`PNG ... 1920x1080`).
- [ ] Matches the channel's last thumbnails in font and colour system.

## Common mistakes

- **Tiny screenshot instead of 1920x1080.** Cause: Chrome's window size was passed as one unsplit string variable in zsh. Fix: the script builds an argument array; always read its `PNG ... WxH` line.
- **Too many words.** Juniors restate the title. At feed size, 6 words become noise. Cut to 3 or none; the title does the explaining.
- **Text under the timestamp.** The duration badge covers the bottom-right corner. Keep that corner empty.
- **Low-contrast "aesthetic" text.** Thin grey text on a busy frame vanishes at 320 px. Use thin type only for a small secondary line, on a clean area.
- **Blurry hero.** A frame grabbed from an H.264 web copy has compression mush. Grab from the ProRes master or the PNG sequence.
- **Fonts missing in headless Chrome.** A web font that isn't loaded falls back silently. Load fonts with `@font-face` from local files next to the HTML, and check the render visually.
- **Clickbait that the video doesn't deliver.** It raises clicks and kills retention. Show the real payoff.

## Verify before done

1. Run the script and show its output line with the real size.
2. Open and look at both the full PNG and the 320 px preview (describe what you see: subject, words, contrast).
3. `ls -l out/*.jpg` and confirm size < 2 MB.
4. Check the badge zone: crop the bottom-right and confirm it's empty: `ffmpeg -i out/thumb_1920.png -vf crop=iw*0.16:ih*0.12:iw*0.84:ih*0.88 corner.png`.
5. Re-read the intake: the promise, the words and the brand colours all match.

## Handover

- `thumb_1920.png`, `thumb_1920.jpg` (upload this), variant files, optional `cover_4x5.jpg`, `cover_9x16.jpg`.
- `thumb.html` + fonts + hero image (editable source).
- A note: which variant to run first and what the test is checking.
- Upload is done by the user, or by the agent only when the user asks.

## Examples

1. "Make a YouTube thumbnail for my 3D product film, use the hero frame at 0:42." → 1920x1080 PNG + JPEG, product left, 2-word headline right, 320 px preview checked.
2. "Give me two thumbnail options to A/B test for this tutorial." → two variants that differ in one variable (face vs result), with the reason for each.
3. "I need a thumbnail, an Instagram 4:5 post and a reel cover from the same frame." → one template, three renders at 1920x1080, 1080x1350, 1080x1920, text kept in safe areas.
4. "The thumbnail text is unreadable on my phone, fix it." → fewer words, bigger weight, contrast fixed, before/after 320 px previews.

## References

- `references/specs.md`: platform sizes, file limits, safe zones. Read before rendering for a new platform.
- `references/design-rules.md`: composition, type, colour and testing rules. Read when designing concepts.
- `references/sources.md`: URLs behind the facts.
- `scripts/render_html_png.sh`: renderer (tested at 1280x720, 1920x1080, 3840x2160 transparent).
- `examples/thumbnail.html`: responsive template.
