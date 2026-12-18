#!/usr/bin/env python3
"""Convert a simple flashcard CSV into an Anki-importable TSV with file headers.

Input CSV (UTF-8, header row required). Columns, by name:
  front   (required)  question / prompt side. For --notetype Cloze: the cloze text
  back    (required for Basic; optional "Back Extra" for Cloze)
  tags    (optional)  space-separated tags, e.g. "bio::cells exam-2027"
  deck    (optional)  deck name per row, e.g. "Biology::Cells"

Output: a tab-separated .txt file using Anki's import headers (Anki 2.1.54+):
  #separator:tab, #html:true|false, #notetype:<name>, #deck:<name>,
  #columns:..., #tags column:N, #deck column:N
Fields containing tabs, newlines or double quotes are wrapped in double quotes
with inner quotes doubled, as the Anki manual describes.

  --html     treat fields as HTML: newlines become <br>, text is passed through
             (escape literal <, >, & yourself). Default: plain text (#html:false).

Checks: skips rows with an empty front, warns on duplicate fronts (Anki uses the
first field for duplicate detection), warns on cards whose back is very long.

Safety: reads one file, writes one new file; refuses to overwrite unless --force.
No network access.

Usage:
  python3 cards_to_anki.py cards.csv --out cards_anki.txt --deck "Biology::Cells"
  python3 cards_to_anki.py cloze.csv --out cloze_anki.txt --notetype Cloze
"""
import argparse
import csv
import io
import os
import sys

LONG_BACK_WORDS = 40


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--out", required=True, help="output .txt path (must not exist unless --force)")
    ap.add_argument("--deck", help="deck for all notes (ignored per row if a deck column exists)")
    ap.add_argument("--notetype", default="Basic", help="Anki note type name: Basic (default), Cloze, or your own")
    ap.add_argument("--html", action="store_true", help="fields contain HTML; convert newlines to <br>")
    ap.add_argument("--force", action="store_true", help="allow overwriting --out")
    args = ap.parse_args()

    if os.path.exists(args.out) and not args.force:
        sys.exit(f"error: {args.out} exists; pass --force to overwrite")

    with open(args.csv, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        cols = [c.strip().lower() for c in (reader.fieldnames or [])]
        reader.fieldnames = cols
        if "front" not in cols:
            sys.exit("error: CSV needs a 'front' column")
        cloze = args.notetype.lower() == "cloze"
        if not cloze and "back" not in cols:
            sys.exit("error: CSV needs a 'back' column for non-Cloze note types")
        rows = list(reader)

    has_tags = "tags" in cols
    has_deck = "deck" in cols
    seen = {}
    out_rows, warnings = [], []
    for n, r in enumerate(rows, start=2):
        front = (r.get("front") or "").strip()
        back = (r.get("back") or "").strip()
        if not front:
            warnings.append(f"line {n}: empty front, skipped")
            continue
        if cloze and "{{c" not in front:
            warnings.append(f"line {n}: Cloze note has no {{{{c1::...}}}} deletion")
        key = front.lower()
        if key in seen:
            warnings.append(f"line {n}: duplicate front (first at line {seen[key]}); Anki will update/skip it")
        else:
            seen[key] = n
        if len(back.split()) > LONG_BACK_WORDS:
            warnings.append(f"line {n}: back has {len(back.split())} words; consider splitting (minimum information)")
        if args.html:
            front = front.replace("\r\n", "\n").replace("\n", "<br>")
            back = back.replace("\r\n", "\n").replace("\n", "<br>")
        row = [front, back]
        if has_tags:
            row.append(" ".join((r.get("tags") or "").split()))
        if has_deck:
            row.append((r.get("deck") or args.deck or "Default").strip())
        out_rows.append(row)

    names = ["Text", "Back Extra"] if cloze else ["Front", "Back"]
    if has_tags:
        names.append("Tags")
    if has_deck:
        names.append("Deck")

    buf = io.StringIO()
    buf.write("#separator:tab\n")
    buf.write(f"#html:{'true' if args.html else 'false'}\n")
    buf.write(f"#notetype:{args.notetype}\n")
    if args.deck and not has_deck:
        buf.write(f"#deck:{args.deck}\n")
    buf.write("#columns:" + "\t".join(names) + "\n")
    if has_tags:
        buf.write(f"#tags column:{names.index('Tags') + 1}\n")
    if has_deck:
        buf.write(f"#deck column:{names.index('Deck') + 1}\n")
    w = csv.writer(buf, delimiter="\t", quotechar='"', quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    w.writerows(out_rows)

    with open(args.out, "w", encoding="utf-8", newline="") as fh:
        fh.write(buf.getvalue())

    for msg in warnings:
        print("warning: " + msg, file=sys.stderr)
    print(f"wrote {len(out_rows)} notes to {args.out} (note type {args.notetype}); "
          f"import in Anki via File > Import and check the field mapping")


if __name__ == "__main__":
    main()
