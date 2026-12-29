---
name: social-release-everywhere
description: Releases one finished video on YouTube, Instagram, LinkedIn and WhatsApp in a fixed order with a tracker, pre-checks and approval gates, so nothing is posted twice, to the wrong account or to people who did not expect it. Use when the user asks to "post this everywhere", "release the film", "publish on all platforms", "share the new video on WhatsApp and LinkedIn", or wants a launch checklist for a video.
license: MIT
metadata:
  author: Fruit Labs
  domain: social-media-manager
  level: proven
  version: 1.0.0
  last_verified: 2026-12-29
---

# Release one video everywhere

You get one video live on each chosen platform, with correct files and texts, a tracker showing what is done, and a report with links. Nothing is posted without the user's explicit request.

## Intake
1. **Which platforms and accounts?** No default: confirm the exact account for each.
2. **One name** for the video everywhere, and its title.
3. **Brand or fan work?** If it uses a brand without commission, default: add an "independent fan-made" line.
4. **AI and paid-promotion disclosures:** the user decides; never skip or guess them.
5. **WhatsApp audience:** default: channel only. Individuals only from a list the user approved.

## Output levels
- **quick:** pre-check and texts only.
- **standard (default):** pre-check, post in order, tracker, report.
- **detailed:** standard + captions file upload, per-platform texts, recipient record.
- **expert:** several videos, uploads batched and a schedule spread over days.
- **Audience:** `beginner` = the user taps, the agent guides; `pro` = checklist; `client-ready` = link report.

## Workflow
1. **Tracker first.** Read it before doing anything; mark each step straight after it succeeds.
   ```json
   {"my-video": {"youtube": {"done": false, "url": ""}, "instagram": {"done": false}, "linkedin": {"done": false}, "whatsapp_channel": {"done": false}, "people": []}}
   ```
2. **Pre-check.** Final video, cover per aspect ratio (16:9 and 9:16), `.srt` if someone speaks, texts per platform, and music licensed in the publisher's own name. Stop if anything is missing.
3. **YouTube first** (the other posts need the link). Upload as **Private**, check the channel name on the upload screen, set title, description, tags, language, thumbnail (custom thumbnails need a verified account) and captions. Wait for HD/4K processing and check claims and notices. Then set Public and confirm the change saved. Open the link in a signed-out window. An oEmbed request returning 200 shows it is not private, but does not tell Public from Unlisted.
4. **Instagram.** Upload the vertical file with its own cover, at most 5 hashtags, cross-posting toggles as agreed. Check the account name and the cover before Share. If the result is unclear, open the profile and look; never press Share again blindly.
5. **LinkedIn.** Post text and link **by hand**, or through an approved tool using the official API: LinkedIn prohibits bots and extensions that automate posting. Check text, link and preview card before Post.
6. **WhatsApp.** Channel post first. Then individuals who expect these updates, only if requested: forward in small groups (the app limits forwarding to 5 chats at once), or use a broadcast list, which reaches only people who saved your number. Record each recipient. Spread several videos over days. Do not script bulk messages. Honour a stop request at once and permanently.
7. **Finish.** Tracker complete, temporary copies removed from devices, report with links and open items.

## Quality bar
- [ ] Every post on the intended account, confirmed by looking.
- [ ] One name, correct link, correct cover everywhere.
- [ ] YouTube public with no unresolved claim or warning.
- [ ] No prices or private details in public text unless the user supplied them for publication.
- [ ] Every messaged person is on the approved list; stop requests excluded.
- [ ] Tracker matches reality.

## Common mistakes
- **Posting twice** after a timeout or a second agent. Fix: tracker, one operator at a time, check the profile.
- **Wrong account** because an app remembered another one. Fix: read the account name right before publishing.
- **Wrong cover** picked as "newest picture". Fix: keep one cover on the device at a time.
- **Notification covering a button or text.** Fix: re-read the last words of the caption before Share.
- **Visibility not saved.** Buttons can move after choosing Public. Fix: look again, then re-open and confirm.
- **Replacing a video.** A YouTube video file cannot be swapped by re-uploading: a new upload has a new link. Fix: publish the new one, update other posts, then delete the old one only after the user agrees.
- **Daily upload limits** stop a batch. Fix: most important video first.
- **LinkedIn preview wrong.** Fix: verify before posting; reposting is cleaner than leaving it.

## Verify before done
- Open each public URL and compare title, cover and text with the plan.
- Compare the recipient record with the approved list.
- Print the tracker and report: platform, link, status, left to do.

## Handover
- Bulleted list of links and statuses, the updated tracker, and any disclosure or approval still waiting on the user.

## Examples
- "Post my new film everywhere." → pre-check, confirmation of accounts, ordered release, link report.
- "Share last week's video with my close contacts on WhatsApp." → approved list checked against the record, small batches, record updated.
- "Release these four videos." → uploads batched, posts spread over days, one tracker.

## References
- `references/sources.md`: official limits and rules; re-check them before a release.
- Related: `social-posting-workflow`, `social-captions-hashtags`, `social-announcement-messages`.
