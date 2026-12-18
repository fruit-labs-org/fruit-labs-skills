# Triage and bug lifecycle

## Lifecycle states
New → Triaged (Accepted) → In progress → Fixed (in build X) → Ready for test → Verified → Closed
Side exits: Needs info (back to reporter, auto-close after N days without answer), Duplicate (link to original), Won't fix (reason + approver), Deferred (target release), Cannot reproduce (after two attempts with full info), Reopened (failed verification or recurrence: back to In progress with new evidence).

## Triage meeting (30 minutes)
- Who: product owner (priority), test lead (severity, facilitation), dev lead (effort, owner), optionally support.
- Cadence: daily in the two weeks before release; weekly otherwise.
- Agenda: new S1/S2 → remaining new → reopened → aged (> 30 days) → release-blocker list review.
- Output: every bug has status, severity, priority, owner, target, reason. Decisions are written in the tracker during the meeting.

## Decision rules
- Duplicate: keep the best-documented report (often the oldest); move unique evidence; close others as duplicates linking the original.
- Won't fix: allowed for by-design (spec link), obsolete feature, or cost > impact with PO approval. Never for S1 without written sign-off.
- Defer: set a target release; deferred S2s are listed as known issues in release notes.
- Needs info: say exactly what's missing; reporter has a deadline.
- Release blocker: any open S1; S2 in the money path or headline feature; accessibility blockers on core journeys; security High/Critical.

## Regression handling
- Label `regression`, record last good build, identify the change (git bisect if needed), add an automated test with the fix.

## Metrics worth tracking (expert)
- Open bugs by severity and age; median time to fix per severity
- Reopen rate (> 10% suggests weak fix verification)
- Defect escape rate (bugs found in production ÷ total found for the release)
- Duplicates rate (high = poor search/titles)

## Status update (paste-ready bulleted list)
- Release `<version>` on `<env>` · `<date>`
- Open: S1 n, S2 n, S3 n, S4 n (blockers: IDs)
- This week: new n, fixed n, verified n, reopened n
- Regressions: n (IDs)
- Release risk: low / medium / high, because …
- Decisions needed from: <role>, by <date>
