---
name: ai-voiceover
description: Produces an AI voiceover for a film, ad, explainer, reel or tutorial with a text-to-speech service (for example ElevenLabs), spending as few credits as possible. Writes a script timed to the edit, picks one clear voice without auditions, generates the full script in one take, verifies it by transcription, cuts it into lines on the timeline, and mixes it over ducked music. Use when the user asks for a voiceover, VO, narration, AI voice, text to speech for a video, "read this script", "add a narrator", or wants to save TTS credits.
license: MIT
metadata:
  author: Fruit Labs
  domain: motion-and-audio
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# AI voiceover

You get a natural voiceover that fits the edit, made with one voice and one full-script generation, so it costs the fewest credits and sounds consistent from first line to last. The method was used on real product films and explainers: the script is timed against the cut before any generation, the take is checked by transcribing it back, and lines are placed on the timeline by cutting the single take, not by regenerating lines.

## Intake

1. **Script ready, or should it be written?** Default: write it from the brief and the shot list, then get approval before generating.
2. **Voice:** gender, age, accent, tone. Default: one clear, warm female voice with a neutral accent, calm pace (the proven default).
3. **Language(s):** Default: the language of the audience; one language per take.
4. **Length target:** Default: fit the edit. Speech runs about 140–160 words per minute for calm narration.
5. **Service and model:** Default: the user's existing TTS account; a long-form, stable model (see references/tts-models.md). Ask before using a paid account.
6. **Pronunciations:** brand and product names, acronyms, numbers. Default: write them phonetically in the script and confirm.

## Output levels

- **quick:** one generated take of an approved script, trimmed, loudness-normalised.
- **standard (default):** quick plus timing plan, transcription check, lines cut and placed at timecodes, music ducked under the voice, final mix.
- **detailed:** standard plus pronunciation sheet, subtitle file from the transcript, alt pacing notes.
- **expert:** detailed plus multilingual versions (one take per language), per-language timing re-fit, and stems.
- **Audience:** `beginner` gets an explanation of pacing and ducking; `pro` gets files and settings; `client-ready` adds the approved script PDF and a credit/usage note.

## Workflow

1. **Time the script before generating.** Count words per shot: allowed words ≈ shot seconds × 2.4 (≈145 wpm), minus 0.5 s breathing room each side of a cut. Cut words, not speed. Leave the drop / hero moment without speech.
2. **Write for the ear.** Short sentences, one idea each, numbers spelled the way they're said ("one hundred plus sports modes"), no parentheses or symbols. Add a full stop or comma where you want a pause; a new paragraph for a longer pause.
3. **Approve the script** with the user. Every regeneration spends credits; text fixes are free now and paid later.
4. **Pick one voice, no auditions.** Choose from the service's voice list by description (clear, warm, neutral). Don't generate samples of 5 voices. Record the voice ID and settings in `vo/settings.md`.
5. **Check credits** (account usage endpoint/tool) and the model's per-request character limit. If the script fits in one request, generate it **once, in full**. Only split at paragraph boundaries if it exceeds the limit, and keep identical settings.
6. **Generate** to `vo/take1.wav` (or the highest-quality format the plan allows; 44.1/48 kHz). Never fire a second request to "retry" while the first is still running.
7. **Verify by transcription.** Transcribe the take (Whisper or the service's speech-to-text) and diff against the script: `diff <(tr -s ' ' '\n' < script.txt) <(tr -s ' ' '\n' < transcript.txt)`. Listen to every brand name and number.
8. **Fix only what's wrong.** For one bad word, regenerate just that sentence with the same voice and settings and splice it in on a breath. Don't regenerate the whole script.
9. **Cut and place.** Split the take at sentence gaps (`silencedetect=noise=-40dB:d=0.25`), place each line at its timecode from the timing plan. Crossfade 10 ms.
10. **Clean and level.** High-pass 80 Hz, light de-ess, normalise the VO stem around −16 to −18 LUFS before mixing.
11. **Mix** with music ducked −6 dB under the voice (film-music-sfx's `sfx_mix.py --vo vo.wav` does this), or `sidechaincompress`. Master to the platform target (−14 LUFS for web).

## Quality bar

- [ ] One voice across the whole piece; voice ID and settings recorded.
- [ ] Generations used: 1 full take (+ at most a few sentence fixes); count reported.
- [ ] Transcript matches the approved script word for word (diff shown).
- [ ] Brand/product names and numbers pronounced correctly (listened).
- [ ] Speech never covers the hero moment or the drop; ≥ 0.5 s gap before cuts.
- [ ] Music at least 6 dB under the voice while it speaks.
- [ ] Final mix −14 LUFS ±0.5 (web) with true peak ≤ −1 dBTP.
- [ ] Synthetic voice disclosed where the platform or law requires; no cloning of a real person's voice without their documented consent.

## Common mistakes

- **Auditioning many voices.** Burns credits and time. Pick from descriptions; one take.
- **Generating line by line.** Each line gets a slightly different tone and level; it sounds stitched. Generate the full script and cut.
- **Retrying a slow request.** Starts a second paid generation. Wait for the first.
- **Script too long for the edit.** Speeding up TTS sounds rushed. Cut words before generating.
- **Symbols and abbreviations.** "IP68", "5G", "%", "x" get read oddly. Write them as spoken.
- **Music too loud under the voice.** The proven reviewer note: keep music soft and under.
- **Skipping the transcript check.** A dropped "not" changes meaning; you won't hear it after the 10th listen.

## Verify before done

1. Show the generation count and credits used (from the usage tool) before vs after.
2. Show the transcript diff (empty or explained).
3. Measure the final mix: `ffmpeg -nostats -i final.wav -af ebur128=peak=true -f null -`.
4. Watch the cut with the VO; list each line's in-time and confirm it fits its shot.

## Handover

- `vo/take1.wav` (raw), `vo/vo_clean.wav` (stem), `final_mix.wav`.
- `script_approved.txt`, `transcript.txt`, `vo/settings.md` (service, model, voice ID, settings, generation count).
- Optional `captions.srt` made from the transcript (see subtitles-translation).

## Examples

1. "Add a female voiceover to my 60 s product film with this script." → timed script check, one take, transcript diff, VO placed and ducked, −14 LUFS mix.
2. "Write and voice a 90 s explainer narration for this shot list." → script at ~145 wpm per shot, approval, one generation, placed lines.
3. "We're low on credits, make the narration in one go." → credit check, single full-script generation, sentence-level fix only if needed.
4. "Make Hindi and English versions of the VO." → one take per language with the same voice, re-timed to the edit.

## References

- `references/tts-models.md`: current model choices, limits and settings. Read before picking a model.
- `references/script-writing.md`: writing for TTS, timing maths, pronunciation tricks.
- `references/sources.md`: URLs.
- Related skill: `elevenlabs-text-to-speech` (in the voice-ai-elevenlabs domain) for API details.
