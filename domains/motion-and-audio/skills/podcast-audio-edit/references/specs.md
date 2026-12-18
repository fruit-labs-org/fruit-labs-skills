# Platform specs (checked 2026-12-18)

## Apple Podcasts
- Loudness about **−16 LKFS ±1 dB**, true peak **≤ −1 dBFS**, measured per **ITU-R BS.1770-5**. Apply loudness processing before encoding.
- Upload (Podcasts Connect): WAV, FLAC or MP3. WAV/FLAC must be stereo (duplicate mono to L/R); min 44.1 kHz 16/24-bit, 24-bit recommended.
- MP3 mono: min 44.1 kHz 32 kbps, recommended 96–128 kbps. MP3 stereo: min 64 kbps, recommended 128–256 kbps.
- RSS audio: MP3 or AAC; AAC in MP4 preferred. Mono 64–128 kbps at 44.1/48 kHz; stereo 128–256 kbps.
- Sound Check plays back at about −16; loudness metadata can be embedded in ID3/MP4.

## Spotify
- Normalises playback to about **−14 LUFS** (ITU 1770), measured at upload. Guidance: true peak below −1 dBTP (below −2 dBTP for masters louder than −14). Written for music; spoken word follows the same playback normaliser.

## YouTube
- Playback normalised to about −14 LUFS (not officially documented). Loud uploads are turned down; quiet ones are not turned up.

## Practical defaults
| Delivery | I (LUFS) | TP (dBTP) |
|---|---|---|
| Podcast apps | −16 | −1 |
| YouTube / video podcast | −14 | −1 |
| Broadcast (EBU R128) | −23 | −1 |
