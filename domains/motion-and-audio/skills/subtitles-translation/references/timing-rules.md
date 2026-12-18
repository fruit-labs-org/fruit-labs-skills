# Timing and segmentation rules

Primary source: Netflix Timed Text Style Guide (General Requirements, English USA, Subtitle Timing Guidelines). Checked 2026-12-18.

## Limits
| Rule | Value |
|---|---|
| Characters per line | 42 (Latin scripts) |
| Lines per subtitle | 2; one line unless > 42 chars |
| Reading speed | 20 CPS adult, 17 CPS children (English) |
| Minimum duration | 5/6 s (20 frames at 24 fps) |
| Maximum duration | 7 s |
| Minimum gap | 2 frames at any frame rate |

Other common specs: many broadcast/education guides use 37 characters per line; BBC-style reading rates are often quoted as 160–180 words per minute (secondary sources). Social burned-in captions: 1–2 short lines, 20–32 characters per line read better on phones.

## Timing to audio
- In-time: first frame of audio (±1–2 frames).
- Out-time: at least 0.5 s after the end of speech when no subtitle follows.

## Gaps and chaining (24 fps figures; scale "half a second" to your fps: 12 f @24, 15 f @30, 30 f @60)
- Gaps of 3–11 frames: close to 2 frames.
- Allowed gaps: exactly 2 frames, or ≥ 0.5 s.
- Close a < 0.5 s gap by extending the previous out-time to 2 frames before the next in-time, unless it already runs 0.5 s past its audio (then re-segment or open to ≥ 0.5 s).

## Shot changes
- Dialogue starting on the cut or up to 0.5 s after: in-time on the cut.
- Out-time within 0.5 s before a cut: extend to 2 frames before the cut.
- Dialogue ending before a cut with nothing following: out-time 2 frames before the cut.
- Last resort: out-time 12 frames after the cut if it doesn't linger.
- Subtitle crossing a cut: in-time ≥ 0.5 s before the cut; out-time 2 frames before or ≥ 0.5 s after the cut.
- Forced narratives (on-screen text): in/out at the middle of any fade; if text lasts the whole shot, out 2 frames before the cut.

## Line breaks (English)
- Break after punctuation, before conjunctions or prepositions.
- Don't separate: article/adjective + noun, first + last name, subject pronoun + verb, prepositional verb + preposition, verb + auxiliary/reflexive/negation.
- Bottom-heavy shape preferred, never 1–2 words alone on top.

## Style (English)
- Dual speakers: hyphen without space at the start of each line, one speaker per line.
- Italics: narration, voice-over, inner thoughts, lyrics, off-screen electronic voices, titles of works, unfamiliar foreign words.
- Numbers: spell out zero to ten, numerals from 11; ages always numerals; be consistent in a list.
- Position: centred, bottom; move to top when it would cover on-screen text.

## Translation notes
- Expansion: German, Finnish, French often 15–30 % longer than English; condense rather than speed up.
- Reading speed limits differ by language (e.g. some Netflix language guides use 17 CPS for adults); use the target language's guide.
- CJK and other scripts have their own CPL and CPS rules; check the language-specific guide.
