# RTM guide

## Trace types
- **Forward**: source/objective -> requirement -> design -> build -> test -> release. Question answered: "Is everything we promised delivered and verified?"
- **Backward**: release/test/build -> requirement -> source/objective. Question: "Why does this exist?" Finds gold-plating and undocumented scope.
- **Bidirectional**: both maintained; the norm for regulated or contractual work.
- **Horizontal**: requirement <-> requirement (depends on, conflicts with, derived from). Useful for change impact.

## Long format (script input)
```
req_id,requirement,priority,source,design_ref,build_ref,test_id,test_status,release
BR-001,...,must,WS-02,DS-AUTH-01,ST-101,TC-001,pass,R1
BR-001,...,must,WS-02,DS-AUTH-01,ST-101,TC-002,pass,R1
,,,,,,TC-099,pass,R1        <- orphan test
BR-004,...,should,...,,,,,R1    <- no test yet
```
Status values recognised: pass/passed/ok, fail/failed, blocked, not run/pending/skipped/n/a (blank = not run). Anything else is reported as unrecognised.

## Wide view (for documents)
Generate from the long form for humans: one row per requirement, columns for design, build, tests (comma-separated), overall status. Never maintain the wide view by hand alongside the long one.

## Coverage metrics
- Test coverage = requirements with >= 1 linked test / in-scope requirements.
- Verified = requirements whose linked tests all pass / in-scope requirements.
- Must verified = same, Musts only (acceptance usually requires 100%).
- Orphan rate = tests with no requirement / all tests.
- Defect density per requirement (optional) = linked defects / requirement, to find unstable areas.

## Exporting from tools
- Issue trackers: export issues with link fields (e.g. "tests", "is tested by", "relates to") to CSV; reshape to long form (one link per row).
- Test management tools: export test cases with requirement keys and the latest execution status for the target release/cycle.
- Spreadsheet: keep a `links` sheet in long form; build the wide view with a pivot.

## Using the RTM for change impact
For a change request: filter rows by the affected req_id(s) and horizontal links -> list design, build and test items to revisit -> feed the CR impact analysis.

## When the RTM is overkill
A small internal change with < 15 stories: acceptance criteria inside each story + "all stories done" can be enough. Say so explicitly and agree with the approver; don't skip silently.
