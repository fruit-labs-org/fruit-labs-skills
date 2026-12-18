# Writing and timing a TTS script

## Timing maths
- Calm brand narration: 130–150 wpm (2.2–2.5 words/s). Explainer: 150–170 wpm. Ads that must feel calm: ≤ 150.
- Words allowed in a shot ≈ (shot seconds − 1.0) × 2.4.
- 30 s spot ≈ 60–70 words; 60 s ≈ 130–140; 90 s ≈ 200.
- Leave silent: the first 1–2 s, the drop/hero moment, and the end card's last 2 s (let music land).

## Timing plan template
| line | text | shot | in (s) | max dur (s) | words |
|---|---|---|---|---|---|
| L1 | Built for the night. | S02 | 8.5 | 3.0 | 4 |

## Writing for the ear
- One idea per sentence; 6–14 words.
- Spell out symbols and units: "IP sixty-eight", "five thousand milliamp-hours", "up to seven days".
- Brand names: phonetic spelling if misread (e.g. "<brand>" → "BRAN-dee"), confirmed with the client.
- Use punctuation for pauses: comma (short), full stop (medium), paragraph break (long). Avoid ellipses and dashes; engines treat them inconsistently.
- No parentheses, slashes, emoji, or ALL CAPS (some engines spell caps).

## Simple elegant tone (senior-reviewer note)
- Fewer words, more air. Let pictures speak; VO only names what the image can't.
- Present tense, second person sparingly, no hype stacks ("incredible, amazing, revolutionary").

## Transcription check
```bash
# normalise both texts to one lowercase word per line, then diff
norm() { tr '[:upper:]' '[:lower:]' < "$1" | tr -cs "a-z0-9'" '\n'; }
diff <(norm script.txt) <(norm transcript.txt)
```
Empty diff = match. Numbers may transcribe as digits; compare by ear when only those differ.

## Splitting a take into lines
`ffmpeg -i take1.wav -af silencedetect=noise=-40dB:d=0.25 -f null -` lists gaps; cut in the middle of each gap with `atrim`, keep 50 ms of room before each line.
