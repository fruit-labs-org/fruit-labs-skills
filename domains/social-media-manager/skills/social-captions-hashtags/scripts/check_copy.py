#!/usr/bin/env python3
"""Check a copy file against platform limits. Read-only: it never edits the file.

Usage: python3 check_copy.py copy_<post-id>.md [--names "Exact Name,Other Name"]

The file has one '## <Platform>' heading per platform. Recognised headings (case-insensitive,
first word): instagram, youtube-title, youtube-description (or youtube), linkedin, whatsapp.
Exit code 1 if any hard limit is broken.
"""
import argparse
import re
import sys

# platform: (max chars, max hashtags, preview chars to print)
# chars: platform limits (Instagram 2,200; YouTube title 100 / description 5,000; LinkedIn 3,000).
# hashtags: Instagram 5 is the platform cap; the others are house rules (keep tags few).
# WhatsApp: no practical length limit is checked; hashtags are not used in messages.
LIMITS = {
    'instagram': (2200, 5, 125),
    'youtube-title': (100, 0, 70),
    'youtube-description': (5000, 3, 200),
    'youtube': (5000, 3, 200),
    'linkedin': (3000, 3, 210),
    'whatsapp': (10 ** 9, 0, 0),
}
TAG = re.compile(r'(?<![\w&])#\w+')
CHAPTER = re.compile(r'^\s*((?:\d{1,2}:)?\d{1,2}:\d{2})\s+\S', re.M)


def secs(ts):
    s = 0
    for p in ts.split(':'):
        s = s * 60 + int(p)
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file')
    ap.add_argument('--names', default='', help='comma-separated exact names to look for')
    a = ap.parse_args()
    txt = open(a.file, encoding='utf-8').read()
    blocks = re.split(r'^## ', txt, flags=re.M)[1:]
    if not blocks:
        print('No "## <Platform>" headings found.')
        return 1
    bad = 0
    for block in blocks:
        head, _, body = block.partition('\n')
        body = body.strip()
        key = head.strip().lower().split()[0] if head.strip() else ''
        lim = LIMITS.get(key)
        tags = TAG.findall(body)
        line = f'[{head.strip()}] {len(body)} chars, {len(tags)} hashtags'
        if lim:
            mx, mt, pv = lim
            if len(body) > mx:
                line += f'  FAIL > {mx} chars'; bad += 1
            if len(tags) > mt:
                line += f'  FAIL > {mt} hashtags'; bad += 1
            if pv:
                line += f'\n    preview: {body[:pv]!r}'
        else:
            line += '  (unknown platform: no limits checked)'
        if key == 'whatsapp' and re.search('[\U0001F300-\U0001FAFF\u2600-\u27BF]', body):
            line += '  WARN emoji found'
        if key in ('youtube', 'youtube-description'):
            ch = CHAPTER.findall(body)
            if ch:
                s = [secs(c) for c in ch]
                ok = s[0] == 0 and len(s) >= 3 and all(b - a_ >= 10 for a_, b in zip(s, s[1:]))
                line += f'\n    chapters: {len(s)} {"OK" if ok else "FAIL (first 00:00, >=3, each >=10 s, ascending)"}'
                bad += 0 if ok else 1
        print(line)
    for n in [x.strip() for x in a.names.split(',') if x.strip()]:
        exact = txt.count(n)
        loose = len(re.findall(re.escape(n), txt, flags=re.I))
        flag = '' if exact == loose else f'  WARN {loose - exact} case-mismatched'
        print(f'name {n!r}: {exact} exact{flag}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
