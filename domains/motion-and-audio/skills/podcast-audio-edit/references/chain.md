# Speech processing chain (ffmpeg)

Order matters: clean → edit → tone → dynamics → mix → loudness → encode.

```bash
ffmpeg -i work/host.wav -af "\
highpass=f=80,\
afftdn=nr=12:nf=-50:tn=1,\
adeclick,\
equalizer=f=300:t=q:w=1:g=-2,\
equalizer=f=3000:t=q:w=1:g=2,\
deesser,\
acompressor=threshold=-20dB:ratio=3:attack=10:release=150:makeup=2" \
-c:a pcm_s24le work/host_clean.wav
```

## afftdn (FFT denoiser) knobs
| option | default | use |
|---|---|---|
| `nr` | 12 dB | amount; raise in 3 dB steps, stop before artefacts |
| `nf` | −50 dB | the noise floor estimate; set near the measured room tone |
| `nt` | white | `white`, `vinyl`, `shellac`, `custom` |
| `tn` | off | track the noise floor over time (useful for changing rooms) |
| `rf` | −38 dB | residual floor |
| `sn` | none | `start`/`stop` sampling the noise profile (drive via `asendcmd`) |
Profile from a known silent part, e.g. the first 0.4 s: `asendcmd=c='0.0 afftdn sn start; 0.4 afftdn sn stop',afftdn=nr=20:nf=-40`.

## acompressor
Defaults: threshold 0.125, ratio 2, attack 20 ms, release 250 ms. For speech: threshold −20 dB, ratio 2.5–4, attack 5–15 ms, release 100–200 ms. Aim for 3–6 dB gain reduction on loud phrases.

## Pauses and fillers
- `silencedetect=noise=-40dB:d=1.2` lists pauses > 1.2 s.
- Shorten to ~0.6 s, keep breath before a new sentence.
- Word-level cuts need a transcript with timestamps (e.g. Whisper word timestamps). Cut at zero crossings with a 10–20 ms crossfade (`acrossfade=d=0.015`).

## Ducking music under voice
```bash
ffmpeg -i music.wav -i voice.wav -filter_complex \
"[1]asplit=2[key][vo];[0][key]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400[m];[m][vo]amix=inputs=2:normalize=0" mix.wav
```
Both inputs must share sample rate and channel layout (both 48 kHz stereo). An input label can be used only once in a filtergraph, hence `asplit`. (Tested with ffmpeg 9.1.)
Check that music sits 12–15 dB under the voice during speech.

## Loudness
- Two-pass `loudnorm` (scripts/loudnorm_2pass.sh). `linear=true` only applies when the target LRA ≥ input LRA and the peak headroom allows; otherwise loudnorm uses dynamic mode. If the result misses the target (script prints WARN), tame peaks first with a compressor/limiter, then rerun.
- Measure anything with `ebur128=peak=true`.
