---
name: video-monthly-reel-pack
description: Runs the production workflow for a recurring monthly pack of short videos (for example 8–20 reels/shorts a month) for a brand or creator: planning sheet, shoot or source list, templated edit, batch captions, review rounds, versioned exports, naming and handover to the social team. Use when the user asks for a "monthly reel package", "content retainer", "batch of reels", "30 shorts a month", "reel production pipeline", "templated reels", or wants to set up a repeatable editing workflow for a client or team.
license: MIT
metadata:
  author: Fruit Labs
  domain: video-editor
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Monthly reel pack production

You get a repeatable pipeline that delivers a fixed number of on-brand vertical videos every month, on time, with one consistent template, two review rounds and a clean handover. The look stays simple and elegant: a single caption style, few transitions, soft music, titles in a thin font.

## Intake
1. **Count and cadence:** how many per month and delivered when? Default: 12 reels, delivered in 2 batches (days 1 and 15).
2. **Inputs:** who supplies footage (client shoots, our shoot, stock, screen recordings, AI b-roll)? Default: client uploads raw footage to a shared folder by a fixed date.
3. **Template:** existing brand kit (fonts, colours, logo, caption style)? Default: build one template in week 1 and lock it.
4. **Mix of formats:** default 50 % talking head/tips, 25 % product/b-roll montage, 25 % behind the scenes or testimonials.
5. **Approvals:** who approves and how fast? Default: one approver, 48-hour turnaround, max two rounds per batch.
6. **Posting:** do we post or only deliver? Default: deliver files + captions to the social team (posting is a separate, user-approved step: `social-posting-workflow`).

## Output levels
- **quick:** a one-page monthly plan and folder template.
- **standard (default):** plan sheet, locked edit template, batch production, review tracker, exports with captions, monthly handover.
- **detailed:** standard + hook A/B variants, SRT per reel, cover frames, a short performance recap feeding next month.
- **expert:** detailed + automation (scripted exports, transcript-driven rough cuts via `premiere-mcp-editing`), capacity planning, SLA tracking.
- **Audience:** `beginner` = step-by-step checklists; `pro` = the tracker + templates; `client-ready` = calendar view, preview links and caption sheet.

## Workflow
1. **Month plan (by day −7).** Sheet columns: `id | working title | format | hook | key message | source footage | music | caption draft | status | due | approved | export file`. Pull topics from the content calendar (`social-content-calendar`).
2. **Folder template** (copy per month):
   ```
   YYYY-MM_<client>/
     00_plan/   plan.csv  brief.md
     01_footage/  02_audio/  03_graphics/  04_project/
     05_review/  v1/ v2/
     06_final/   <id>_<slug>_1080x1920.mp4  <id>_<slug>.srt  <id>_cover.png
     07_copy/    captions.md
   ```
3. **Template (once, then locked).** 1080x1920 sequence preset, caption style (2–4 words/cue), title style (thin font, right side or upper-middle), safe-zone guide layer (top 14 %, bottom 35 %, 6 % sides), music bed list, loudness preset (≈ −14 LUFS). In Premiere: a template project + Essential Graphics/.mogrt captions; in Resolve: a timeline template + Text+ presets.
4. **Ingest day.** Check footage arrived and is usable (focus, framing, audio). Transcode VFR phone clips to constant frame rate. Flag reshoots within 24 h.
5. **Batch edit in passes, not reel by reel:** (a) select + rough cut all, (b) captions all (auto, then proofread), (c) music + mix all, (d) covers all. Batching keeps the style consistent and is much faster.
6. **Review v1.** Export 720p previews with burnt-in id + version; one link per batch; notes collected in the tracker as `id | timecode | note`.
7. **Revise → v2 → approval.** Apply notes; anything outside the brief is logged as a change request for next month.
8. **Final export.** 1080x1920 H.264, AAC 48 kHz, `+faststart`; file names `<id>_<slug>_1080x1920.mp4`; SRT and cover per reel; captions in `07_copy/captions.md`.
9. **Handover + recap.** Delivery note with the list, a 3-line "what worked last month" from analytics (`social-analytics-report`), next month's dates.
10. **Archive.** Keep project + finals; move raw footage to cold storage after 60 days (confirm with the client; never delete without asking).

## Quality bar
- [ ] Count delivered = count agreed, on the agreed dates.
- [ ] Every reel uses the locked template (fonts, caption style, colours, loudness).
- [ ] Each reel: hook ≤ 2 s, captions proofread, text inside the safe zone, 1080x1920, ≈ −14 LUFS, ≤ −1 dBTP.
- [ ] File names follow the pattern; every reel has SRT + cover + caption text.
- [ ] Review notes all marked done or moved to change requests.
- [ ] Music licences valid for the account type and platform.

## Common mistakes
- **Late footage kills the month.** Fix: footage deadline in the plan, a 24-hour usability check, a backup topic list (stock/screen recordings).
- **Unlimited revisions.** Fix: two rounds per batch in the agreement; extra = change request.
- **Template drift** (each editor tweaks fonts). Fix: lock the template file; changes only at month start.
- **Reel-by-reel editing.** Slow and inconsistent. Fix: pass-based batching.
- **Version chaos.** Fix: `05_review/v1`, `v2`, burnt-in id/version, finals only in `06_final`.
- **Trending audio on a business account** that isn't licensed for it. Fix: use the platform's commercial library or licensed tracks.

## Verify before done
- Tracker: all rows "approved", file paths filled.
- Script check: `for f in 06_final/*.mp4; do ffprobe -v error -select_streams v:0 -show_entries stream=width,height:format=duration -of csv=p=0 "$f"; done` — all 1080,1920.
- Loudness of each final (`ebur128`) within ±1 LU of the target.
- Open 3 random finals on a phone with sound off.

## Handover
- `06_final/` (videos, SRTs, covers), `07_copy/captions.md`, the tracker export, delivery note, next month's dates and open change requests.

## Examples
- "Set up a monthly pipeline for 12 reels for a café client." → plan sheet, folder template, locked caption/title template, review flow, first batch schedule.
- "Here are 40 clips from this month's shoot; make 10 reels in our template." → batched rough cuts, proofread captions, mixes, covers, v1 review link.
- "We keep missing deadlines on our reel retainer — fix the process." → footage deadline, pass-based batching, two-round review rule, tracker.

## References
- `references/tracker-and-agreement.md`: tracker CSV header, delivery note template, scope/revision wording; read at steps 1, 6–9.
- `references/sources.md`: sources.
- Related: `video-reels-shorts`, `premiere-mcp-editing`, `social-content-calendar`, `social-posting-workflow`.
