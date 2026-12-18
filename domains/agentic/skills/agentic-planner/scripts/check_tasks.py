#!/usr/bin/env python3
"""Check a TASKS.md table and print the parallel waves.

Reads the first Markdown table in the file that has the columns
  ID | Task | Owner | Depends | Files | Acceptance   (extra columns allowed;
                                                    "Size" is checked if present)
and checks:
  - IDs are unique and non-empty
  - every dependency exists, and there are no cycles
  - every task has an owner and acceptance criteria
  - no two tasks in the same wave write the same file (merge conflicts)
  - Size, if present, is S, M or L (XL means: split the task)
Then prints the waves: tasks in one wave can run in parallel.

Usage:  python3 check_tasks.py docs/TASKS.md
Exit 0 = clean, 1 = problems found, 2 = file/table not found. Read-only.
"""
import re
import sys


def cells(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def read_table(path):
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    for i, line in enumerate(lines):
        if not line.strip().startswith("|"):
            continue
        head = [c.lower() for c in cells(line)]
        if "id" in head and "depends" in head:
            rows = []
            for row in lines[i + 2:]:
                if not row.strip().startswith("|"):
                    break
                vals = cells(row)
                vals += [""] * (len(head) - len(vals))
                rows.append(dict(zip(head, vals)))
            return head, rows
    return None, []


def split_list(text):
    text = re.sub(r"`", "", text)
    return [t.strip() for t in re.split(r"[,;]\s*|\s+", text)
            if t.strip() and t.strip() not in {"-", "—", "none"}]


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        head, rows = read_table(argv[1])
    except OSError as exc:
        print("cannot read: %s" % exc)
        return 2
    if not head:
        print("no table with ID and Depends columns found")
        return 2
    problems = []
    ids = [r.get("id", "") for r in rows]
    seen = set()
    for t in ids:
        if not t:
            problems.append("a row has no ID")
        elif t in seen:
            problems.append("duplicate ID %s" % t)
        seen.add(t)
    deps = {r["id"]: split_list(r.get("depends", "")) for r in rows if r.get("id")}
    for r in rows:
        t = r.get("id", "?")
        for d in split_list(r.get("depends", "")):
            if d not in seen:
                problems.append("%s depends on unknown %s" % (t, d))
        if "owner" in head and not r.get("owner"):
            problems.append("%s has no owner" % t)
        if "acceptance" in head and len(r.get("acceptance", "")) < 8:
            problems.append("%s has no real acceptance criteria" % t)
        if "size" in head and r.get("size", "").upper() not in {"S", "M", "L"}:
            problems.append("%s size %r: use S/M/L; split anything bigger" % (t, r.get("size")))

    # waves = longest-path level; detects cycles
    level, state = {}, {}

    def visit(t, stack):
        if state.get(t) == "done":
            return level[t]
        if state.get(t) == "busy":
            problems.append("cycle: " + " -> ".join(stack + [t]))
            return 0
        state[t] = "busy"
        lv = 0
        for d in deps.get(t, []):
            if d in deps:
                lv = max(lv, visit(d, stack + [t]) + 1)
        state[t], level[t] = "done", lv
        return lv

    for t in deps:
        visit(t, [])
    waves = {}
    for t, lv in level.items():
        waves.setdefault(lv, []).append(t)

    if "files" in head:
        for lv in waves:
            owner_of = {}
            for r in rows:
                t = r.get("id", "")
                if level.get(t) != lv:
                    continue
                for f in split_list(r.get("files", "")):
                    if f in owner_of:
                        problems.append("wave %d: %s and %s both write %s"
                                        % (lv + 1, owner_of[f], t, f))
                    owner_of[f] = t

    for lv in sorted(waves):
        print("wave %d (parallel): %s" % (lv + 1, ", ".join(sorted(waves[lv]))))
    if problems:
        print("\nPROBLEMS (%d):" % len(problems))
        for p in problems:
            print("  - " + p)
        return 1
    print("\nOK: %d tasks, %d waves, max width %d"
          % (len(rows), len(waves), max((len(v) for v in waves.values()), default=0)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
