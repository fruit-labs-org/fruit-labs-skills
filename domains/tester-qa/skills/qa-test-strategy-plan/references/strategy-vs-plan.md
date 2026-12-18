# Test strategy vs test plan

| | Test strategy | Test plan |
|---|---|---|
| Question it answers | How do we test, in general? | What, when, who and where for this release? |
| Scope | Organisation, product line or programme | One project, release or test level |
| Lifetime | Months to years; revised rarely | One release; revised as the project changes |
| Owner | QA lead / head of engineering | Test lead of the project |
| ISO/IEC/IEEE 29119-3 home | Organizational Test Strategy (organizational process) | Test Plan, which contains a project test strategy section |
| Contents | Risk method, test levels/types used, automation approach, tooling, standards, defect process, metrics, entry/exit defaults | Scope, risks for this release, test items, approach chosen from the strategy, environments, data, schedule, roles, exit criteria, deliverables |

## Decision guide
- **One product, one small team**: write only a test plan, with a "Strategy" section of half a page.
- **Several teams or products, or an agency running many client projects**: write one strategy, then a short plan per project that references it and lists only deviations.
- **Regulated work (medical, finance, public sector)**: both, formally versioned, with approval records. Get the domain's regulatory reviewer to check them.
- **Agile teams**: the strategy lives in the team's working agreement or wiki. The "plan" for each release can be a one-pager plus the risk register. Don't produce documents nobody reads; produce decisions people can approve.

## What reviewers actually check
1. Is every high risk covered by a test, with an owner?
2. Can we tell, on release day, whether exit criteria are met?
3. Is anything important out of scope without anyone noticing?
