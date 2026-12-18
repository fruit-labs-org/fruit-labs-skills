---
name: social-posting-workflow
description: Runs the posting workflow for Instagram, YouTube, LinkedIn and Facebook, from final checks and scheduling to ADB-assisted posting from a computer to an Android phone, with a screenshot after every step and explicit user approval before anything goes live. Use when the user says post this, publish the reel, upload to YouTube, schedule the post, post from my phone, use adb to post, or "put it on Instagram". The agent never publishes without a fresh yes from the user for that exact post.
license: MIT
metadata:
  author: Fruit Labs
  domain: social-media-manager
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Posting workflow (manual, scheduler and ADB-assisted)

You get a post that goes out exactly as approved: the right file, the right caption with names spelled correctly, at most 5 hashtags on Instagram, the right cover and the right time, with screenshot proof of every step. This method was used on real film launches, including posting Reels from a computer through ADB. The hard rule: **post only with the user's explicit approval, every time**. Approval for one post is not approval for the next, and "go ahead with the plan" is not approval to press Share.

## Intake
1. **Which file, which platform, which account?** Default: the newest export in the deliverables folder; confirm the account name on screen before anything else.
2. **Caption and hashtags final?** Default: take `copy_<post-id>.md` from `social-captions-hashtags`; run its checker.
3. **Now or scheduled (date, time, time zone)?** Default: ask; never assume the time zone.
4. **Method?** Default: the platform's own app or web composer by the user; scheduler (Meta Business Suite, YouTube Studio) for planned posts; ADB-assisted only when the user asks to post from the computer to their Android phone.
5. **Cover frame, location, collaborators, music credit?** Default: cover = the hero frame chosen with the user; no collaborator tags unless confirmed.

## Output levels
- `quick`: a pre-flight checklist and the exact steps for the user to post themselves.
- `standard` (default): pre-flight + the agent prepares everything (file, caption file, cover) and walks the post up to the final button, then stops for approval.
- `detailed`: standard + screenshot log of each step + post-publish check (link, caption, cover, sound).
- `expert`: detailed + multi-platform rollout order, first-hour checklist (reply to comments, pin comment), and a posting log for the analytics report.
- Audience: `beginner` explains each screen; `pro` lists steps; `client-ready` gives a dated posting log.

## Workflow
1. **Pre-flight** (show results):
   - File: `ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of compact <file>`. Reels/Shorts 1080x1920 9:16; YouTube 16:9 up to 3840x2160; H.264 or HEVC, AAC 48 kHz.
   - Watch the first and last 3 seconds and one middle section; listen with headphones.
   - Caption: run `social-captions-hashtags/scripts/check_copy.py`. Instagram ≤ 5 hashtags, names exact.
