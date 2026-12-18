#!/usr/bin/env python3
"""Check an SRT or WebVTT file against subtitle timing/readability rules, and optionally convert SRT -> VTT.

Usage:
  python3 subcheck.py subs.srt [--fps 25] [--cpl 42] [--cps 20] [--lines 2]
                               [--min 0.833] [--max 7] [--gap-frames 2]
                               [--to-vtt out.vtt]
Defaults follow the Netflix English timed-text guide (42 chars/line, 2 lines, 20 CPS adult,
min 5/6 s, max 7 s, 2-frame minimum gap). Use --cps 17 for children's content, --cpl 37 for
tighter broadcast/social styles.
Exit code 0 = no errors (warnings allowed), 1 = errors found, 2 = parse error.
Standard library only. Never overwrites an existing --to-vtt file.
"""
import argparse
import os
import re
import sys

TS = re.compile(r'(\d{1,2}):(\d{2}):(\d{2})[,.](\d{3})')
ARROW = re.compile(r'^\s*(\S+)\s+-->\s+(\S+)(.*)$')
TAG = re.compile(r'<[^>]+>|\{\\[^}]*\}')


def secs(s):
    m = TS.fullmatch(s.strip())
    if not m:
        # VTT allows mm:ss.mmm
        m2 = re.fullmatch(r'(\d{2}):(\d{2})\.(\d{3})', s.strip())
        if not m2:
            raise ValueError(f'bad timestamp: {s}')
        return int(m2[1]) * 60 + int(m2[2]) + int(m2[3]) / 1000
    return int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3]) + int(m[4]) / 1000


def fmt(t, sep):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d}{sep}{ms:03d}'


def parse(path):
    with open(path, encoding='utf-8-sig') as fh:
        text = fh.read().replace('\r\n', '\n').replace('\r', '\n')
    cues = []
    for block in re.split(r'\n\s*\n', text.strip()):
        lines = block.split('\n')
        if lines and lines[0].startswith('WEBVTT'):
            continue
        if lines and re.match(r'^(NOTE|STYLE|REGION)\b', lines[0]):
            continue
        idx = next((i for i, l in enumerate(lines) if '-->' in l), None)
        if idx is None:
            raise ValueError(f'no timing line in block: {block[:60]!r}')
        m = ARROW.match(lines[idx])
        if not m:
            raise ValueError(f'bad timing line: {lines[idx]!r}')
        cues.append(dict(start=secs(m[1]), end=secs(m[2]), settings=m[3].strip(),
                         lines=[l for l in lines[idx + 1:]]))
    return cues


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('file')
    ap.add_argument('--fps', type=float, default=25.0)
    ap.add_argument('--cpl', type=int, default=42)
    ap.add_argument('--cps', type=float, default=20.0)
    ap.add_argument('--lines', type=int, default=2)
    ap.add_argument('--min', type=float, default=5 / 6)
    ap.add_argument('--max', type=float, default=7.0)
    ap.add_argument('--gap-frames', type=int, default=2)
    ap.add_argument('--to-vtt')
    a = ap.parse_args()

    try:
        cues = parse(a.file)
    except (ValueError, OSError) as e:
        print(f'PARSE ERROR: {e}')
        return 2

    errors = warnings = 0
    gap_min = a.gap_frames / a.fps
    half = 0.5
    for n, c in enumerate(cues, 1):
        dur = c['end'] - c['start']
        plain = [TAG.sub('', l) for l in c['lines']]
        chars = sum(len(l) for l in plain)   # Netflix counts spaces/punctuation
        where = f'#{n} {fmt(c["start"], ",")}'
        def err(msg):
            nonlocal errors; errors += 1; print(f'ERROR {where}: {msg}')
        def warn(msg):
            nonlocal warnings; warnings += 1; print(f'WARN  {where}: {msg}')
        if dur <= 0:
            err(f'end before start ({dur:.3f} s)'); continue
        if dur < a.min - 1e-6:
            err(f'duration {dur:.2f} s < min {a.min:.2f} s')
        if dur > a.max + 1e-6:
            err(f'duration {dur:.2f} s > max {a.max:.2f} s')
        if len(plain) > a.lines:
            err(f'{len(plain)} lines > {a.lines}')
        for l in plain:
            if len(l) > a.cpl:
                err(f'line {len(l)} chars > {a.cpl}: "{l}"')
        if not any(l.strip() for l in plain):
            err('empty cue')
        cps = chars / dur
        if cps > a.cps + 1e-6:
            err(f'reading speed {cps:.1f} CPS > {a.cps:g}')
        if len(plain) == 2 and len(plain[0]) + len(plain[1]) + 1 <= a.cpl:
            warn('two lines that would fit on one line')
        if len(plain) == 2 and len(plain[0].split()) <= 2 and len(plain[1]) > 2 * len(plain[0]):
            warn('top line very short (prefer bottom-heavy but balanced, never 1-2 words on top)')
        if n < len(cues):
            nxt = cues[n]
            gap = nxt['start'] - c['end']
            if gap < -1e-6:
                err(f'overlaps next cue by {-gap:.3f} s')
            elif gap < gap_min - 1e-6:
                err(f'gap {gap * a.fps:.1f} frames < {a.gap_frames}')
            elif gap_min + 1e-6 < gap < half - 1e-6:
                warn(f'gap {gap * a.fps:.1f} frames: close to {a.gap_frames} frames or open to >= 0.5 s')

    total = len(cues)
    print(f'SUMMARY cues={total} errors={errors} warnings={warnings} '
          f'(cpl {a.cpl}, cps {a.cps:g}, lines {a.lines}, min {a.min:.3f}s, max {a.max:g}s, gap {a.gap_frames}f @ {a.fps:g} fps)')

    if a.to_vtt:
        if os.path.exists(a.to_vtt):
            print(f'refusing to overwrite {a.to_vtt}')
            return 1
        with open(a.to_vtt, 'w', encoding='utf-8') as out:
            out.write('WEBVTT\n\n')
            for c in cues:
                s = f'{fmt(c["start"], ".")} --> {fmt(c["end"], ".")}'
                if c['settings']:
                    s += ' ' + c['settings']
                out.write(s + '\n' + '\n'.join(c['lines']) + '\n\n')
        print(f'VTT {a.to_vtt}')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
