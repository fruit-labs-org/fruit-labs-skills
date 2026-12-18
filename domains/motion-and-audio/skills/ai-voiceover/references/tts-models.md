# TTS models and limits (ElevenLabs docs, checked 2026-12-18)

| Model ID | Chars per request | Languages | Use for |
|---|---|---|---|
| `eleven_v4` | 100,000 (~100 min) | 90+ | Long-form narration, best expressiveness; one-take whole scripts |
| `eleven_multilingual_v2` | 10,000 (~10 min) | 29 | Very stable long-form; safe default for brand VO |
| `eleven_v3` | 5,000 (~5 min) | 70+ | Dramatic delivery, multi-speaker dialogue (previous gen) |
| `eleven_flash_v2_5` | 40,000 (~40 min) | 32 | Cheaper/low-latency; text normalisation off by default (write numbers as words) |
| `eleven_flash_v2` | 30,000 | English | Low latency English |
| `eleven_v4_turbo`, `eleven_v3_conversational` | n/a | 90+/70+ | Real-time agents, not VO |

Limits and model names change; check the models page before a job.

## Credit-saving rules
- One voice, chosen from the voice list by description. No preview generations.
- One request for the whole script when it fits the limit.
- Keep the default number of variations (1).
- Fix single sentences, not the whole take.
- Never repeat a call as a "retry" while one is pending.

## Settings that keep consistency
- Fixed voice ID, model, stability/similarity/style values, and output format for every request of a project. Record them in `vo/settings.md`.
- Output 44.1 or 48 kHz WAV/PCM if the plan allows; otherwise the highest MP3 bitrate.

## Other services
The same method works with any TTS: one voice, one full take, transcription check. Check each service's licence for commercial use and disclosure rules.
