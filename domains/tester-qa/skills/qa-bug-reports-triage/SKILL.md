---
name: qa-bug-reports-triage
description: Writes clear, reproducible bug reports and runs defect triage. Covers the title formula, environment, numbered steps, expected vs actual, evidence, severity vs priority matrix, triage meeting flow, duplicates, won't-fix and deferral rules, regression tagging, and the bug lifecycle. Use when the user asks to "write a bug report", "log this bug", "report an issue", "how severe is this", "severity vs priority", "triage our backlog", "bug template", "Jira/GitHub issue for this defect", or "clean up duplicate bugs".
license: MIT
metadata:
  author: Fruit Labs
  domain: tester-qa
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Bug reports and triage

You get bug reports a developer can reproduce on the first try and a triage process that turns a noisy backlog into a ranked, owned list. Reports follow the incident report content of ISO/IEC/IEEE 29119-3 and ISTQB terms (failure = what you observed; defect = the flaw in the product; severity = impact on the system; priority = urgency to fix). Every report carries evidence; every triage decision carries a reason.

## Intake

1. **What did you see, where, and what did you expect?** Default: ask for the URL/screen and a screenshot or recording if missing; everything else can be reconstructed.
2. **Tracker and format?** (Jira, GitHub Issues, Linear, plain Markdown). Default: Markdown that pastes cleanly into any tracker.
3. **Severity/priority scale in use?** Default: S1–S4 severity and P1–P4 priority from `references/severity-priority.md`.
4. **Release context?** (is it a regression, does it block the release?). Default: check against the last release; tag `regression` if it used to work.
5. **For triage: who decides?** Default: product owner decides priority, test lead proposes severity, dev lead estimates effort.

## Output levels

- `quick`: one bug report from the template, or a triage list with severity/priority/owner per bug.
- `standard` (default): full report with evidence checklist and reproduction rate, or a triage session plan + decisions log.
- `detailed`: standard plus root-cause hints (logs, network, console), affected-areas analysis, regression test to add.
- `expert`: detailed plus backlog health metrics (age, reopen rate, escape rate), duplicate clustering, process changes.
- Audience: `beginner` explains each field; `pro` template only; `client-ready` hides internal notes, uses plain language and a bulleted status list.

## Workflow

### Writing a report
1. **Reproduce** twice from a clean state (new session/incognito, fresh test data). Note the reproduction rate (e.g. 3/5) if intermittent.
2. **Isolate**: shortest steps that still fail; vary one thing (browser, account role, data) to find the boundary. Check if it's a regression (works on previous release/prod?).
3. **Search for duplicates** in the tracker by key words, component and error text before filing.
4. **Title formula**: `[Area] Action/condition → wrong result (expected result)`. Example: `[Checkout] Applying a valid coupon on a 0.00 order → 500 error (should show "coupon not applicable")`.
5. **Fill the template** (`references/bug-template.md`): environment (build/commit, URL, browser + version, OS, device, account role, feature flags), preconditions, numbered steps, expected (with source: requirement ID or spec), actual, reproduction rate, evidence, severity, suggested priority, notes.
6. **Evidence**: screenshot with the problem marked, screen recording for flows, console errors, failing network request (status + response body with secrets redacted), log excerpt with timestamp, Playwright trace if from automation. No personal data of real users in attachments.
7. **One bug per report.** Related symptoms with different causes get separate reports linked to each other.

### Triage
8. **Before the meeting**: the test lead pre-sorts new bugs, proposes severity, marks suspected duplicates and "needs info".
9. **Meeting flow** (30 min, fixed cadence: daily near release, weekly otherwise; see `references/triage-and-lifecycle.md`):
   1. New S1/S2 first: confirm, assign owner and target today.
   2. Remaining new bugs: accept / duplicate / needs info / won't fix / defer, each with a one-line reason.
   3. Set priority with the matrix; assign owner and target release.
   4. Review aged bugs (> 30 days) and reopened bugs.
   5. Read the decisions back; update the tracker in the meeting.
10. **Duplicates**: keep the oldest or best-documented report, link and close the others as duplicates, copy unique evidence across.
11. **Won't fix / defer**: needs a reason (cost > impact, obsolete feature, by design with spec reference) and an approver; S1/S2 can't be won't-fixed without product-owner sign-off in writing.
12. **Regression tagging**: label `regression`, note the last good build, raise priority one level by default, and require an automated regression test with the fix.
13. **Verify fixes**: retest on the stated build using the original steps plus neighbouring cases; close or reopen with evidence.
14. **Report status** as a plain bulleted list (counts by severity, new/fixed/reopened, blockers, release risk).

## Quality bar

- [ ] Title follows the formula: area, action/condition, wrong result, expected.
- [ ] Environment complete: build/commit, URL, browser + version, OS/device, role, flags.
- [ ] Steps numbered from a clean state; a second person reproduced it, or the rate is stated.
- [ ] Expected result cites the requirement, design or a reasonable user expectation.
- [ ] At least one piece of evidence attached; secrets and personal data redacted.
- [ ] Severity set by impact rules, priority set by the product owner; both from the agreed scale (ISTQB definitions).
- [ ] Duplicate search done; links to related bugs added.
- [ ] Regressions tagged with last good build and a regression test requirement.
- [ ] Every triage decision has an owner, target and reason.

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| "Checkout doesn't work" | Reporter is in a hurry | Title formula + steps; one sentence of what exactly failed |
| Severity inflated to get attention | Severity used as priority | Severity = impact by rule; urgency goes into priority via the PO |
| Steps start mid-flow | Reporter knows the context | Start from a clean state and a URL |
| Can't reproduce → closed | Missing environment detail | Capture build, browser, account, data, time; attach trace/logs |
| Five issues in one report | Saving time | One defect per report, link related ones |
| Duplicates pile up | No search, vague titles | Search first; consistent titles; triage marks duplicates |
| Won't-fix with no reason | Backlog cleanup sprees | Reason + approver; revisit if reports keep coming |
| Fixed bug comes back | No regression test | Require an automated test in the fix's definition of done |
| Screenshots with real customer data | Testing on prod data | Redact or use test data only |

## Verify before done

- Reproduce the bug once more by following only the written steps (or have someone else do it).
- Check the report against the quality bar and fix gaps.
- For triage: confirm every bug in the session has status, severity, priority, owner, and reason in the tracker; show the decisions list.

## Handover

- Bug reports in the tracker (or `bugs/*.md`) with evidence attached.
- Triage decisions log (date, bug, decision, reason, owner).
- Status update for the client as a plain bulleted list, ready to paste.

## Examples

1. "Write a bug report: the save button does nothing on Safari when the form has an emoji in the name." → Titled, environment-complete report with steps, console error, severity S2, suggested P2, Safari-only isolation.
2. "Explain severity vs priority with examples for our team." → Matrix with four quadrant examples (high severity/low priority etc.) and a team agreement draft.
3. "We have 140 open bugs before launch. Help me triage." → Pre-sort plan, meeting agenda, rules for won't-fix/defer, launch-blocker list criteria, status summary format.
4. "Turn these tester notes into proper Jira tickets." → Split into one defect per ticket, titles, steps, expected/actual, labels (`regression`, component), duplicates flagged.

## References

- `references/bug-template.md`: copy-paste template + filled example + evidence checklist. Steps 4–7.
- `references/severity-priority.md`: definitions, S1–S4 and P1–P4 scales, matrix with examples. Steps 5 and 9.
- `references/triage-and-lifecycle.md`: meeting agenda, decision rules, lifecycle states, metrics, status report. Steps 8–14.
- `references/sources.md`: standards cited.
