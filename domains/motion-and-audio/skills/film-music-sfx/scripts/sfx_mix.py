#!/usr/bin/env python3
"""Frame-accurate SFX mixer: music + SFX cues from a CSV (+ optional voice-over) -> mastered mix, stems, cue sheet.

Method (proven on 90-110 s product films):
  * every SFX file is peak-normalised, then the whole cue (all layers on one frame) is scaled so its attack
    peak sits TGT dB above the *ducked* music around it (per group, --tgt group=dB)
  * the music is sidechain-ducked under cues with duck_db > 0 (15 ms in, 120 ms hold, 350 ms out)
    and by --vo-duck dB under the voice-over
  * the mix is normalised to --lufs with a 4x-oversampled limiter (ffmpeg), stems are written as 32-bit float
    at the same make-up gain, and a cue sheet CSV records every placement

Timing: global frame f (1-based, may be fractional) plays at t = (f - 1) / fps.
  The SFX is placed so its loudest 10 ms (or peak_s, seconds from file start) lands exactly on t.

cues.csv columns (header required; the last three are optional):
  frame,file,group,rel_db,duck_db,peak_s,crop_s,note
  frame   global frame, 1-based            file    path relative to --sfx-dir
  group   stem / loudness group (hit, whoosh, riser, ui, pulse, bed, ...)
  rel_db  balance of this layer inside its cue (0 = loudest layer)
  duck_db how far the music dips under this cue (0 = no duck)
  peak_s  seconds from file start that should land on the frame (blank = auto)
  crop_s  keep only the first N seconds (20 ms fade-out)

Usage:
  python3 sfx_mix.py --music music.wav --cues cues.csv --sfx-dir sfx/ --fps 30 --out out/ [--lufs -14]
                     [--duration 108] [--vo vo.wav] [--tgt hit=6 --tgt whoosh=4] [--dry-run]
  python3 sfx_mix.py --grid 100 --fps 30 [--bars 8]     # print the beat/bar frame grid and exit

Needs: numpy, soundfile; ffmpeg on PATH for resampling and mastering (--no-master skips mastering).
It never overwrites an existing --out folder's files unless --force is given.
"""
import argparse
import csv
import os
import shutil
import subprocess
import sys

import numpy as np

try:
    import soundfile as sf
except ImportError:  # pragma: no cover
    sys.exit('soundfile is missing: pip install soundfile (inside a venv)')

TGT_DEFAULT = {'hit': 6.0, 'whoosh': 4.0, 'riser': 3.0, 'snap': 4.0, 'click': 4.0, 'splash': 5.0,
               'ui': 2.0, 'drops': 0.0, 'pulse': -1.0, 'bed': -3.0}
TGT_OTHER = 3.0
TONAL_WORDS = ('chime', 'bell', 'shimmer', 'ding', 'glock', 'twinkle', 'sparkle')


def db(g):
    return 10.0 ** (g / 20.0)


def to_db(x):
    return 20.0 * np.log10(max(float(x), 1e-12))


def load(path, sr):
    """Read any soundfile-supported file as float32 stereo at `sr` (resamples via ffmpeg if needed)."""
    a, fsr = sf.read(path, dtype='float32', always_2d=True)
    if fsr != sr:
        if not shutil.which('ffmpeg'):
            sys.exit(f'{path}: sample rate {fsr} != {sr} and ffmpeg is not on PATH to resample')
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '2', '-ar', str(sr), '-f', 'f32le', '-'],
                             capture_output=True, check=True).stdout
        a = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    if a.shape[1] == 1:
        a = np.repeat(a, 2, axis=1)
    return np.ascontiguousarray(a[:, :2], dtype=np.float32)


def fit(a, n):
    return a[:n] if len(a) >= n else np.concatenate([a, np.zeros((n - len(a), 2), np.float32)])


def peak_time(a, sr):
    """Centre of the loudest 10 ms window, in seconds."""
    h = max(1, int(0.01 * sr))
    m = a.mean(1)
    fr = len(m) // h
    if fr == 0:
        return 0.0
    rms = np.sqrt((m[:fr * h].reshape(fr, h) ** 2).mean(1))
    return (int(rms.argmax()) + 0.5) * 0.01


