#!/usr/bin/env python3
"""Requirements Traceability Matrix (RTM) coverage check.

Reads an RTM in "long" CSV form (one row per requirement-to-test link) and
reports:
  - requirements with no test (forward-trace gap)
  - tests with no requirement (backward-trace gap / orphan tests)
  - requirements whose tests failed or are blocked
  - requirements whose tests have not all been run
  - requirements missing a design or build reference (if those columns exist)
  - coverage percentages overall and for priority "must"

Standard library only. Python 3.8+. Read-only: never modifies the input.

CSV columns (header names case-insensitive; only req_id and test_id required):
  req_id        e.g. BR-001 / FR-012. Blank on a row = orphan test.
  requirement   short text (optional)
  priority      must / should / could / won't (optional, MoSCoW)
  design_ref    design element id (optional)
  build_ref     story, ticket or commit id (optional)
  test_id       test case id. Blank = requirement not yet covered.
  test_status   pass / fail / blocked / not run / skipped (optional)
  release       release or baseline id (optional)
A requirement linked to several tests appears on several rows. A test that
covers several requirements appears on several rows.

Usage:
  python3 rtm_check.py rtm.csv
  python3 rtm_check.py rtm.csv --strict        # exit 1 if any gap is found
  python3 rtm_check.py rtm.csv --release R1    # only rows for one release
Exit codes: 0 ok (or gaps without --strict), 1 gaps with --strict, 2 bad input.
"""
import argparse
import csv
import os
import sys
from collections import OrderedDict

PASS = {"pass", "passed", "ok"}
FAIL = {"fail", "failed"}
BLOCKED = {"blocked"}
NOT_RUN = {"", "not run", "notrun", "not-run", "pending", "skipped", "skip", "n/a"}
WONT = {"won't", "wont", "won't have", "out of scope"}


def fail(msg):
    sys.stderr.write("error: " + msg + "\n")
    sys.exit(2)


def norm(v):
    return (v or "").strip()


def main():
    ap = argparse.ArgumentParser(description="RTM coverage check")
    ap.add_argument("csv")
    ap.add_argument("--strict", action="store_true", help="exit 1 when any gap is found")
    ap.add_argument("--release", help="only check rows whose release equals this value")
    args = ap.parse_args()

    if not os.path.isfile(args.csv):
        fail("input file not found: " + args.csv)
    with open(args.csv, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames is None:
            fail("empty CSV")
        cols = {c.strip().lower(): c for c in reader.fieldnames}
        for need in ("req_id", "test_id"):
            if need not in cols:
                fail("missing column: " + need)

        def get(row, key):
            return norm(row.get(cols[key])) if key in cols else ""

        reqs = OrderedDict()   # req_id -> info
        tests = OrderedDict()  # test_id -> set(req_ids)
        test_status = {}
        conflicts = []
        rows = 0
        for n, row in enumerate(reader, start=2):
            if not any(norm(v) for v in row.values()):
                continue
            if args.release and "release" in cols and get(row, "release") != args.release:
                continue
            rows += 1
            rid, tid = get(row, "req_id"), get(row, "test_id")
            status = get(row, "test_status").lower()
            if not rid and not tid:
                fail("line %d: row has neither req_id nor test_id" % n)
            if rid:
                info = reqs.setdefault(rid, {"text": "", "priority": "", "design": "", "build": "", "tests": OrderedDict()})
                info["text"] = info["text"] or get(row, "requirement")
                info["priority"] = info["priority"] or get(row, "priority").lower()
                info["design"] = info["design"] or get(row, "design_ref")
                info["build"] = info["build"] or get(row, "build_ref")
                if tid:
                    info["tests"][tid] = status
            if tid:
                tests.setdefault(tid, set())
                if rid:
                    tests[tid].add(rid)
                if tid in test_status and test_status[tid] != status:
                    conflicts.append("%s: '%s' vs '%s' (line %d)" % (tid, test_status[tid], status, n))
                test_status.setdefault(tid, status)

    if rows == 0:
        fail("no rows to check" + (" for release " + args.release if args.release else ""))

    in_scope = OrderedDict((k, v) for k, v in reqs.items() if v["priority"] not in WONT)
    no_test = [r for r, i in in_scope.items() if not i["tests"]]
    orphan = [t for t, r in tests.items() if not r]
    failed, blocked, not_run = [], [], []
    for r, i in in_scope.items():
        sts = list(i["tests"].values())
        f = [t for t, s in i["tests"].items() if s in FAIL]
        b = [t for t, s in i["tests"].items() if s in BLOCKED]
        if f:
            failed.append("%s (%s)" % (r, ", ".join(f)))
        if b:
            blocked.append("%s (%s)" % (r, ", ".join(b)))
        if sts and not f and not b and any(s in NOT_RUN for s in sts):
            not_run.append(r)
    unknown = sorted({s for s in test_status.values() if s not in PASS | FAIL | BLOCKED | NOT_RUN})
    no_design = [r for r, i in in_scope.items() if "design_ref" in cols and not i["design"]]
    no_build = [r for r, i in in_scope.items() if "build_ref" in cols and not i["build"]]
    verified = [r for r, i in in_scope.items() if i["tests"] and all(s in PASS for s in i["tests"].values())]
    musts = [r for r, i in in_scope.items() if i["priority"] in ("must", "must have", "m")]
    musts_verified = [r for r in musts if r in verified]

    def pct(a, b):
        return "%.0f%%" % (100.0 * a / b) if b else "n/a"

    out = []
    w = out.append
    w("RTM check: %s%s" % (os.path.basename(args.csv), " (release %s)" % args.release if args.release else ""))
    w("- Requirements in scope: %d (excluded as won't-have: %d)" % (len(in_scope), len(reqs) - len(in_scope)))
    w("- Tests: %d" % len(tests))
    w("- Test coverage (requirements with >=1 test): %d/%d = %s" % (len(in_scope) - len(no_test), len(in_scope), pct(len(in_scope) - len(no_test), len(in_scope))))
    w("- Verified (all linked tests pass): %d/%d = %s" % (len(verified), len(in_scope), pct(len(verified), len(in_scope))))
    if musts:
        w("- Must-have verified: %d/%d = %s" % (len(musts_verified), len(musts), pct(len(musts_verified), len(musts))))
    sections = [
        ("Requirements with no test", no_test),
        ("Tests with no requirement (orphans)", orphan),
        ("Requirements with FAILED tests", failed),
        ("Requirements with BLOCKED tests", blocked),
        ("Requirements with tests not yet run", not_run),
        ("Requirements with no design_ref", no_design),
        ("Requirements with no build_ref", no_build),
        ("Tests with conflicting statuses", conflicts),
        ("Unrecognised test_status values", unknown),
    ]
    gaps = 0
    for title, items in sections:
        if items:
            gaps += len(items)
            w("")
            w("%s: %d" % (title, len(items)))
            for it in items:
                w("  - " + it)
    w("")
    w("Result: " + ("NO GAPS" if gaps == 0 else "%d finding(s); resolve or record as accepted before sign-off" % gaps))
    sys.stdout.write("\n".join(out) + "\n")
    if args.strict and gaps:
        sys.exit(1)


if __name__ == "__main__":
    main()
