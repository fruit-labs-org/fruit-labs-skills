---
name: social-captions-hashtags
description: Writes platform-ready captions, titles, descriptions and hashtag sets for Instagram, YouTube, LinkedIn and Facebook posts, with music credits and viewing notes. Use when the user asks for a caption, Instagram caption, YouTube title and description, hashtags, "write the post copy", alt text, a music credit line, or copy for a reel, short or film launch. Enforces current limits such as at most 5 hashtags on Instagram and keeps the hook inside the visible preview.
license: MIT
metadata:
  author: Fruit Labs
  domain: social-media-manager
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Captions, titles and hashtags

You get copy-ready text per platform: the hook inside the visible preview, a short body, a credit line, a call to action and a small, relevant hashtag set. The standard used on real film launches: short, calm, factual, no hype words, exact music credit, at most 5 hashtags on Instagram, and every claim checked against the source.

## Intake
1. **What is the post and the one thing a viewer should take away?** Default: take it from the video's end card or brief.
2. **Platforms?** Default: Instagram + YouTube.
3. **Music used and its exact credit** (artist, track, library or licence)? Default: ask; never guess a credit.
4. **Call to action?** Default: none on art pieces; "link in bio" or the URL on product posts.
5. **Tone?** Default: calm, plain, confident, no emoji or at most one.
6. **Tag or credit anyone** (collaborators, client handle)? Default: only with the user's confirmation of the handle.

## Output levels
- `quick`: one caption per platform + hashtags.
- `standard` (default): per platform: caption, hashtags, credit line, alt text; YouTube title + description + chapters if over 2 min.
- `detailed`: standard + 2 alternative hooks per platform + pinned first comment.
- `expert`: detailed + a hook A/B plan and keyword notes for YouTube search.
- Audience: `beginner` explains why each line is there; `pro` is just the copy; `client-ready` is a clean doc with a line for approval.

## Workflow
1. **Collect facts.** Product names, specs and claims come from the official source or the brief. Copy names exactly (capitals, spacing). Write them down before drafting.
2. **Write the hook first.**
   - Instagram: the first ~125 characters show before "more". Put the point there.
   - LinkedIn: about 210 characters show on desktop, fewer on mobile.
   - YouTube title: up to 100 characters; keep the key words in the first ~70.
3. **Write the body.** 2–3 short lines on Instagram. One idea per line. No walls of text.
4. **Add the credit line** in this form: `Music: <Artist> – <Track> (<library/licence>)`. Add `Made with: <tools>` if the audience cares about craft.
5. **Viewing note** for films and high-quality video: "Watch in 4K with headphones." (YouTube description and messages; on Instagram only if the post links to the 4K version.)
6. **Hashtags.**
   - Instagram: at most **5**, in the caption, specific over generic (one brand/product, one category, one craft, one community, one local if relevant). Instagram is rolling out a hard limit of 5 per Reel/post caption.
   - YouTube: 0–3 in the description (house rule). Never stuff.
   - LinkedIn: 0–3 at the end.
   - No banned, unrelated or trending-bait tags.
7. **Alt text** for stills and carousels: what is in the image, in one sentence, no "image of".
8. **YouTube description:** line 1 = what it is; line 2 = viewing note; then credits, tools, chapters (`00:00 Intro` format, first at 00:00, at least 3, each ≥10 s), links.
9. **Check counts** with a script (see Verify) and fix before handing over.
10. Save as `copy_<post-id>.md` with one heading per platform.

## Quality bar
- [ ] Instagram caption ≤ 2,200 characters; hook inside the first 125.
- [ ] Instagram hashtags ≤ 5; each one relevant to the post.
- [ ] YouTube title ≤ 100 characters; description ≤ 5,000.
- [ ] LinkedIn post ≤ 3,000 characters.
- [ ] Every product name and number matches the source exactly.
- [ ] Music credit names the exact artist and track as the licence requires.
- [ ] No emoji in professional/LinkedIn copy unless the user asks; at most one elsewhere.
- [ ] Paid partnerships carry the platform's paid-partnership label (the user sets it in the app) and a plain disclosure.
- [ ] Alt text present for every still.

## Common mistakes
- **Brand names autocorrected or re-capitalised.** Copy from the source, then re-read character by character. Typing on a phone keyboard changes them silently (see `social-posting-workflow`).
- **30 hashtags out of habit.** Instagram now caps captions at 5; extra tags fail or get trimmed. Choose 5 specific ones.
- **Hype words** ("revolutionary", "insane", "game-changer"). Reviewers and audiences read them as cheap. State the fact instead.
- **Hook buried after the credit line.** The preview shows only the first lines; the credit goes last.
- **Guessing the music credit.** A wrong credit can trigger a claim or breach the licence. Ask or read the licence file.
- **Tagging the wrong handle.** Handles change; confirm with the user.
- **Hashtags in the first line of LinkedIn.** They waste the preview.

## Verify before done
Run and show (headings in the copy file: `## Instagram`, `## YouTube-title`, `## YouTube-description`, `## LinkedIn`, `## WhatsApp`):
```bash
python3 scripts/check_copy.py copy_<post-id>.md --names "<Exact Product Name>,<Brand>"
```
It prints characters, hashtag count and the visible preview per platform, checks YouTube chapters (first 00:00, at least 3, each at least 10 s), warns on emoji in WhatsApp text and on case-mismatched names, and exits 1 on a broken limit. Fix every FAIL. Then read every product name and the credit line against the source and say so.

## Handover
- `copy_<post-id>.md`: per-platform caption, hashtags, credit, alt text, YouTube title/description/chapters.
- A short list of anything the user must confirm (handles, claims, credit).

## Examples
1. "Write the Instagram caption and YouTube description for our 90-second 3D product film. Music is from a stock library." → hook line, 2 body lines, credit, 5 hashtags; YouTube title, description with "Watch in 4K with headphones", tools and credit.
2. "Give me 3 hook options for this reel about our kitchen redesign." → 3 hooks under 125 characters, each a different hook type.
3. "LinkedIn post announcing our new studio film, no emoji." → 4–6 short lines, link, no hashtags or up to 3 at the end.
4. "Hashtags for a reel about handmade ceramics in Kochi." → 5 tags: craft, category, product, community, local.

## References
- `references/platform-copy-rules.md`: limits, preview lengths, credit formats, templates. Read when unsure about a limit.
- `references/sources.md`: sources.
- `scripts/check_copy.py`: read-only limit checker (tested on good and bad samples).
