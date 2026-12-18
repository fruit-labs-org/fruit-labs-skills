#!/usr/bin/env python3
"""Pre-publish checker for a Markdown article draft. Standard library only.

Reads one local .md file, prints a report, writes nothing, fetches nothing.

Checks:
  - word count vs target (default 1000, tolerance 15%)
  - exactly one H1, heading order (no skipped levels)
  - average and longest sentence length, % sentences over 30 words
  - links/citations count; footnote-style refs; bare "according to" without a link
  - leftover placeholders: [TODO], [CITATION NEEDED], [PROOF NEEDED], TK, XX
  - filler phrases that weaken people-first writing
  - "Last updated"/byline presence (who/when signals)

Usage:
  python3 article_check.py draft.md [--target 1000] [--tolerance 0.15]
Exit: 0 clean, 1 issues to fix, 2 read error.
"""
import argparse
import re
import sys

PLACEHOLDERS = re.compile(r"\[(TODO|CITATION NEEDED|PROOF NEEDED|SOURCE\??)\]|\bTK\b|\bXX+\b", re.I)
FILLER = [
    "in today's fast-paced world", "in this day and age", "it is important to note",
    "unlock the power", "delve into", "game-changer", "in conclusion", "look no further",
    "the ultimate guide", "ever-evolving landscape", "without further ado", "needless to say",
]
LINK = re.compile(r"\[[^\]]+\]\((https?://[^)\s]+)\)|<(https?://[^>\s]+)>|\[\^[^\]]+\]")
ACCORDING = re.compile(r"\b(according to|studies show|research shows|experts say)\b", re.I)


def strip_md(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"`[^`]*`", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"^\s*(#+|>|[-*+]|\d+\.)\s*", "", text, flags=re.M)
    text = re.sub(r"^\|.*\|\s*$", " ", text, flags=re.M)
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--target", type=int, default=1000)
    ap.add_argument("--tolerance", type=float, default=0.15)
    a = ap.parse_args()
    try:
        with open(a.file, encoding="utf-8") as fh:
            raw = fh.read()
    except OSError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2

    issues, notes = [], []
    body = re.sub(r"^---\n.*?\n---\n", "", raw, flags=re.S)  # drop YAML front matter
    plain = strip_md(body)
    words = re.findall(r"[A-Za-z0-9'’-]+", plain)
    wc = len(words)
    lo, hi = int(a.target * (1 - a.tolerance)), int(a.target * (1 + a.tolerance))
    (notes if lo <= wc <= hi else issues).append(f"word count {wc} (target {a.target}, ok range {lo}-{hi})")

    heads = [(len(m.group(1)), m.group(2).strip()) for m in re.finditer(r"^(#{1,6})\s+(.+)$", body, flags=re.M)]
    h1 = [h for lvl, h in heads if lvl == 1]
    if len(h1) != 1:
        issues.append(f"{len(h1)} H1 headings (want exactly 1)")
    lv = [lvl for lvl, _ in heads]
    skips = [f"H{x}->H{y}" for x, y in zip(lv, lv[1:]) if y > x + 1]
    if skips:
        issues.append("skipped heading levels: " + ", ".join(skips))
    notes.append(f"{len(heads)} headings, {sum(1 for l in lv if l == 2)} H2")

    sentences = [s for s in re.split(r"(?<=[.!?])\s+", " ".join(plain.split())) if len(s.split()) >= 3]
    if sentences:
        lens = [len(s.split()) for s in sentences]
        avg = sum(lens) / len(lens)
        long_share = sum(1 for n in lens if n > 30) / len(lens)
        (notes if avg <= 22 else issues).append(f"avg sentence {avg:.1f} words; longest {max(lens)}; {long_share:.0%} over 30 words")

    links = LINK.findall(body)
    n_links = len(links)
    (notes if n_links >= 3 else issues).append(f"{n_links} links/footnotes (aim: every non-obvious fact cited)")
    for line in body.splitlines():
        if ACCORDING.search(line) and not LINK.search(line):
            issues.append(f"uncited attribution: '{line.strip()[:80]}...'")

    for m in PLACEHOLDERS.finditer(body):
        issues.append(f"placeholder left in text: {m.group(0)}")

    low = body.lower()
    for f in FILLER:
        if f in low:
            issues.append(f"filler phrase: '{f}'")

    if not re.search(r"(?im)^(by|author:|written by)\b", body) and "author:" not in raw.lower():
        issues.append("no byline/author found (who wrote it?)")
    if not re.search(r"(?i)(last updated|updated on|published|date:)", raw):
        issues.append("no published/updated date found")

    print(f"== {a.file}")
    for n in notes:
        print(f"  [OK  ] {n}")
    for i in issues:
        print(f"  [FIX ] {i}")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
