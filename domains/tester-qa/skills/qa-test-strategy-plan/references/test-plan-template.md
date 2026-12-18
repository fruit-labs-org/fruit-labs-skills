# Test plan template (aligned with ISO/IEC/IEEE 29119-3:2021)

Fill each section; delete hints. Keep it short. Anything unknown goes under §14 as an open question.

## 0. Document control
- Project / release: `<product> <version>`
- Version of this plan, date, author role
- Approval: role, date, decision (approved / changes requested)

## 1. Context and scope
- Test items (components, versions, URLs: `https://staging.example.com`)
- In scope: features and quality characteristics
- Out of scope, each with a reason
- Test basis: requirement docs, stories, designs, API specs (links)

## 2. Assumptions and constraints
Dates, budget in hours, people, environment limits, third-party sandbox limits.

## 3. Stakeholders and roles (RACI)
| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Plan | Test lead | Product owner | Dev lead | Team |
| Unit tests | Developers | Dev lead | Test lead | |
| System/E2E | Testers | Test lead | Developers | PO |
| UAT | Business users | PO | Test lead | Client |
| Go/no-go | | PO | Test lead, Dev lead, Ops | Client |

## 4. Communication
Channels, daily/weekly status cadence, defect triage cadence (see qa-bug-reports-triage).

## 5. Risk register
| ID | Area | Risk | L (1–3) | I (1–3) | Score | Mitigation (test types) | Owner |
|---|---|---|---|---|---|---|---|

Also list project risks (late builds, environment instability) separately from product risks.

## 6. Test strategy for this project
Matrix: rows = feature areas, columns = test levels/types.
| Area (score) | Unit | API/integration | E2E | Exploratory | A11y | Perf | Security | Compat | UAT |
|---|---|---|---|---|---|---|---|---|---|

- Test design techniques per level (see qa-test-case-design)
- Automation: what is automated, where it runs (CI on every PR, nightly)
- Regression approach: full suite vs risk-selected
- Defect management: tool, severity/priority scale, SLA per severity

## 7. Test deliverables
Test cases, automation code, test data scripts, execution logs, defect reports, status reports, test completion report.

## 8. Entry criteria
- Build deployed to `<env>` and version recorded
- Smoke suite green
- Test data loaded; accounts available (credentials in secret store, referenced by name only, e.g. `E2E_USER_EMAIL`)
- No open blocker preventing execution

## 9. Exit criteria (release readiness)
- 100% of risk ≥ 6 test cases executed; ≥ 95% of all planned cases executed
- 0 open Critical/High defects, or each accepted in writing with a workaround
- Automated regression pass rate ≥ 98%, every failure triaged
- WCAG 2.2 AA: 0 automated violations on key pages + manual checklist done
- Performance: agreed p95 latency and error-rate thresholds met in staging
- Security: no unresolved High from dependency audit and ZAP baseline
- Suspension criteria: stop testing if smoke fails or > 30% of cases are blocked; resume when fixed

## 10. Environments and test data
| Env | URL | Purpose | Data | Owner | Refresh |
|---|---|---|---|---|---|
Data: synthetic or masked; how it is created (seed script name), reset between runs.

## 11. Schedule
Milestones: plan approved, test design complete, execution start, feature freeze, regression, go/no-go, release, post-release watch.

## 12. Status report format (paste-ready bulleted list)
- Release: `<version>` on `<env>`, report date
- Progress: executed X / planned Y (Z%), passed A, failed B, blocked C
- Defects: open Critical n, High n, Medium n; fixed this week n
- Top risks now: ...
- Blockers and who must act: ...
- Forecast vs exit criteria: on track / at risk (why)

## 13. Test completion report (at end)
Summary, deviations from plan, exit-criteria result per item, residual risks accepted (by whom), lessons learned.

## 14. Open questions
