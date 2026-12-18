#!/usr/bin/env python3
"""Build a portfolio status board from every repo's MEMORY.md.

Scans ROOT (default: current directory) for folders that contain a MEMORY.md
(up to --depth levels deep), reads the project-memory fields, and prints a
Markdown board. It only reads files. It writes a file only with --out, and it
refuses to overwrite an existing file unless --force is given.

Parsed from each MEMORY.md (the standard template):
  _Last updated: YYYY-MM-DD by <agent>_
  ## Current goal        -> first non-empty line
  ## Next steps          -> first list item
  ## Open questions / blockers -> list items (counted, first one shown)
  ## In progress         -> unchecked "- [ ]" items (counted)

Usage:
  python3 portfolio_status.py /path/to/projects
  python3 portfolio_status.py /path/to/projects --stale-days 14 --format csv
  python3 portfolio_status.py /path/to/projects --out PORTFOLIO.md [--force]

Standard library only. Python 3.8+.
"""
import argparse
import csv
import datetime as dt
import io
import os
import re
import sys

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist",
             "build", ".next", "target", ".claude", "vendor"}
LAST_UPDATED_RE = re.compile(
    r"_?Last updated:\s*(\d{4}-\d{2}-\d{2})(?:\s+by\s+([^_\n]+?))?\s*_?\s*$",
    re.IGNORECASE | re.MULTILINE)
HEADING_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
LIST_ITEM_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(?:\[[ xX]\]\s+)?(.*\S)\s*$")
NONE_WORDS = {"none", "none.", "-", "n/a", "nothing", "no blockers", "(none)"}


def find_memory_files(root, depth):
    root = os.path.abspath(root)
    base_depth = root.rstrip(os.sep).count(os.sep)
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        level = dirpath.rstrip(os.sep).count(os.sep) - base_depth
        # never descend through symlinked folders or heavy/vendor folders
        dirnames[:] = sorted(
            d for d in dirnames
            if d not in SKIP_DIRS and not os.path.islink(os.path.join(dirpath, d)))
        if level >= depth:
            dirnames[:] = []
        if "MEMORY.md" in filenames:
            path = os.path.join(dirpath, "MEMORY.md")
            if not os.path.islink(path):
                yield path
            dirnames[:] = []  # a project's own subfolders are not separate projects


def sections(text):
    out = {}
    matches = list(HEADING_RE.finditer(text))
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        out[m.group(1).strip().lower()] = text[m.end():end]
    return out


def pick(secs, *prefixes):
    for name, body in secs.items():
        for p in prefixes:
            if name.startswith(p):
                return body
    return ""


def first_line(body):
    for line in body.splitlines():
        s = line.strip()
        if s and not s.startswith("<!--"):
            return LIST_ITEM_RE.sub(r"\1", s) if LIST_ITEM_RE.match(s) else s
    return ""


def list_items(body, unchecked_only=False):
    items = []
    for line in body.splitlines():
        if unchecked_only and not re.match(r"^\s*[-*+]\s+\[ \]", line):
            continue
        m = LIST_ITEM_RE.match(line)
        if m and m.group(1).strip().lower() not in NONE_WORDS:
            items.append(m.group(1).strip())
    return items


def clip(text, n):
    text = " ".join(text.split()).replace("|", "/")
    return text if len(text) <= n else text[: n - 1] + "…"


