# Sign-off package

## Gates and what each needs
| Gate | Artefact | Evidence | Typical signer (Accountable) |
|---|---|---|---|
| Scope / requirements | BRD or SRS vX.Y | Review log, open questions closed or listed, 29148 review done | Sponsor / business owner |
| Design | Design spec, process to-be | Trace from requirements to design (no untraced requirement) | Product owner + tech authority |
| Estimate / plan | Estimate range + plan | Script output, assumptions, exclusions | Sponsor |
| UAT / acceptance | Release candidate | RTM report, test summary, known issues | Business owner |
| Go-live | Release | Acceptance signed, deployment and rollback plan, support ready | Sponsor / service owner |

## Package contents
1. Cover: artefact name, version, date, gate, decision requested by date
2. Summary (5-8 bullets): what it covers, what changed since last version
3. Scope: in / out (reference the baseline)
4. Evidence: rtm_check.py output, test summary, rendered diagrams, review log
5. Known issues and deviations: ID, description, severity, workaround, owner, target date
6. Conditions (if conditional): see tracker
7. Sign-off wording and signature block
8. Change history

## Sign-off wording (requirements baseline)
```
By approving <artefact> version <x.y> dated <date>, I confirm that:
- it describes the business needs for <scope> as I understand them today, completely and
  correctly enough for the team to proceed to <next stage>;
- the out-of-scope items listed in section <n> are excluded;
- changes after this approval will be handled through the agreed change control process
  and may affect time and cost.
This approval does not mean that the document is free of all errors, that no further
questions will arise, or that later changes are refused.
Approved by (role): ________  Date: ________  Conditions: none / see C-01..C-nn
```

## Sign-off wording (UAT / acceptance)
```
I accept release <id> for <scope> based on the evidence attached (RTM report dated <date>,
test summary <id>). All Must requirements are verified. The known issues listed in
section <n> are accepted with the stated workarounds and target dates.
Acceptance does not waive defects that were not known at the time of acceptance; these
will be handled under the agreed warranty/support terms.
Accepted by (role): ________  Date: ________
```
Contractual acceptance has legal effect: have the commercial/legal owner review the wording. This template is structure, not legal advice.

## Conditional sign-off tracker
| ID | Condition | Owner (role) | Due | Verification | Status |
|---|---|---|---|---|---|
| C-01 | Fix defect D-112 (Should) and retest TC-010 | Dev lead | <date> | TC-010 pass in test cycle 3 | open |
Rules: conditions must be specific, few (rule of thumb: <= 5), owned and dated. The next gate checks the tracker; open conditions block it unless the approver extends them in writing.

## Approval email (pasteable)
```
Subject: Approval requested: <artefact> v<x.y> by <date>

- What: <artefact> v<x.y> (link)
- Why now: needed to start <next stage> on <date>
- Evidence: coverage <n>%, Musts verified <n>%, known issues <n> (listed in section <n>)
- What approval means: baseline for <next stage>; later changes via change control
- Please reply "Approved" or "Approved with conditions: ..." by <date>
```

## After approval
- Mark the artefact version as baselined (read-only).
- Log the decision (who by role, date, version, conditions).
- Send a bulleted confirmation to stakeholders.
