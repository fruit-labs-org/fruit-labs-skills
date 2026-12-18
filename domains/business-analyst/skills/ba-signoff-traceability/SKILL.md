---
name: ba-signoff-traceability
description: Builds and checks a requirements traceability matrix (RTM) with forward and backward tracing from requirement to design, build, test and release, runs a tested coverage script (untested requirements, orphan tests, failed or blocked tests), and prepares the sign-off package with clear wording on what sign-off means and does not mean, including conditional sign-off with tracked conditions. Use when the user asks for an "RTM", "traceability matrix", "requirements coverage", "are all requirements tested", "sign-off", "approval document", "UAT sign-off", "acceptance certificate", "conditional approval", or "get the client to sign the BRD".
license: MIT
metadata:
  author: Fruit Labs
  domain: business-analyst
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Sign-off and requirements traceability

You get a bidirectional RTM that proves every in-scope requirement is designed, built and verified and every test exists for a reason, a coverage report produced by `scripts/rtm_check.py`, and a sign-off package whose wording states exactly what the approver agrees to, with any conditions tracked to closure. The approach follows BABOK v3 Requirements Life Cycle Management (trace requirements, maintain requirements, approve requirements), the ISO/IEC/IEEE 29148:2018 requirement that requirements be traceable and verifiable, and standard RTM practice (forward and backward tracing).

## Intake
1. **What is being signed?** (BRD/scope baseline, design, UAT/acceptance, release go-live). Default: ask; each gate has its own package in `references/signoff-package.md`.
2. **Who signs, and with what authority?** Default: the Accountable role from the RACI; one accountable signer per artefact, others "reviewed".
3. **Where do the trace links live?** (spreadsheet, Jira/Azure links, test management tool). Default: export to the long CSV format in `examples/rtm.example.csv` and check with the script.
4. **Trace depth?** Default: requirement -> design ref -> build ref (story/ticket) -> test case -> result -> release. Regulated projects add source and risk IDs.
5. **Acceptance rule?** Default: all Must requirements verified (all linked tests pass); Should/Could failures allowed only as documented known issues with owner and date.
6. **Format of the signature?** Default: written approval (email or e-signature tool) referencing the document version; the method must be acceptable to the organisation; get legal/commercial review for contractual acceptance.

## Output levels
- `quick`: RTM CSV + script report + a three-line approval email.
- `standard` (default): RTM, coverage report, sign-off package (summary, scope, evidence, known issues, wording), status summary bullets.
- `detailed`: standard + per-release RTM views, conditional sign-off tracker, audit trail of versions and approvals.
- `expert`: detailed + impact-analysis use of the RTM for change requests, metrics (coverage trend, defect density per requirement), regulated-project evidence pack.
- Audience: `beginner` explains forward/backward tracing; `pro` terse; `client-ready` shows the summary and wording only.

## Workflow
1. **Start the RTM at requirements baseline,** not at test time. Columns (long form, one row per requirement-test link): `req_id, requirement, priority, source, design_ref, build_ref, test_id, test_status, release`. A requirement with several tests has several rows; a test without a requirement has a blank `req_id`.
2. **Forward trace** (requirement -> design -> build -> test -> release): proves everything asked for is delivered and verified. **Backward trace** (test/build -> requirement -> source/objective): proves nothing is built or tested without a reason (gold-plating, scope creep).
3. **Keep IDs stable** and fill links as artefacts are created: design ref at design review, build ref when the story is created, test IDs when test cases are written. Pull statuses from the test tool export; don't retype.
4. **Run the check** at every gate and before every status report:
   ```
   python3 scripts/rtm_check.py rtm.csv
   python3 scripts/rtm_check.py rtm.csv --release R1 --strict   # exit 1 if any gap
   ```
   It reports requirements with no test, orphan tests, failed/blocked tests per requirement, not-run tests, missing design/build refs, coverage and Must-verified percentages. Won't-have rows are excluded from coverage.
5. **Resolve every finding** before asking for sign-off: write the missing test, link or retire the orphan test, fix or log the defect, or record an accepted gap with the approver's agreement.
6. **Assemble the sign-off package** (`references/signoff-package.md`): what is being approved (artefact + version), scope summary, evidence (RTM report, test summary, rendered diagrams), known issues and deviations, open conditions, sign-off wording, signature block.
7. **Explain what sign-off means.** It means: the approver agrees this version is complete and correct enough to proceed to the next stage, and that later changes go through change control. It does not mean: the document is perfect, nobody can raise questions, or the approver accepts defects not listed.
8. **Conditional sign-off**: allowed when remaining items are small, listed and owned. Each condition gets an ID, owner, due date and how closure is verified; the next gate cannot pass with open conditions unless the approver extends them in writing. Never accept "approved subject to everything being fixed".
9. **Record** the approval (who by role, date, version, conditions) in the decision log; baseline the artefact; send a plain-bullet status summary.