def parse(path, root, today, stale_days):
    with open(path, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    rel = os.path.relpath(os.path.dirname(path), root)
    row = {"project": "." if rel == "." else rel, "updated": "", "agent": "",
           "age_days": "", "status": "", "goal": "", "next_step": "",
           "in_progress": 0, "blockers": 0, "first_blocker": "", "lines": text.count("\n") + 1}
    m = LAST_UPDATED_RE.search(text)
    if m:
        row["updated"] = m.group(1)
        row["agent"] = (m.group(2) or "").strip()
        try:
            age = (today - dt.date.fromisoformat(m.group(1))).days
            row["age_days"] = age
        except ValueError:
            age = None
    else:
        age = None
    secs = sections(text)
    row["goal"] = first_line(pick(secs, "current goal", "goal"))
    nxt = list_items(pick(secs, "next step"))
    row["next_step"] = nxt[0] if nxt else ""
    row["in_progress"] = len(list_items(pick(secs, "in progress"), unchecked_only=True))
    blockers = list_items(pick(secs, "open questions", "blocker"))
    row["blockers"] = len(blockers)
    row["first_blocker"] = blockers[0] if blockers else ""

    if age is None:
        row["status"] = "NO-DATE"
    elif blockers:
        row["status"] = "BLOCKED"
    elif age > stale_days:
        row["status"] = "STALE"
    elif not row["next_step"]:
        row["status"] = "NO-NEXT"
    elif row["in_progress"]:
        row["status"] = "ACTIVE"
    else:
        row["status"] = "READY"
    return row


ORDER = {"BLOCKED": 0, "NO-DATE": 1, "STALE": 2, "NO-NEXT": 3, "ACTIVE": 4, "READY": 5}


def render_md(rows, root_label, today, stale_days):
    out = io.StringIO()
    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    out.write("# Portfolio status\n")
    out.write("_Generated: %s from %s · %d projects · stale after %d days_\n\n"
              % (today.isoformat(), root_label, len(rows), stale_days))
    out.write("Summary: " + ", ".join("%s %d" % (k, counts[k])
                                       for k in sorted(counts, key=lambda s: ORDER.get(s, 9))) + "\n\n")
    out.write("| Status | Project | Updated | Age (d) | Agent | Goal | Next step | Blocker |\n")
    out.write("|---|---|---|---:|---|---|---|---|\n")
    for r in rows:
        blk = clip(r["first_blocker"], 60)
        if r["blockers"] > 1:
            blk += " (+%d)" % (r["blockers"] - 1)
        out.write("| %s | %s | %s | %s | %s | %s | %s | %s |\n" % (
            r["status"], clip(r["project"], 40), r["updated"] or "?", r["age_days"],
            clip(r["agent"], 20), clip(r["goal"], 60), clip(r["next_step"], 70), blk))
    long_files = [r for r in rows if r["lines"] > 150]
    if long_files:
        out.write("\nMEMORY.md over 150 lines (rewrite, don't append): "
                  + ", ".join(r["project"] for r in long_files) + "\n")
    return out.getvalue()


def render_csv(rows):
    out = io.StringIO()
    fields = ["status", "project", "updated", "age_days", "agent", "goal",
              "next_step", "in_progress", "blockers", "first_blocker", "lines"]
    w = csv.DictWriter(out, fieldnames=fields, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({k: r[k] for k in fields})
    return out.getvalue()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("root", nargs="?", default=".", help="folder that holds the repos")
    ap.add_argument("--depth", type=int, default=3, help="max folder depth to search (default 3)")
    ap.add_argument("--stale-days", type=int, default=14, help="age that marks STALE (default 14)")
    ap.add_argument("--today", help="override today's date (YYYY-MM-DD), for reproducible boards")
    ap.add_argument("--format", choices=["md", "csv"], default="md")
    ap.add_argument("--out", help="write to this file instead of stdout")
    ap.add_argument("--force", action="store_true", help="allow --out to overwrite an existing file")
    a = ap.parse_args(argv)

    if not os.path.isdir(a.root):
        ap.error("root is not a folder: %s" % a.root)
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    root = os.path.abspath(a.root)
    rows = [parse(p, root, today, a.stale_days) for p in find_memory_files(root, a.depth)]
    rows.sort(key=lambda r: (ORDER.get(r["status"], 9),
                             -(r["age_days"] if isinstance(r["age_days"], int) else 10 ** 6),
                             r["project"]))
    label = os.path.basename(root) or root
    text = render_md(rows, label, today, a.stale_days) if a.format == "md" else render_csv(rows)

    if a.out:
        if os.path.exists(a.out) and not a.force:
            sys.stderr.write("refusing to overwrite %s (use --force)\n" % a.out)
            return 2
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        sys.stderr.write("wrote %s (%d projects)\n" % (a.out, len(rows)))
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
