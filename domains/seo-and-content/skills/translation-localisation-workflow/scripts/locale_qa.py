#!/usr/bin/env python3
"""Automated QA for flat or nested JSON locale files. Standard library only.

Compares a source locale file with one or more target files and reports:
  - missing keys (in source, not in target) and extra keys (stale)
  - empty translations
  - placeholder mismatch: {name}, {{name}}, %s, %d, %1$s, ICU {count, plural, ...} argument names, <tag>
  - untranslated strings (target == source, length > 3, not in --allow list)
  - length expansion above the W3C/IBM guideline band for the source length
  - leading/trailing whitespace differences, double spaces

Reads files only; writes nothing.

Usage:
  python3 locale_qa.py en.json de.json [fr.json ...] [--allow allow.txt] [--max-ratio 0]
    --max-ratio 0  -> use length-band defaults (see EXPANSION); otherwise a fixed ratio
Exit: 0 clean, 1 issues, 2 read/parse error.
"""
import argparse
import json
import re
import sys

PH = re.compile(r"\{\{\s*[\w.]+\s*\}\}|\{[\w.]+\}|%(\d+\$)?[sdif@]|</?[a-zA-Z][\w-]*\s*/?>")
ICU_ARG = re.compile(r"\{\s*(\w+)\s*,\s*(plural|select|selectordinal|number|date|time)\b")
# W3C i18n article "Text size in translation" (IBM figures): source length -> typical max expansion
EXPANSION = [(10, 3.0), (20, 2.0), (30, 1.8), (50, 1.6), (70, 1.7), (10**9, 1.3)]


def flatten(d, prefix=""):
    out = {}
    if isinstance(d, dict):
        for k, v in d.items():
            out.update(flatten(v, f"{prefix}{k}."))
    else:
        out[prefix[:-1]] = d
    return out


def placeholders(s):
    found = [m.group(0).replace(" ", "") for m in PH.finditer(s)]
    found += ["icu:" + m.group(1) for m in ICU_ARG.finditer(s)]
    return sorted(found)


def band(n):
    for limit, ratio in EXPANSION:
        if n <= limit:
            return ratio
    return 1.3


def load(path):
    with open(path, encoding="utf-8") as fh:
        return flatten(json.load(fh))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("targets", nargs="+")
    ap.add_argument("--allow", help="file of strings allowed to stay identical (brand names, codes), one per line")
    ap.add_argument("--max-ratio", type=float, default=0.0)
    a = ap.parse_args()
    try:
        src = load(a.source)
        allow = set()
        if a.allow:
            with open(a.allow, encoding="utf-8") as fh:
                allow = {l.strip() for l in fh if l.strip()}
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2

    total = 0
    for tpath in a.targets:
        try:
            tgt = load(tpath)
        except (OSError, json.JSONDecodeError) as e:
            print(f"ERROR {tpath}: {e}", file=sys.stderr)
            return 2
        issues = []
        for k in sorted(set(src) - set(tgt)):
            issues.append(("missing", k, ""))
        for k in sorted(set(tgt) - set(src)):
            issues.append(("extra/stale", k, ""))
        for k in sorted(set(src) & set(tgt)):
            s, t = src[k], tgt[k]
            if not isinstance(s, str) or not isinstance(t, str):
                continue
            if not t.strip():
                issues.append(("empty", k, ""))
                continue
            ps, pt = placeholders(s), placeholders(t)
            if ps != pt:
                issues.append(("placeholder", k, f"source {ps} vs target {pt}"))
            if t == s and len(s) > 3 and s not in allow:
                issues.append(("untranslated?", k, repr(s[:60])))
            limit = a.max_ratio or band(len(s))
            if len(s) >= 4 and len(t) / len(s) > limit:
                issues.append(("expansion", k, f"{len(s)} -> {len(t)} chars ({len(t)/len(s):.1f}x > {limit}x); check UI fit"))
            if (s != s.strip()) != (t != t.strip()):
                issues.append(("whitespace", k, "leading/trailing space differs"))
            if "  " in t and "  " not in s:
                issues.append(("whitespace", k, "double space in target"))
        print(f"== {tpath}: {len(tgt)} keys vs {len(src)} source keys, {len(issues)} issues")
        for kind, key, detail in issues:
            print(f"  [{kind}] {key} {detail}".rstrip())
        total += len(issues)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