## Quality bar
- [ ] RTM exists from requirements baseline and covers every in-scope requirement (BABOK v3: trace requirements).
- [ ] Forward coverage: every Must and Should has at least one test; report shows 100% for Musts or explicit accepted gaps.
- [ ] Backward coverage: zero orphan tests and zero build items without a requirement, or each justified.
- [ ] All Must requirements verified (all linked tests pass) before acceptance sign-off.
- [ ] Failed/blocked tests listed with defect IDs and a decision.
- [ ] Script output (command + result) attached to the package; no hand-counted coverage.
- [ ] Sign-off wording names the artefact and version, what approval means and doesn't, and the change-control route.
- [ ] One accountable approver per artefact (RACI); reviewers listed separately.
- [ ] Conditions have ID, owner, due date and verification method.
- [ ] Approval recorded in the decision log with version and date.

## Common mistakes
- **Building the RTM at the end.** It becomes a reverse-engineered formality that hides gaps. Fix: start at baseline, update at each step.
- **One row per requirement with "TC-1, TC-2, TC-3" in a cell.** Can't filter or count status per test. Fix: long format, one link per row.
- **Counting "has a test" as "verified".** A failed or never-run test is not evidence. Fix: report coverage and verified separately (the script does).
- **Ignoring orphan tests.** They signal undocumented scope or stale tests. Fix: link or retire.
- **Sign-off by email reply "looks fine" on an unnamed draft.** Nobody knows which version was approved. Fix: version in the subject and wording; attach or link the exact file.
- **Too many signers.** Ten approvers means nobody decides and approval takes weeks. Fix: one accountable signer; others review with a deadline.
- **Treating sign-off as a freeze on learning.** Stakeholders refuse to sign because they fear being locked in. Fix: explain change control; sign-off is a baseline, not a prison.
- **Open-ended conditional sign-off.** Conditions never close. Fix: IDs, owners, dates, verification, and a gate rule.

## Verify before done
1. `python3 -m py_compile scripts/rtm_check.py` passes.
2. Run on the real RTM and attach the output. Tested reference run: `python3 scripts/rtm_check.py examples/rtm.example.csv` -> `Requirements in scope: 6 (excluded as won't-have: 1)`, `Test coverage ... 5/6 = 83%`, `Must-have verified: 1/3 = 33%`, findings BR-004 no test, TC-099 orphan, BR-002 failed, BR-003 blocked, BR-005 not run, BR-007 no design_ref; `--strict` exits 1.
3. Every finding resolved or listed as a known issue/condition in the package.
4. Package checklist complete (version, wording, evidence, conditions, signer).
5. Status summary written as plain bullets.

## Handover
- `rtm.csv` and the `rtm_check.py` report for the gate
- `signoff-<artefact>-v<version>.md` package with wording and signature block
- `conditions-tracker.md` (if conditional)
- Decision log entry and baseline index update
- Client message as plain bullets: what is ready to approve, evidence summary, known issues, conditions, approval needed by date

## Examples
1. "Here's our test export and requirement list. Build an RTM and tell me what's not covered." -> Long-form RTM CSV, script report, list of gaps with proposed actions.
2. "Prepare the UAT sign-off pack for release 1. Two Should defects are still open." -> Package with coverage evidence, known issues, conditional sign-off with tracked conditions, wording.
3. "The client is nervous about signing the BRD. How do I word it?" -> Sign-off wording explaining what approval means and doesn't, change-control route, short approval email.
4. "Check this RTM before the go-live meeting." -> `--strict` run, findings, go/no-go input as bullets.

## References
- `references/rtm-guide.md` - RTM structure, trace types, coverage metrics, tool exports. Read when building or importing an RTM.
- `references/signoff-package.md` - package contents per gate, wording templates, conditional sign-off tracker, approval email.
- `scripts/rtm_check.py` - tested coverage checker; `examples/rtm.example.csv` - sample input with deliberate gaps.
- `references/sources.md` - URLs.
