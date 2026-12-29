---
name: motion-cartoon-reel
description: Makes a code-drawn 2D cartoon reel or ad (9:16, 4K) with a spoken script, synthetic voice, lip sync, captions, music and effects, rendered frame by frame on a normal computer. Use when the user asks for a "cartoon reel", "animated ad", "2D explainer short", "talking character video", "cartoon in my language", or wants an offer or event turned into a short funny story, including in a code-mixed spoken language such as Tamil-English.
license: MIT
metadata:
  author: Fruit Labs
  domain: motion-and-audio
  level: proven
  version: 1.0.0
  last_verified: 2026-12-29
---

# Code-drawn cartoon reel

You get a finished vertical cartoon with one small story, spoken dialogue, lip-synced characters, captions, a cover and a post caption. Characters are SVG drawn by code, and every frame is a pure function of time, so any moment can be re-rendered exactly and changes are cheap.

## Intake
1. **Purpose:** advertise something or entertain? Default: ad, about 30 s. Entertainment: about 60 s, ends with a question, sells nothing.
2. **Facts:** exact offer, limits, date, place, one action. No default: never invent these.
3. **Language:** default: the audience's everyday spoken mix (code-mixed, for example Tamil-English), never formal written language.
4. **Approval:** see the script first? Default: yes, unless the user says "build".
5. **Likeness and music:** real people's faces, voices or songs? Default: none without written permission.

## Output levels
- **quick:** script and storyboard stills only.
- **standard (default):** finished 9:16 video, cover and caption.
- **detailed:** standard + SRT, second hook variant, source and licence list.
- **expert:** a series on a reusable kit (characters, poses, scene helpers, mix script) with a written guide.
- **Audience:** `beginner` = explain each step; `pro` = files and commands; `client-ready` = preview plus plain-words summary of what is claimed.

## Workflow
1. **Facts first.** Read or transcribe the brief, open any link, note the offer exactly. Look only: never buy, submit or sign up. If a brand or link is unclear or a test page, leave it out of the film and say so.
2. **Script.** One story with one joke that *is* the offer. About 30 s = about 8 short lines and 4 picture beats. The first second shows the problem with a 2–4 word hook; the last beat pays off an early joke; then a closing card: name, offer, date, place, one action. New characters, place and colours for every film.
3. **Project.** One folder per film: `story.json` (lines, speaker, step name, display text, and a `say` spelling), `scene.js`, `raw/`, `out/`. Keep shared drawing and mixing code in a `kit/` folder.
4. **Voice.** Pick a text-to-speech engine whose licence allows the use and whose voices handle your language mix (one open example: Maya 2, Apache-2.0, needs an NVIDIA GPU in its reference engine). Record two takes per line. Transcribe each take and compare it with the script; where a word is wrong, change the `say` spelling, delete the bad take and record again. Listen to names and numbers yourself.
5. **Timing.** From the chosen takes, compute line start and end times, captions and mouth shapes (from audio loudness or word timings). Tie every action to a step name, such as `at('L03', 0.2)`, never to typed seconds, so a re-recorded line cannot break sync.
6. **Animate.** `scene.js` exposes `render(t)` that sets the whole SVG for time `t`. No timers, no random values without a fixed seed, no CSS animations.
7. **Look.** Save stills at chosen times, look at them, fix. At least three rounds.
8. **Sound.** Add music and effects with licences that allow this use. Each effect once, matched to a visible action. Music and effects stay under the voice.
9. **Render.** Capture frame by frame with a headless browser (for example Playwright screenshots), then encode:
   ```bash
   ffmpeg -framerate 30 -i out/f_%05d.png -i out/mix.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart video.mp4
   ```
10. **Check the finished file** (see Verify), then deliver `video.mp4`, `cover.jpg`, `caption.txt` (at most 5 hashtags). Post only when asked.

## Quality bar
- [ ] Every claim on screen or in speech matches the facts given.
- [ ] Problem and hook visible within the first second.
- [ ] No text, arm or prop over a face.
- [ ] All text inside the platform safe zone. On a 1080x1920 canvas: y 270–1250 is safe for Reels ads; check overlays in the app if you go lower.
- [ ] Every spoken word is audible in the final mix.
- [ ] Clean transition from the last line to the closing card.
- [ ] Cover is plain: one large face or object, readable as a thumbnail.
- [ ] Voice, music and effect licences recorded.

## Common mistakes
- **Characters too big.** A full figure fills the frame and hair is cut off. Fix: set a standard scale and check bust shots with the largest hairstyle.
- **Arms or props over faces.** Fix: give raised arms a bend-direction setting and check every pose in stills.
- **Typed timestamps.** One new take and everything drifts. Fix: step names.
- **Ambience hiding a name.** A rain bed a few dB too loud buried the key word; lowering it by about 10 dB fixed it. Fix: transcribe the final mix.
- **Trusting the voice.** It misreads brand names and code-mixed words. Fix: separate `say` spelling.
- **Reusing effect history across clients.** A "used once" list carried over blocks the best-fitting sounds. Fix: reset it per client, keep it per series.
- **Clutter.** Floating cards, chimes and button clicks cheapen it. Fix: leave them out.
- **Renderer breaks after a browser update.** Fix: use the Playwright-managed headless browser, not the system one.

## Verify before done
- Extract and look at one frame per second: `ffmpeg -i video.mp4 -vf fps=1 check_%03d.png`.
- Transcribe the sound of the finished video and compare with the script; a missing word means music or an effect covers it.
- `ffprobe video.mp4`: size, 9:16, frame rate, duration, audio present.
- Read the closing card against the facts, character by character.

## Handover
- `video.mp4`, `cover.jpg`, `caption.txt`, the script, licence list, and anything left out as unverified.

## Examples
- "Make a 30-second cartoon reel for our weekend offer." → script for approval, then a 9:16 video with a closing card, cover and caption.
- "Tamil-English cartoon about why views are not leads." → code-mixed script, two characters, synthetic voice checked by transcription.
- "Make three more in the same series." → shared kit reused, new cast, place and colours for each.

## References
- `references/sources.md`: official docs and licences; read before choosing voice, music or renderer.
- Related: `ai-voiceover`, `film-music-sfx`, `motion-2d-explainer`.
