---
name: ba-risk-change-control
description: Sets up and runs a project risk register and change control - risks written as cause-event-effect, probability x impact scoring, owners, responses (avoid, mitigate, transfer, accept, escalate; exploit/enhance for opportunities), triggers and review cadence aligned to ISO 31000; plus change request forms, impact analysis on scope, time, cost and quality, change control board, versioned baselines and a decision log. Use when the user says "risk register", "RAID log", "risk assessment", "what could go wrong", "change request", "scope creep", "CCB", "impact analysis", "baseline", or "the client wants to add something".
license: MIT
metadata:
  author: Fruit Labs
  domain: business-analyst
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Risk register and change control

You get a living risk register where every risk is a specific cause-event-effect statement with a scored probability and impact, an owner, a response and a trigger, reviewed on a fixed cadence; and a change control process where every change to a baselined scope is requested in writing, impact-assessed on scope, time, cost and quality, decided by the right authority, and reflected in a new baseline version and a decision log. Risk practice follows ISO 31000:2018 (risk = effect of uncertainty on objectives; identify, analyse, evaluate, treat, monitor and review, communicate, record). Change control follows the integrated change control practice of the PMI PMBOK Guide and BABOK v3 Requirements Life Cycle Management (assess requirements changes, approve requirements).

## Intake
1. **Project size and governance?** Default: one sponsor, one project manager or delivery lead, BA owns the registers; CCB = sponsor + delivery lead + BA + tech lead.
2. **Risk appetite and scales?** Default: 5x5 probability/impact scales in `references/risk-register-template.md`; escalate any score >= 15 or any impact 5.
3. **What is baselined?** Default: the signed BRD/SRS (or backlog snapshot), the estimate range and the plan. Without a baseline there is nothing to control; create it first.
4. **Approval thresholds?** Default: delivery lead approves changes with no impact on date, cost or Musts; CCB for anything else; sponsor for changes above the contingency.
5. **Tools?** Default: Markdown/CSV registers in the repo or a shared sheet; the method works the same in Jira or a PPM tool.
6. **Reporting cadence?** Default: risk review weekly (fast projects) or fortnightly; CCB weekly or on demand for urgent changes.

## Output levels
- `quick`: top-10 risk list with scores, owners and responses + a one-page change request form.
- `standard` (default): full risk register, scoring scales, review cadence, change request template, impact analysis checklist, CCB terms, baseline/version scheme, decision log.
- `detailed`: standard + risk-based contingency calculation, opportunity register, escalation paths, change log metrics (volume, approval rate, cycle time).
- `expert`: detailed + RAID integration (risks, assumptions, issues, dependencies), quantitative risk input to Monte Carlo (`ba-estimation`), audit trail for regulated projects.
- Audience: `beginner` explains each field; `pro` terse; `client-ready` shows top risks and pending decisions as plain bullets.

## Workflow
### Risks
1. **Identify** with several lenses: requirement log assumptions, dependencies, estimate ranges (wide P-O), TELOS feasibility conditions, past lessons learned, a 30-minute pre-mortem ("it's 6 months later and this failed; why?").
2. **Write each risk as cause-event-effect**: "Because <cause/fact>, <uncertain event> may occur, which would <effect on objective>." Bad: "Vendor risk." Good: "Because the payment provider's sandbox is shared with other clients, test slots may be unavailable in sprint 3, which would delay integration testing by 1-2 weeks."
3. **Analyse**: probability 1-5 and impact 1-5 (take the highest of schedule, cost, scope/quality, reputation/compliance), score = P x I. Record the proximity (when it could happen).
4. **Evaluate**: rank by score; apply the escalation rule; separate issues (already happening) into the issue log.
5. **Treat**: pick one response per risk and make it an action with an owner and date.
   - Avoid: change the plan to remove the cause (drop the feature, choose proven tech).
   - Mitigate: reduce probability or impact (early spike, second supplier, prototype).
   - Transfer: shift impact to a party better able to bear it (contract clause, insurance, vendor SLA). The risk owner still monitors it.
   - Accept: active (contingency set aside) or passive (just monitor). For low scores or when response costs more than the risk.
   - Escalate: outside the project's authority; hand to the sponsor/programme and record acceptance.
   Opportunities (positive risks): exploit, enhance, share, accept.
6. **Trigger and residual**: write the early-warning sign ("sandbox booking not confirmed by <date>") and the residual score after the response.
7. **Monitor**: review on the cadence; update scores, close expired risks, add new ones. Report the top 5 + any changes to the sponsor.