def read_cues(path):
    rows = []
    with open(path, newline='') as fh:
        rd = csv.DictReader(fh)
        need = {'frame', 'file', 'group'}
        if not rd.fieldnames or not need.issubset({c.strip() for c in rd.fieldnames}):
            sys.exit(f'{path}: header must contain at least frame,file,group')
        for ln, r in enumerate(rd, start=2):
            r = {k.strip(): (v or '').strip() for k, v in r.items() if k}
            if not r.get('frame') or r['frame'].startswith('#'):
                continue
            try:
                rows.append(dict(frame=float(r['frame']), file=r['file'], group=r['group'] or 'other',
                                 rel=float(r.get('rel_db') or 0), duck=float(r.get('duck_db') or 0),
                                 peak=float(r['peak_s']) if r.get('peak_s') else None,
                                 crop=float(r['crop_s']) if r.get('crop_s') else None, line=ln))
            except ValueError as e:
                sys.exit(f'{path}:{ln}: {e}')
    return rows


def vo_envelope(vo, sr, n, depth):
    """0..depth dB envelope that follows the voice (gate -40 dBFS, 300 ms hold, 50 ms in / 400 ms out)."""
    h = int(0.02 * sr)
    m = np.abs(vo).max(1)
    fr = n // h
    on = (m[:fr * h].reshape(fr, h).max(1) > db(-40)).astype(np.float32)
    last = np.maximum.accumulate(np.where(on > 0, np.arange(fr), -10 ** 9))
    on = ((np.arange(fr) - last) < 15).astype(np.float32)
    env = np.concatenate([np.repeat(on, h), np.zeros(n - fr * h, np.float32)])
    a_, r_ = int(0.05 * sr), int(0.4 * sr)
    env = np.convolve(env, np.ones(a_) / a_, 'same')
    env = np.maximum(env, np.convolve(env, np.ones(r_) / r_, 'full')[:n])
    return depth * np.clip(env, 0, 1).astype(np.float32)


def measure(path):
    o = subprocess.run(['ffmpeg', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    i = float(o.rsplit('I:', 1)[1].split('LUFS')[0])
    p = float(o.rsplit('Peak:', 1)[1].split('dBFS')[0])
    return i, p


def master(pre, dst, sr, target, tp):
    """Iterate make-up gain into a 4x oversampled limiter until integrated loudness is within 0.15 LU."""
    li, _ = measure(pre)
    gain = target - li
    limit = min(1.0, db(tp - 0.7))  # sample-peak ceiling leaves room for inter-sample peaks
    lp = 0.0
    for _ in range(5):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af',
                        f'aresample={sr * 4},volume={gain:.2f}dB,'
                        f'alimiter=limit={limit:.3f}:attack=3:release=60:level=false,aresample={sr}',
                        '-ar', str(sr), '-c:a', 'pcm_s24le', dst], check=True)
        li, lp = measure(dst)
        if abs(li - target) < 0.15:
            break
        gain += target - li
    return gain, li, lp


