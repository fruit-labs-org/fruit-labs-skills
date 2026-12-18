# Change control templates

## Clarification vs change (agree at kick-off)
- Clarification: makes an existing requirement precise without adding behaviour, effort beyond agreed tolerance, or changing a Must. Logged in the requirement log.
- Change: adds, removes or alters behaviour, data, NFR target, interface, deadline or budget; or uses contingency. Needs a CR.
- Agile variant: within a release, the product owner can swap equal-sized backlog items freely (logged); anything that changes the release goal, date or budget is a CR.

## Change request form
```
CR-<nnn>   Title:
Requested by (role):        Date raised:        Needed by:
Description of the change:
Reason / business value:
Priority (MoSCoW) and consequence of not doing it:
Affected baseline: <BRD v1.0 / backlog snapshot / plan v2>
Related requirement IDs:
Attachments:
---- Impact analysis (by BA + delivery team) ----
Scope: requirements added/changed/removed (IDs via RTM)
Design and build: components affected
Tests: test cases added/changed, regression scope
Data/migration, documentation, training:
Effort: O / M / P person-days -> expected, P80 (run pert_estimate.py)
Schedule: effect on critical path and milestones
Cost: effort x <rate placeholder> + <non-labour placeholder>
Quality and risk: new or changed risks (R-IDs), NFR impact
Options:
  A. Do now (impact above)
  B. Defer to release <n>
  C. Swap with <requirement IDs of equal size>
  D. Reject
Recommendation:
---- Decision ----
Decision: approved / approved with conditions / deferred / rejected
Decided by (role/CCB):     Date:     Reason:
Baseline updated to:       RTM updated: yes/no    Estimate/plan updated: yes/no
```

## Impact checklist (don't skip)
- [ ] Requirements and acceptance criteria
- [ ] Process maps and business rules
- [ ] Design, data model, interfaces with other systems
- [ ] Code/configuration
- [ ] Test cases, test data, regression, performance and security tests
- [ ] Data migration and reports
- [ ] Documentation, training, support handover
- [ ] Schedule (critical path), resources, contingency remaining
- [ ] Risks and dependencies
- [ ] Contract/commercial terms (flag for the commercial owner)

## Change control board (CCB)
- Members by role: sponsor (chair, final say), delivery lead, BA, technical lead, test lead; client product owner for client projects.
- Quorum: chair + delivery lead + one of BA/tech lead.
- Cadence: weekly or on demand for urgent CRs; decisions within an agreed time (e.g. 5 working days after impact analysis).
- Delegation thresholds: e.g. delivery lead approves CRs with zero date/cost impact using contingency < 2 days; CCB above; sponsor beyond remaining contingency.

## Baseline versioning
- Major.minor: `v1.0` first signed baseline; `v1.1` approved CR(s); `v2.0` major re-plan.
- Keep each signed version read-only; changes only in the next version with a change history line: `| v1.1 | date | CR-004, CR-006 approved | BA |`.
- Baseline index: list of baselined artefacts with current version and date.

## Change log (CSV columns)
`cr_id,title,raised,requested_by_role,priority,effort_p50,effort_p80,schedule_impact_days,decision,decided_by,decision_date,baseline_after`

## Decision log
| ID | Date | Decision | Options considered | Decided by (role) | Reason | Impact | Related CR/R |
|---|---|---|---|---|---|---|---|

## Notification (pasteable bullets)
- CR-<n> <title>: approved with conditions on <date> by <role>
- Impact: +<x>-<y> person-days, milestone <m> moves <n> days / no date change
- New baseline: BRD v1.1; RTM and plan updated
- Action needed: <who> <what> by <date>