2. **Choose the method:**
   - **User posts** (simplest, safest): give the file, the caption file and a checklist.
   - **Scheduler**: Instagram app scheduling (up to 75 days ahead per Instagram Help), Meta Business Suite, YouTube Studio (upload as Private, then Schedule). Write the time zone next to every time.
   - **API** (only with the user's own app/token): Instagram content publishing allows a limited number of API posts per 24 h (read `content_publishing_limit` at runtime; Meta docs say 100, older pages 50).
   - **ADB-assisted** (Android phone over USB, USB debugging on, the user's own phone): step 3.
3. **ADB-assisted posting.** Use `scripts/adb_post.sh` (dry-run by default; add `--run` to execute). Take a screenshot after **every** step and look at it before the next step.
   1. `adb_post.sh --run devices`: exactly one device, authorised. `shot start`.
   2. `adb_post.sh --run push final_reel.mp4`: copies to `/sdcard/Movies/`.
   3. `adb_post.sh --run scan /sdcard/Movies/final_reel.mp4`: asks the media scanner to index it (a deprecated broadcast that still works on many phones; if the file doesn't appear in the gallery, open it once in the phone's Files app).
   4. `adb_post.sh --run find-id /sdcard/Movies/final_reel.mp4`: gives the `_id`; the URI is `content://media/external/video/media/<id>`.
   5. `adb_post.sh --run share content://media/external/video/media/<id>`: opens Instagram's share flow (or `none` for the system chooser). `shot share`.
   6. Tap through (choose Reel, Next, cover, and so on) with `tap <x> <y>`, reading coordinates from the latest screenshot. `shot` after each tap.
   7. **Caption.** `input text` breaks on `#`, `%`, quotes and non-ASCII, and spaces must be sent as `%s` (the script does this). The phone keyboard also autocompletes hashtags and **autocorrects brand names**. Options, safest first:
      - Type plain text with `type`, then add hashtags and brand names by hand on the phone.
      - If the user has installed the ADBKeyBoard IME on their phone: `type-b64 "<full caption>"`, then `adb shell ime reset` to restore the normal keyboard.
      Then `shot caption` and **read every word on the screenshot**: names, capitals, hashtags (≤ 5), credit line.
   8. **Stop.** Show the user the final screenshot (cover, caption, settings) and ask: "Post this now?" Only after a clear yes for this post, tap Share. `shot posted`.
4. **Post-publish check:** open the post, check caption, cover, sound, that hashtags are links, and that the link works. Copy the post URL into the posting log.
5. **Log** `posting_log.csv`: `date_time_tz,platform,account,post_url,file,caption_ref,method,approved_by_user_at`.
6. **First hour** (expert): pin a comment if planned, reply to early comments, then hand the URL to `social-announcement-messages` if the user wants to tell people.

## Quality bar
- [ ] Explicit user approval recorded for this specific post, after they saw the final screen.
- [ ] The account name on screen was checked before posting.
- [ ] File matches the platform spec (resolution, aspect ratio, codec) per ffprobe.
- [ ] Caption on the final screenshot matches the approved copy word for word; brand names exact.
- [ ] Instagram hashtags ≤ 5; music credit present where needed.
- [ ] Screenshot exists for every ADB step (`shots/NN_*.png`).
- [ ] Scheduled times carry a time zone.
- [ ] Post URL logged; post-publish check done.
- [ ] Phone keyboard restored (`ime reset`) if ADBKeyBoard was used.

## Common mistakes
- **`input text` drops `#`** and other symbols, so hashtags silently vanish. Never send them through `input text`; check the screenshot.
- **Autocorrect rewrites brand names** (and capitalisation) while "typing". Read the caption on the screenshot, not in your head.
- **Autocomplete swallows hashtags**: suggestions replace the tag after a space. Type hashtags by hand or via ADBKeyBoard.
- **Tapping blind.** UI positions change between app versions and phones. Coordinates come from the latest screenshot only.
- **Collection URI instead of item URI.** `content://media/external/video/media` without `/<id>` shares nothing.
- **Posting to the wrong account** on a phone with several. Check the avatar/name on the final screen.
- **Treating earlier approval as approval now.** Ask again for each post.
- **Wrong time zone in the scheduler.** The post goes out at night.
- **Re-uploading after a typo** loses early reach and comments; editing the caption is usually possible, re-uploading is not needed.

## Verify before done
1. Show the screenshot list: `ls shots/` and open the last two (final screen before Share, and the published post).
2. Show the ffprobe line for the posted file.
3. Show the posting log row with the URL.
4. Confirm aloud that the user's approval came before the Share tap, quoting their message time.

## Handover
- The live post URL(s).
- `posting_log.csv` row(s).
- `shots/` folder for ADB runs.
- Notes for the analytics report (posting time, method).

## Examples
1. "Post the reel to Instagram from my phone over ADB, caption is in copy_0105.md." → pre-flight, push/scan/share, screenshots, caption check, stop and ask, post on yes, URL logged.
2. "Schedule the YouTube film for Friday 6 pm and the Instagram cut for Saturday." → YouTube Studio Private → Schedule with time zone; Instagram app scheduling; checklist and log.
3. "Just give me everything I need to post it myself." → quick level: file, caption file, cover, checklist.
4. "Hashtags keep disappearing when you type them." → explain `input text` and autocomplete, switch to hand-typed tags or ADBKeyBoard, verify on screenshot.

## References
- `references/adb-posting.md`: ADB commands, escaping rules, ADBKeyBoard setup, troubleshooting. Read before any ADB run.
- `references/sources.md`: sources.
- `scripts/adb_post.sh`: dry-run-by-default ADB helper; it has no publish command.