def print_grid(bpm, fps, bars, beats_per_bar):
    beat = fps * 60.0 / bpm
    print(f'{bpm} BPM at {fps} fps: beat = {beat:.3f} f, bar ({beats_per_bar}/4) = {beat * beats_per_bar:.3f} f')
    if abs(beat - round(beat)) > 1e-6:
        print('  note: beat is not a whole number of frames; round each cut to the nearest frame, never accumulate')
    print('bar  beat  frame(1-based)  time_s')
    for b in range(bars):
        for k in range(beats_per_bar):
            f = 1 + (b * beats_per_bar + k) * beat
            print(f'{b:3d}  {k + 1:4d}  {round(f):14d}  {(f - 1) / fps:7.3f}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--music'); ap.add_argument('--cues'); ap.add_argument('--sfx-dir', default='.')
    ap.add_argument('--fps', type=float, default=30.0); ap.add_argument('--out', default='out')
    ap.add_argument('--sr', type=int, default=48000); ap.add_argument('--duration', type=float)
    ap.add_argument('--lufs', type=float, default=-14.0); ap.add_argument('--tp', type=float, default=-1.0)
    ap.add_argument('--music-peak', type=float, default=-1.0, help='music peak dBFS before ducking')
    ap.add_argument('--music-fade-out', type=float, default=1.0)
    ap.add_argument('--vo'); ap.add_argument('--vo-duck', type=float, default=6.0)
    ap.add_argument('--tgt', action='append', default=[], metavar='GROUP=DB')
    ap.add_argument('--allow-tonal', action='store_true', help='allow chime/bell/shimmer files')
    ap.add_argument('--no-master', action='store_true'); ap.add_argument('--force', action='store_true')
    ap.add_argument('--dry-run', action='store_true', help='validate cues and print the plan, write nothing')
    ap.add_argument('--grid', type=float, metavar='BPM'); ap.add_argument('--bars', type=int, default=8)
    ap.add_argument('--beats-per-bar', type=int, default=4)
    a = ap.parse_args()

    if a.grid:
        print_grid(a.grid, a.fps, a.bars, a.beats_per_bar)
        return
    if not a.music or not a.cues:
        ap.error('--music and --cues are required (or use --grid BPM)')
    if not a.no_master and not shutil.which('ffmpeg'):
        sys.exit('ffmpeg not on PATH: install it or pass --no-master')

    tgt = dict(TGT_DEFAULT)
    for t in a.tgt:
        k, _, v = t.partition('=')
        tgt[k.strip()] = float(v)
    SR, FPS = a.sr, a.fps

    cues = read_cues(a.cues)
    missing = [c for c in cues if not os.path.isfile(os.path.join(a.sfx_dir, c['file']))]
    if missing:
        for c in missing:
            print(f'MISSING line {c["line"]}: {c["file"]}', file=sys.stderr)
        sys.exit(1)
    tonal = [c for c in cues if any(w in c['file'].lower() for w in TONAL_WORDS)]
    if tonal and not a.allow_tonal:
        for c in tonal:
            print(f'TONAL SFX line {c["line"]}: {c["file"]} (rule: no chime/bell/shimmer unless asked)', file=sys.stderr)
        sys.exit('refusing tonal SFX; pass --allow-tonal only if the user asked for them')

    music = load(a.music, SR)
    dur = a.duration or len(music) / SR
    N = int(round(dur * SR))
    music = fit(music, N)
    music *= db(a.music_peak) / (np.abs(music).max() + 1e-9)
    late = [c for c in cues if (c['frame'] - 1) / FPS >= dur]
    if late:
        sys.exit(f'{len(late)} cue(s) start after the end ({dur:.2f} s), first at frame {late[0]["frame"]}')

    print(f'plan: {len(cues)} layers in {len({round(c["frame"], 3) for c in cues})} cues, '
          f'{dur:.2f} s at {FPS:g} fps = {int(round(dur * FPS))} frames, '
          f'{len(cues) / dur * 60:.0f} layers/min, groups {sorted({c["group"] for c in cues})}')
    if a.dry_run:
        return

    os.makedirs(a.out, exist_ok=True)
    mix_path = os.path.join(a.out, 'mix.wav')
    if os.path.exists(mix_path) and not a.force:
        sys.exit(f'{mix_path} exists; pass --force to overwrite or choose another --out')

    T = lambda f: (f - 1) / FPS  # noqa: E731

    # ---- duck envelope (max of all cues), then the voice-over
    duck = np.zeros(N, np.float32)
    env_in, env_hold, env_out = int(0.015 * SR), int(0.12 * SR), int(0.35 * SR)
    for c in cues:
        if c['duck'] > 0:
            dk = c['duck']
            env = np.concatenate([np.linspace(0, dk, env_in), np.full(env_hold, dk), np.linspace(dk, 0, env_out)])
            i0 = int(T(c['frame']) * SR) - env_in
            i1 = min(N, i0 + len(env)); j = max(0, i0)
            if i1 > j:
                duck[j:i1] = np.maximum(duck[j:i1], env[j - i0:i1 - i0])
    vo = None
    if a.vo:
        vo = fit(load(a.vo, SR), N)
        duck = np.maximum(duck, vo_envelope(vo, SR, N, a.vo_duck))
    music *= db(-duck)[:, None]
    mabs = np.abs(music).max(1)
    floor = np.abs(music).max() * db(-14)  # quiet intros: never reference near-silence

    # ---- place cues
    cache = {}

    def get(c):
        key = (c['file'], c['crop'])
        if key not in cache:
            x = load(os.path.join(a.sfx_dir, c['file']), SR)
            if c['crop']:
                x = x[:int(c['crop'] * SR)].copy()
                f = min(len(x), int(0.02 * SR))
                if f:
                    x[-f:] *= np.linspace(1, 0, f, dtype=np.float32)[:, None]
            x /= np.abs(x).max() + 1e-9
            cache[key] = (x, peak_time(x, SR))
        return cache[key]

    groups = sorted({c['group'] for c in cues})
    stems = {g: np.zeros((N, 2), np.float32) for g in groups}
    by_frame = {}
    for c in cues:
        by_frame.setdefault(round(c['frame'], 3), []).append(c)
    log, report = [], []
    for fk, layers in sorted(by_frame.items()):
        t = T(fk); i = int(t * SR)
        parts = []
        for c in layers:
            x, pk = get(c)
            pk = c['peak'] if c['peak'] is not None else pk
            parts.append((c, x * db(c['rel']), int(round((t - pk) * SR))))
        lo = min(p[2] for p in parts); hi = max(p[2] + len(p[1]) for p in parts)
        buf = np.zeros((hi - lo, 2), np.float32)
        for _, x, st in parts:
            buf[st - lo:st - lo + len(x)] += x
        w0, w1 = i - int(0.1 * SR), i + int(0.4 * SR)  # the cue's attack window
        sp = np.abs(buf[max(0, w0 - lo):max(0, w1 - lo)]).max() if w1 > lo else 0.0
        sp = max(sp, np.abs(buf).max() * db(-3))      # body outside the window (riser tail) can't explode
        mp = max(mabs[max(0, w0):max(1, min(N, w1))].max(), floor)
        target = max(tgt.get(c['group'], TGT_OTHER) for c in layers)
        g = mp * db(target) / (sp + 1e-12)
        for c, x, st in parts:
            s0 = max(0, -st); st2 = max(0, st); n_ = min(len(x) - s0, N - st2)
            if n_ > 0:
                stems[c['group']][st2:st2 + n_] += x[s0:s0 + n_] * g
            log.append([f'{fk:.2f}', f'{t:.3f}', c['group'], os.path.basename(c['file']),
                        round(to_db(g) + c['rel'], 1), c['duck']])
        report.append((fk, t, target))

    # ---- sum, fades
    tt = np.arange(N, dtype=np.float32) / SR
    music *= (np.clip(tt / 0.3, 0, 1) * np.clip((dur - tt) / max(a.music_fade_out, 1e-3), 0, 1))[:, None]
    fx = sum(stems.values()) if stems else np.zeros((N, 2), np.float32)
    fx = fx * np.clip((dur - tt) / 0.5, 0, 1)[:, None]
    mix = music + fx + (vo if vo is not None else 0)

    with open(os.path.join(a.out, 'cue_sheet.csv'), 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['frame', 'time_s', 'group', 'sfx_file', 'gain_db_vs_file_peak', 'music_duck_db'])
        w.writerows(log)

    if a.no_master:
        gain = 0.0
        sf.write(mix_path, mix, SR, subtype='FLOAT')
        print(f'mix (unmastered, float): {mix_path}  peak {to_db(np.abs(mix).max()):.1f} dBFS')
    else:
        pre = os.path.join(a.out, '_pre_mix.wav')
        sf.write(pre, mix, SR, subtype='FLOAT')
        gain, li, lp = master(pre, mix_path, SR, a.lufs, a.tp)
        os.remove(pre)
        print(f'mix: {mix_path}  {dur:.1f} s  {li:.1f} LUFS  true peak {lp:.1f} dBTP  make-up {gain:+.1f} dB')

    sd = os.path.join(a.out, 'stems'); os.makedirs(sd, exist_ok=True)
    G = db(gain)
    sf.write(os.path.join(sd, 'music.wav'), music * G, SR, subtype='FLOAT')
    sf.write(os.path.join(sd, 'sfx.wav'), fx * G, SR, subtype='FLOAT')
    if vo is not None:
        sf.write(os.path.join(sd, 'vo.wav'), vo * G, SR, subtype='FLOAT')
    for gname, s in stems.items():
        sf.write(os.path.join(sd, f'sfx_{gname}.wav'), s * G, SR, subtype='FLOAT')

    print('cue check (pre-limiter, +-250 ms): frame  time_s  target  sfx-over-music')
    w = int(0.25 * SR)
    for fk, t, target in report:
        i = int(t * SR)
        mp = np.abs(music[max(0, i - w):i + w]).max(); spk = np.abs(fx[max(0, i - w):i + w]).max()
        print(f'  {fk:8.1f}  {t:7.3f}  {target:+5.1f}  {to_db(spk / (mp + 1e-9)):+6.1f} dB')


if __name__ == '__main__':
    main()
