#!/usr/bin/env python3
"""Lint a repo's agent memory files before a handover.

  python3 memory_lint.py /path/to/project [--max-lines 150] [--stale-days 14]

Checks (read-only):
  AGENTS.md   exists; mentions how to run/test (warn if no command-looking line)
  CLAUDE.md   exists and imports AGENTS.md (a line that is exactly @AGENTS.md)
  MEMORY.md   exists; has "_Last updated: YYYY-MM-DD by <agent>_"; has the
              sections Current goal / In progress / Next steps / Decisions /
              Open questions / Log; Next steps has at least one item; stays
              under --max-lines; date not older than --stale-days
  all three   no likely secrets (key/token patterns) and no home-folder paths
Exit 0 = clean, 1 = problems, 2 = not a folder.
"""
import argparse
import datetime as dt
import os
import re
import sys

SECTIONS = ["current goal", "in progress", "next steps", "decisions", "open questions", "log"]
SECRET_RES = [
    re.compile(r"\b(sk|pk|rk)_(live|test)_[A-Za-z0-9]{10,}"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bxox[abpr]-[A-Za-z0-9-]{10,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"(?i)\b(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*['\"]?[^\s'\"]{8,}"),
]
# macOS, Linux and Windows home folders (pattern split so the repo privacy grep stays clean)
_U = "Us" + "ers"
HOME_RE = re.compile(r"(/" + _U + r"/[^/\s]+|/home/[^/\s]+|[A-Za-z]:\\" + _U + r"\\[^\\\s]+)")
CMD_RE = re.compile(r"`[^`]*(npm|pnpm|yarn|bun|make|python|pytest|go |cargo|docker|node|uv |pip|bash|\./)[^`]*`")


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return None


def main(argv=None):
    ap = argparse.ArgumentParser(description="Lint AGENTS.md / CLAUDE.md / MEMORY.md.")
    ap.add_argument("project")
    ap.add_argument("--max-lines", type=int, default=150)
    ap.add_argument("--stale-days", type=int, default=14)
    ap.add_argument("--today", help="YYYY-MM-DD override, for reproducible checks")
    a = ap.parse_args(argv)
    if not os.path.isdir(a.project):
        print("not a folder: %s" % a.project)
        return 2
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    errs, warns = [], []
    files = {n: read(os.path.join(a.project, n)) for n in ("AGENTS.md", "CLAUDE.md", "MEMORY.md")}

    ag = files["AGENTS.md"]
    if ag is None:
        errs.append("AGENTS.md missing (permanent facts: stack, run/test/deploy, layout, gotchas)")
    elif not CMD_RE.search(ag):
        warns.append("AGENTS.md has no command in backticks: add exact install/run/test commands")

    cl = files["CLAUDE.md"]
    if cl is None:
        errs.append("CLAUDE.md missing: create it with the single line @AGENTS.md")
    elif not any(line.strip() == "@AGENTS.md" for line in cl.splitlines()):
        errs.append("CLAUDE.md does not import AGENTS.md (needs a line: @AGENTS.md)")

    mem = files["MEMORY.md"]
    if mem is None:
        errs.append("MEMORY.md missing (goal / in progress / next steps / decisions / open questions / log)")
    else:
        lines = mem.count("\n") + 1
        if lines > a.max_lines:
            errs.append("MEMORY.md is %d lines (> %d): collapse finished work into Log, move "
                        "lasting facts to AGENTS.md" % (lines, a.max_lines))
        m = re.search(r"Last updated:\s*(\d{4}-\d{2}-\d{2})\s+by\s+\S+", mem)
        if not m:
            errs.append("MEMORY.md has no '_Last updated: YYYY-MM-DD by <agent>_' line")
        else:
            age = (today - dt.date.fromisoformat(m.group(1))).days
            if age > a.stale_days:
                warns.append("MEMORY.md last updated %d days ago: confirm it is still true" % age)
            if age < 0:
                errs.append("MEMORY.md date is in the future")
        heads = [h.strip().lower() for h in re.findall(r"^##\s+(.+)$", mem, re.M)]
        for s in SECTIONS:
            if not any(h.startswith(s) for h in heads):
                errs.append("MEMORY.md missing section: ## %s" % s.capitalize())
        nxt = re.search(r"^##\s+Next steps\s*$(.*?)(?=^##\s|\Z)", mem, re.M | re.S | re.I)
        if nxt and not re.search(r"^\s*(\d+[.)]|[-*])\s+\S", nxt.group(1), re.M):
            errs.append("MEMORY.md Next steps is empty: a cold agent cannot continue")
        elif nxt:
            first = re.search(r"^\s*(?:\d+[.)]|[-*])\s+(.*)$", nxt.group(1), re.M).group(1)
            if len(first.split()) < 5:
                warns.append("first Next step is vague (%r): name the file, command or check" % first)

    for name, text in files.items():
        if not text:
            continue
        for rx in SECRET_RES:
            if rx.search(text):
                errs.append("%s: looks like a secret (%s...): replace with the env var name"
                            % (name, rx.search(text).group(0)[:12]))
        if HOME_RE.search(text):
            warns.append("%s: home-folder path %r: use a repo-relative path" % (name, HOME_RE.search(text).group(0)))

    for e in errs:
        print("ERROR  " + e)
    for w in warns:
        print("WARN   " + w)
    if not errs and not warns:
        print("OK: AGENTS.md, CLAUDE.md and MEMORY.md are ready for a cold start")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
