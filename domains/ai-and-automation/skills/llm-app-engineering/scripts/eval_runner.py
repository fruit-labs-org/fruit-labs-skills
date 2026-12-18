#!/usr/bin/env python3
"""Offline eval runner: score saved model outputs against a JSONL golden set.

No network calls. Generate outputs with your app first (any provider), save them as JSONL,
then run this to get a pass rate, per-tag breakdown and a CI-friendly exit code.

golden.jsonl, one case per line:
  {"id": "refund-01", "tags": ["policy"], "input": "...",
   "checks": [{"type": "contains", "value": "14 days"},
              {"type": "not_contains", "value": "guarantee"},
              {"type": "regex", "value": "\\[source: .+\\]"},
              {"type": "equals", "value": "REFUSE"},
              {"type": "max_chars", "value": 600},
              {"type": "json_keys", "value": ["intent", "confidence"]}]}
outputs.jsonl, one per line:  {"id": "refund-01", "output": "..."}

Usage:
  python3 eval_runner.py --golden golden.jsonl --outputs outputs.jsonl [--min-pass 0.9] [--show-failures]
Exit: 0 pass rate >= --min-pass, 1 below it, 2 input error. Read-only: never writes files.
"""
import argparse
import json
import re
import sys
from collections import defaultdict


def run_check(check: dict, output: str):
    t, v = check.get("type"), check.get("value")
    if t == "contains":
        return str(v).lower() in output.lower()
    if t == "not_contains":
        return str(v).lower() not in output.lower()
    if t == "regex":
        return re.search(v, output, flags=re.S) is not None
    if t == "equals":
        return output.strip() == str(v).strip()
    if t == "max_chars":
        return len(output) <= int(v)
    if t == "json_keys":
        try:
            obj = json.loads(output)
        except json.JSONDecodeError:
            return False
        return isinstance(obj, dict) and all(k in obj for k in v)
    raise ValueError(f"unknown check type: {t}")


def load_jsonl(path: str):
    rows = []
    with open(path, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise SystemExit(f"{path}:{n}: invalid JSON ({e})")
    return rows


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--golden", required=True)
    p.add_argument("--outputs", required=True)
    p.add_argument("--min-pass", type=float, default=0.9)
    p.add_argument("--show-failures", action="store_true")
    a = p.parse_args()

    try:
        golden = load_jsonl(a.golden)
        outputs = {r["id"]: r.get("output", "") for r in load_jsonl(a.outputs)}
    except (OSError, KeyError) as e:
        print(f"input error: {e}", file=sys.stderr)
        return 2
    ids = [g["id"] for g in golden]
    if len(ids) != len(set(ids)):
        print("input error: duplicate ids in golden set", file=sys.stderr)
        return 2

    passed, by_tag, failures = 0, defaultdict(lambda: [0, 0]), []
    for case in golden:
        out = outputs.get(case["id"])
        if out is None:
            ok, why = False, ["missing output"]
        else:
            why = []
            for c in case.get("checks", []):
                try:
                    if not run_check(c, out):
                        why.append(f"{c['type']}={c['value']!r}")
                except ValueError as e:
                    print(f"input error in {case['id']}: {e}", file=sys.stderr)
                    return 2
            ok = not why
        passed += ok
        for tag in case.get("tags", ["untagged"]):
            by_tag[tag][0] += ok
            by_tag[tag][1] += 1
        if not ok:
            failures.append((case["id"], why))

    total = len(golden)
    rate = passed / total if total else 0.0
    print(f"pass rate: {passed}/{total} = {rate:.1%} (min {a.min_pass:.0%})")
    for tag in sorted(by_tag):
        ok, n = by_tag[tag]
        print(f"  {tag:<16} {ok}/{n}")
    if a.show_failures:
        for cid, why in failures:
            print(f"FAIL {cid}: " + "; ".join(why))
    extra = set(outputs) - set(ids)
    if extra:
        print(f"warning: {len(extra)} outputs have no golden case", file=sys.stderr)
    return 0 if rate >= a.min_pass else 1


if __name__ == "__main__":
    sys.exit(main())
