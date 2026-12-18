---
name: podcast-audio-edit
description: Edits and masters podcast and spoken-word audio. Cleans noise, hum and clicks, cuts filler and long pauses, balances hosts and guests, compresses and de-esses, adds intro/outro music under the voice, and masters to -16 LUFS (Apple Podcasts) or -14 LUFS (streaming/video) with true peak at or below -1 dBTP, then encodes MP3/AAC. Use when the user asks to edit a podcast, clean up audio, remove background noise, "make my voice sound better", fix levels between speakers, normalise loudness, LUFS, or prepare an episode for Apple Podcasts, Spotify or YouTube.
license: MIT
metadata:
  author: Fruit Labs
  domain: motion-and-audio
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Podcast audio edit

You get a clean, even, broadcast-ready episode: noise and hum reduced without artefacts, speakers balanced, filler trimmed with care, music beds under the voice, and a master that measures −16 LUFS ±1 with true peak ≤ −1 dBTP (Apple Podcasts' published spec), or −14 LUFS for streaming/video. Every number is measured with ffmpeg's EBU R128 meter and shown, not assumed.

## Intake

1. **Sources:** one mixed file or separate tracks per speaker? Default: ask for separate tracks; they allow per-speaker noise reduction and leveling.
2. **Edit depth:** clean-up only, light edit (ums, false starts, long pauses), or story edit (reorder, cut sections)? Default: light edit.
3. **Platform:** Default: −16 LUFS master for podcast apps; a −14 LUFS copy only if it also goes to YouTube.
4. **Music:** intro/outro/stingers? Default: licensed intro under the cold open, ducked 12–15 dB under speech.
5. **Format:** Default: master WAV 24-bit 48 kHz stereo; delivery MP3 128 kbps stereo (or 96 kbps mono-in-stereo), or AAC in MP4 for RSS.
6. **Keep or cut cross-talk / laughter?** Default: keep natural reactions; cut only if they mask words.

## Output levels

- **quick:** noise reduction + loudness master + MP3. No content edits.
- **standard (default):** quick plus filler/pause trimming, per-speaker leveling, EQ, compression, de-essing, intro/outro music, chapter timestamps.
- **detailed:** standard plus a cut list with timestamps for review, show-notes draft, clip suggestions (3 x 30–60 s).
- **expert:** detailed plus story edit, multitrack bleed/crosstalk cleanup, a −14 LUFS video version, loudness metadata, and an edit decision list.
- **Audience:** `beginner` gets the why of each step; `pro` gets the chain and numbers; `client-ready` gets the episode, notes and a one-page change log.

## Workflow

1. **Inspect.** `ffprobe -hide_banner in.wav`; measure: `ffmpeg -nostats -i in.wav -af ebur128=peak=true -f null -`. Listen to 30 s of room tone, the loudest laugh, and the quietest speaker. Note hum (50/60 Hz), hiss, clipping.
2. **Work copy.** Never edit originals. Convert each track: `ffmpeg -i in.wav -ar 48000 -c:a pcm_s24le work/host.wav`.
3. **Clean (per track, in this order):**
   - High-pass: `highpass=f=80` (male) / `f=100` (female/light voices).
   - Hum: `bandreject=f=50:width_type=h:w=4` plus harmonics, only if present (60 Hz in the Americas).
   - Broadband noise: `afftdn=nr=12:nf=-50:tn=1` (start mild; raise `nr` in 3 dB steps; stop when the voice turns watery). Or sample the noise from silence: `asendcmd` / `sample_noise` options (see references/chain.md).
   - Clicks/plosives: `adeclick`; low-cut handles most plosives.
4. **Edit.** Find long pauses: `ffmpeg -i host.wav -af silencedetect=noise=-40dB:d=1.2 -f null -`. Shorten pauses > 1.2 s to ~0.6 s; cut "um/uh" only where the cut is inaudible (on a breath or consonant). With a transcript (Whisper or similar), mark cuts by word timestamps. Crossfade every cut 10–20 ms.
5. **Tone and dynamics.** Gentle presence boost (`equalizer=f=3000:t=q:w=1:g=2`), mud cut (`equalizer=f=300:t=q:w=1:g=-2`), de-ess (`deesser`), compress `acompressor=threshold=-20dB:ratio=3:attack=10:release=150:makeup=2`. Level speakers to within ±1 LU of each other (measure each with ebur128).
6. **Music.** Place intro/outro; duck the music under speech (`sidechaincompress` with the voice as key, or manual −12 to −15 dB under speech). Fade music in 1 s, out 2–3 s.
7. **Master:** `scripts/loudnorm_2pass.sh mix.wav master.wav -16 -1` (−14 for streaming/video). It measures, applies loudnorm with the measured values (linear when possible), and verifies; it prints PASS or WARN.
8. **Encode from the master:** MP3 `ffmpeg -i master.wav -c:a libmp3lame -b:a 128k -ar 44100 episode.mp3`; AAC `ffmpeg -i master.wav -c:a aac -b:a 128k episode.m4a`. Re-measure the encoded file (true peak can rise slightly after encoding).
9. **Metadata:** title, episode number, artwork (check the host's current artwork spec), chapters if the host supports them.

## Quality bar

- [ ] Integrated loudness −16 LUFS ±1 (Apple) or −14 ±1 (streaming/video), measured per ITU-R BS.1770 (ebur128).
- [ ] True peak ≤ −1 dBTP on the master and on the encoded file.
- [ ] Speakers within ±1 LU of each other.
- [ ] Noise floor in pauses below about −60 dBFS without audible "underwater" artefacts.
- [ ] No cut audibly clips a word; every cut crossfaded.
- [ ] Music ≥ 12 dB under speech when both play.
- [ ] Delivery format matches Apple specs (stereo WAV/FLAC/MP3 for upload, MP3/AAC for RSS at recommended bitrates).
- [ ] Originals untouched; edits reproducible from the command log.

## Common mistakes

- **Over-denoising.** Pushing `afftdn` to 25+ dB makes voices metallic. Clean less; a little room tone sounds natural.
- **Normalising peaks instead of loudness.** Peak-normalised episodes vary by 6+ LU. Use LUFS.
- **One-pass loudnorm.** Single-pass dynamic mode pumps. Use two passes with measured values.
- **Spiky input misses the target.** Loud clicks or laughs limit how far loudnorm can raise the level; the script prints WARN. Fix: compress and limit the peaks first (`acompressor`, then `alimiter`), then rerun.
- **Normalise after encoding.** Encoding can push peaks over; normalise the WAV, then encode, then re-measure.
- **Mono file to Apple Connect.** Single-channel WAV/FLAC is rejected; duplicate to stereo (the script writes stereo).
- **Cutting every breath.** Breathless speech sounds robotic. Reduce loud breaths 6–10 dB instead.

## Verify before done

1. Show the script output (`MEASURED`, `RESULT`, `PASS`).
2. Measure the encoded MP3/AAC with ebur128 and show I and true peak.
3. Listen and report on: the first 30 s, one edit point, the loudest moment, the music-under-voice section.
4. Compare total duration before/after and list major cuts with timestamps.

## Handover

- `episode.mp3` / `episode.m4a`, `master.wav` (24-bit 48 kHz), optional `episode_-14LUFS.wav` for video.
- Cut list / change log with timestamps, chapter markers, show-notes draft.
- The command log (`chain.txt`) so the episode can be rebuilt.

## Examples

1. "Clean up this Zoom podcast recording, there's a fan in the background." → per-track high-pass and afftdn, leveling, −16 LUFS master, MP3.
2. "Make all my episodes the same volume for Apple and Spotify." → batch loudnorm to −16 LUFS / −1 dBTP with the measured report per file.
3. "Edit out the ums and long pauses, add my intro music." → silence/filler cut list, crossfaded edits, ducked intro, master and MP3.
4. "I need a YouTube version of the episode audio." → −14 LUFS copy from the same master, verified.

## References

- `references/chain.md`: the full ffmpeg filter chain with tuned values and when to change each.
- `references/specs.md`: platform loudness and format specs.
- `references/sources.md`: URLs.
- `scripts/loudnorm_2pass.sh`: measured two-pass normaliser with verification (tested).
