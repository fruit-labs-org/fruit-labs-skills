#!/usr/bin/env python3
"""Beat grid for music-synced 3D animation. Plain Python 3, no dependencies.

  python3 beat_grid.py --bpm 100 --fps 30 --seconds 108 [--bars-per-shot 4] [--offset-frames 0] [--md]
  python3 beat_grid.py --bpm 100 --fps 30 --retime-from-bpm 120 --frames 481 721 961

- beat = fps*60/bpm frames, bar = 4 beats (4/4). Frames are 1-based global frames.
- Prints the shot table (cuts on bar lines) as Markdown with --md, ready to paste into docs/SHOTS.md.
- --retime-from-bpm OLD maps frames built on an OLD-BPM grid to the new grid: new = (old-1)*OLD/NEW + 1.
  This is the same factor farm_pack.py --retime uses (K = OLD/NEW).
- Warns when a beat is not a whole number of frames (drift): keys then land on the nearest frame.
"""
import argparse


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bpm", type=float, required=True)
    ap.add_argument("--fps", type=float, default=30)
    ap.add_argument("--seconds", type=float, default=0)
    ap.add_argument("--bars-per-shot", type=int, default=4)
    ap.add_argument("--beats-per-bar", type=int, default=4)
    ap.add_argument("--offset-frames", type=int, default=0, help="frame where bar 1 beat 1 lands minus 1 (music pickup)")
    ap.add_argument("--md", action="store_true")
    ap.add_argument("--retime-from-bpm", type=float, default=0)
    ap.add_argument("--frames", type=float, nargs="*", default=[])
    a = ap.parse_args()

    beat = a.fps * 60.0 / a.bpm
    bar = beat * a.beats_per_bar
    print(f"BPM {a.bpm:g}  fps {a.fps:g}  beat {beat:.3f} f  bar {bar:.3f} f  ({bar / a.fps:.3f} s)")
    if abs(beat - round(beat)) > 1e-6:
        print(f"WARN beat is not a whole frame count: keys drift up to 0.5 f; round per key, never accumulate")

    if a.retime_from_bpm:
        k = a.retime_from_bpm / a.bpm
        print(f"RETIME K = {a.retime_from_bpm:g}/{a.bpm:g} = {k:.6f}   new = (old-1)*K + 1")
        for f in a.frames:
            print(f"  {f:g} -> {(f - 1) * k + 1:.2f}  (key at {round((f - 1) * k + 1)})")
        return

    if a.seconds:
        total = int(round(a.seconds * a.fps))
        shot_len = bar * a.bars_per_shot
        rows, n, start = [], 1, 1.0 + a.offset_frames
        while start <= total:
            end = min(total, round(start + shot_len) - 1)
            b0 = (start - 1 - a.offset_frames) / bar
            rows.append((n, int(round(start)), int(end), b0, b0 + (end - start + 1) / bar))
            start += shot_len; n += 1
        print(f"film {total} frames, {len(rows)} shots of {a.bars_per_shot} bars")
        if a.md:
            print("\n| # | frames | bars | shot | on-beat actions | title | SFX |\n|---|---|---|---|---|---|---|")
            for n, s, e, b0, b1 in rows:
                print(f"| S{n:02d} | {s}-{e} | {b0:.0f}-{b1:.0f} |  |  |  |  |")
        else:
            for n, s, e, b0, b1 in rows:
                beats = [int(round(s + i * beat)) for i in range(int((e - s + 1) / beat) + 1) if s + i * beat <= e]
                print(f"S{n:02d} {s:5d}-{e:5d}  bars {b0:5.1f}-{b1:5.1f}  downbeats {beats[::a.beats_per_bar]}")


if __name__ == "__main__":
    main()
