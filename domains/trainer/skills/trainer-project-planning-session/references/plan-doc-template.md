# Planning workshop agenda, plan document, risk register, sign-off

## Workshop agenda (2.5 h)

| Min | Block | Output |
|---|---|---|
| 0–10 | Goal, success measures, timebox (date/effort) | Agreed goal statement |
| 10–55 | Users, jobs, user stories | Story list |
| 55–65 | Break | |
| 65–95 | MoSCoW (cancel test) | Prioritised list, Won't list |
| 95–115 | Non-functionals + constraints + stack options | Checklist, shortlisted options |
| 115–135 | Risks brainstorm (what could stop us?) | Raw risk list |
| 135–150 | Next steps: who sends what by when | Plan doc date |

Online: use a shared board or doc; one person edits; cameras on for prioritisation.

## Plan document (plan.md)

```markdown
# <Project>: project plan
Version <x.y> · Date <date> · Prepared by <brand> for <client>

## 1. Goal and success measures
<goal> · Success = <measurable outcomes>

## 2. Scope
### In scope (by MoSCoW)
- Must: R01, R02 …
- Should: …
- Could: … (delivered if time allows; first to drop)
### Out of scope (Won't this time)
- …

## 3. Approach and stack
<summary of decision record 0001>

## 4. Estimate
- Expected effort: <ΣE> h
- Committed at P80: <commit> h (contingency <c> h)
- Risk reserve: <r> h for <named risks>
- **Plan total: <total> h**; cost = plan total × <rate>
- Excluding Could-haves: <total excl. C> h
_Estimates are three-point (PERT). See appendix A for the task list._

## 5. Timeline
| Milestone | Deliverable | Target date | Client approval by |
|---|---|---|---|
Buffers: review buffers after M1, M2, M4; project buffer <n> days before launch.

## 6. Roles
| Role | Who (role, not name, in templates) | Time per week |
|---|---|---|
| Client approver | | 2 h |
| Delivery lead | | |

## 7. Assumptions
- Client provides content/assets by <date>
- Feedback within <n> working days of each review
- Access to <accounts/APIs> by <date>

## 8. Risks
See the risk register (top 6 shown).

## 9. Change control
Any change to scope gets a written impact note (hours, days, MoSCoW swap option) before work starts. Work begins after written approval.

## 10. Acceptance
A milestone is accepted when its acceptance criteria pass and the client approver confirms in writing, or after <n> working days without reported defects.

## 11. Sign-off
Approved by (client): ______  Date: ____
Approved by (<brand>): ______  Date: ____

_This plan is not a contract. Commercial and legal terms belong in a separate agreement reviewed by a qualified professional._

## Appendix A: task estimate
<script output>
```

## Risk register (risks.md)

| ID | Risk | Likelihood (1–5) | Impact (1–5) | Score | Owner | Mitigation | Trigger / early warning |
|---|---|---|---|---|---|---|---|
| K1 | Client feedback slower than planned | 3 | 4 | 12 | Client approver | Review windows in calendar; delay moves date (assumption 2) | No reply after 3 days |
| K2 | Content not ready | 4 | 3 | 12 | Client | Content deadline at M2; placeholder plan | Missed content date |
| K3 | Third-party API/account access late | 3 | 4 | 12 | Delivery lead | Request access at kickoff | No access by week 1 |
| K4 | Scope creep via "small" changes | 4 | 3 | 12 | Delivery lead | Change control, Could pool | Change requests without notes |
| K5 | Key person unavailable | 2 | 4 | 8 | Studio | Docs in repo, AGENTS.md/MEMORY.md | Leave announced |
| K6 | Store/platform review rejection | 2 | 4 | 8 | Delivery lead | Pre-check against store rules; buffer | First submission feedback |

Score = likelihood × impact. Review the top 5 at every status meeting.

## Sign-off email (when there's no signature tool)

```
Subject: Plan approval: <project> v<x.y>

Please reply "Approved" to confirm the attached plan v<x.y>: scope (incl. the Won't list),
assumptions, the estimate at P80 and the timeline. Work on M2 starts after approval.
```
