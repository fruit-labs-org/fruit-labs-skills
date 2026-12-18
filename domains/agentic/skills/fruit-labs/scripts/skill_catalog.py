#!/usr/bin/env python3
"""List every skill in a Fruit Labs Skills checkout so the router can pick from real names.

Read-only. Scans <root>/domains/*/skills/*/SKILL.md, parses the YAML-ish frontmatter
(name, description, metadata.domain, metadata.level) with no third-party packages.

Usage:
  python3 skill_catalog.py [ROOT]                 # Markdown table grouped by domain
  python3 skill_catalog.py [ROOT] --json          # JSON list
  python3 skill_catalog.py [ROOT] --find "logo"   # only skills whose name/description match (case-insensitive, all words)
ROOT defaults to the repo root found by walking up from this file until a 'domains' folder exists.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def find_root(start: Path) -> Path | None:
    for p in [start, *start.parents]:
        if (p / "domains").is_dir():
            return p
    return None


def parse_frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    block = text[3:end].strip("\n").splitlines()
    data: dict = {}
    key = None
    folded: list[str] = []
    for line in block:
        if key and (line.startswith("  ") or not line.strip()) and data.get(key) in (">", "|", ">-", "|-"):
            folded.append(line.strip())
            continue
        if key and folded:
            data[key] = " ".join(x for x in folded if x)
            folded = []
        m = re.match(r"^(\s*)([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not m:
            continue
        indent, k, v = m.groups()
        v = v.strip().strip('"').strip("'")
        # flatten one level of nesting (metadata.*) into plain keys
        key = k
        if indent and k in data and not v:
            continue
        data[k] = v
    if key and folded:
        data[key] = " ".join(x for x in folded if x)
    return data


def collect(root: Path) -> list[dict]:
    rows = []
    for skill_md in sorted(root.glob("domains/*/skills/*/SKILL.md")):
        try:
            fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        except OSError as e:
            print(f"warn: cannot read {skill_md}: {e}", file=sys.stderr)
            continue
        folder = skill_md.parent.name
        rows.append({
            "domain": skill_md.parent.parent.parent.name,
            "name": fm.get("name", folder),
            "folder_matches": fm.get("name") == folder,
            "level": fm.get("level", "?"),
            "description": fm.get("description", ""),
            "path": str(skill_md.relative_to(root)),
        })
    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root", nargs="?", help="repo root (contains domains/)")
    ap.add_argument("--json", action="store_true", help="print JSON")
    ap.add_argument("--find", help="filter: all words must appear in name or description")
    args = ap.parse_args()

    root = Path(args.root).resolve() if args.root else find_root(Path(__file__).resolve().parent)
    if not root or not (root / "domains").is_dir():
        print("error: no 'domains' folder found; pass the repo root", file=sys.stderr)
        return 2

    rows = collect(root)
    if args.find:
        words = args.find.lower().split()
        rows = [r for r in rows if all(w in (r["name"] + " " + r["description"]).lower() for w in words)]

    if args.json:
        print(json.dumps(rows, indent=2))
        return 0

    current = None
    for r in rows:
        if r["domain"] != current:
            current = r["domain"]
            print(f"\n## {current}\n")
            print("| skill | level | use when |")
            print("|---|---|---|")
        desc = r["description"].replace("|", "/")
        if len(desc) > 140:
            desc = desc[:137].rstrip() + "..."
        flag = "" if r["folder_matches"] else " (name != folder)"
        print(f"| {r['name']}{flag} | {r['level']} | {desc} |")
    print(f"\n{len(rows)} skills in {len({r['domain'] for r in rows})} domains")
    return 0


if __name__ == "__main__":
    sys.exit(main())