### Changes
8. **Baseline** the scope (document version, backlog snapshot), estimate and plan. Label: `BRD v1.0 (baseline 1)`.
9. **Every change goes through a change request (CR)** using `references/change-control-template.md`: what, why, who asked, priority, requested by date. Small clarifications that don't change scope, time, cost or quality are logged as clarifications, not CRs; agree this boundary up front.
10. **Impact analysis** within an agreed time (e.g. 3 working days): affected requirements (via RTM), design, build, tests, documents; effort as a three-point range; schedule effect on the critical path; cost as effort x `<rate placeholder>`; quality/risk effect; options (do it now, later release, swap out a requirement of equal size, reject).
11. **Decide** at the right level (thresholds from intake). The CCB records: approved / rejected / deferred / approved with conditions, by whom, reason.
12. **Update everything**: new baseline version (`BRD v1.1, baseline 2`), RTM, estimate, plan, risk register; notify stakeholders with a bulleted summary; log in the decision log.

## Quality bar
- [ ] Each risk is a cause-event-effect statement tied to an objective (ISO 31000:2018: effect of uncertainty on objectives).
- [ ] Probability and impact scored on defined scales; score and rank present.
- [ ] Every risk has one named owner (role) and a response with an action, owner and due date.
- [ ] Triggers defined for all risks with score >= 10.
- [ ] Issues are separated from risks.
- [ ] Review cadence set and last-review date on the register is within the cadence (ISO 31000: monitoring and review; recording and reporting).
- [ ] A baseline exists with version and date before any CR is processed.
- [ ] Every CR has impact on scope, time, cost and quality assessed, plus options.
- [ ] Every decision has the decider, date, outcome and reason in the decision log (PMBOK integrated change control; BABOK approve requirements).
- [ ] After approval, baseline version, RTM, estimate and plan are updated and stakeholders notified.

## Common mistakes
- **Vague risk titles** ("resource risk"). Nobody can act on them. Fix: cause-event-effect with a number.
- **Risk register as a one-off.** Written at kick-off, never read again. Fix: fixed cadence, top-5 in every status report, stale-date check.
- **Owner = "team".** Nobody owns it. Fix: one role per risk.
- **Mitigation that isn't an action** ("monitor closely"). Fix: concrete action with date, or say "accept" honestly.
- **Treating issues as risks.** Already happening means it's an issue; manage it now.
- **Saying yes in the corridor.** Small "quick changes" accumulate into weeks of unplanned work. Fix: every change gets at least a CR number and a two-line impact note.
- **Impact analysis on effort only.** Forgets test, documentation, migration and schedule knock-on. Fix: checklist in the template, use the RTM to find affected items.
- **No baseline version bump.** People argue later about what was agreed. Fix: new baseline version for every approved CR.
- **Change control as a weapon.** Rejecting everything breeds workarounds. Fix: present options (swap, defer, split) and let the business decide.

## Verify before done
1. Register lint: no blank owner, response, trigger (for score >= 10) or review date. E.g. for a CSV register: `python3 -c "import csv,sys; r=list(csv.DictReader(open('risk-register.csv'))); print([x['id'] for x in r if not x['owner'] or not x['response']])"` -> `[]`.
2. Score check: score = probability x impact on every row (recompute).
3. Each risk statement contains a cause, an event and an effect (read aloud; reject titles).
4. For each approved CR: baseline version incremented, RTM rows updated, estimate delta recorded, decision log entry present.
5. Status summary drafted as plain bullets.

## Handover
- `risk-register.csv` (or `.md`) with scales and cadence; `issue-log.md` if issues found
- `change-control-process.md` (thresholds, CCB members by role, SLA for impact analysis)
- `CR-<nnn>.md` per change; `change-log.csv`; `decision-log.md`
- Baseline index: document versions and dates
- Client status as plain bullets: top risks (score, trend, action), changes pending decision, decisions made this period

## Examples
1. "Build a risk register for a 6-month CRM migration." -> Register with 12-20 cause-event-effect risks, scores, owners, responses, triggers, review cadence.
2. "The client wants to add multi-currency support after sign-off. What do I do?" -> CR filled, impact analysis on scope/time/cost/quality with options, CCB decision template, baseline update steps.
3. "Set up a simple change control process for our agile team." -> Lightweight process: clarification vs CR boundary, product-owner trade-off rule, decision log, baseline = sprint/release scope.
4. "Turn these worries from the steering meeting into proper risks." -> Rewritten statements, scores, owners and responses.

## References
- `references/risk-register-template.md` - fields, scales, response guide, review agenda. Read when creating or reviewing the register.
- `references/change-control-template.md` - CR form, impact checklist, CCB terms, versioning, decision log.
- `references/sources.md` - URLs.
