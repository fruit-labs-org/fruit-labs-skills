---
name: trainer-project-planning-session
description: Runs a project planning session with a client and produces a signed-off plan document. It takes requirements through MoSCoW and user stories, a stack choice decision guide, a timeline with milestones and buffers, an effort-based cost plan (three-point/PERT estimates in hours × a rate placeholder, with contingency), and a risk register. Use when the user says "plan this project", "scope and estimate", "how long will it take", "project plan for the client", "MoSCoW", "PERT estimate", "three-point estimate", "milestones and timeline", "which stack should we use", "statement of work outline" or "planning workshop".
license: MIT
metadata:
  author: Fruit Labs
  domain: trainer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Project planning session

You get a plan the client can sign. It contains prioritised requirements (MoSCoW plus user stories with acceptance criteria), a reasoned stack choice, a three-point estimate in hours with an explicit confidence level and contingency, a milestone timeline with buffers, a risk register, and a one-page summary of what is in and out of scope. The standard: every hour traces to a task, every task to a requirement, Must-haves fit within about 60 % of the effort (DSDM guidance), and the client has agreed in writing to scope, assumptions and change control.

## Intake

Ask only what changes the plan. Use the defaults when told "you decide".

1. **What is being built, for whom, and the business goal?** Default: take it from the consultation summary (`trainer-consultation-session`) if one exists.
2. **Fixed date, fixed scope, or fixed effort?** Default: fixed date + fixed effort, flexible scope (DSDM style). Scope flexes through Should/Could items.
3. **Team and availability?** Default: 1 developer/creator at 25 productive hours a week, plus 2 h a week of client time for reviews.
4. **Constraints on stack or hosting?** Default: none; pick with `references/stack-decision-guide.md`.
5. **Confidence level to commit to?** Default: P80 for client quotes, P50 for internal planning only.
6. **Session format?** Default: one 2–3 h workshop (or two 90 min sessions), then the plan doc within 3 working days.
7. **Rate model?** Default: none in the doc. Cost lines read `hours × <rate>`; the user fills in the rate.

## Output levels

| Level | You deliver |
|---|---|
| quick | Requirement list with MoSCoW, single-range estimate per feature, milestone list |
| standard (default) | Workshop agenda, user stories with acceptance criteria, stack decision, PERT estimate via script, timeline with buffers, top-10 risk register, plan doc |
| detailed | + work breakdown per phase, dependencies, weekly capacity plan, RACI, change-control process, acceptance test plan |
| expert | + estimate calibration against past projects, Monte-Carlo-style sensitivity (re-run at P50/P80/P95 and with Could items excluded), staged release plan, contract-schedule outline for legal review |

Audience switch: `beginner` (explains MoSCoW, PERT and buffers as you go), `pro` (tables only), `client-ready` (clean plan doc with `<brand>` placeholders; internal estimates and notes removed).

## Workflow

1. **Prepare (before the session).** Read the consultation summary and any brief. Draft a first requirement list and a question list. Send the agenda (`references/plan-doc-template.md` has a workshop agenda).
2. **Requirements (session, 45 min).**
   - List the users (roles) and their top jobs.
   - Write user stories: "As a <role>, I want <capability>, so that <benefit>". Add 2–5 acceptance criteria each (Given/When/Then for the critical ones).
   - Capture non-functional needs: performance, accessibility (WCAG 2.2 AA by default for web), security, privacy/data protection, hosting, browsers/devices, languages.
   - Guide: `references/requirements-and-moscow.md`.
3. **Prioritise with MoSCoW (session, 30 min).**
   - Must = the minimum usable subset; without it the release is pointless.
   - Should = important, with a workaround available.
   - Could = nice to have; the contingency pool.
   - Won't (this time) = recorded and out of scope.
   - Target split by effort: Must ≤ ~60 %, Could ~20 %. If Must > 60 %, challenge each Must with "would you cancel the launch without it?".
4. **Choose the stack (session or after, 20 min).** Use the decision guide in `references/stack-decision-guide.md`. Record the choice as a short decision record: context, options, decision, consequences.
5. **Estimate (after the session).**
   - Break each story into tasks of 2–16 h. Split anything over 16 h.
   - For each task, give optimistic (O), most likely (M) and pessimistic (P) hours. Ask the person doing the work, not the salesperson.
   - Add the non-build tasks people forget: project management (~10–15 % of build), QA/test, UAT fixes, deployment, handover/training, content entry.
   - Put them in `tasks.csv` (`task,optimistic,likely,pessimistic,phase,moscow`) and run:
     ```bash
     python3 scripts/pert_estimate.py tasks.csv --target 80 --exclude-moscow W --reserve-pct 10
     python3 scripts/pert_estimate.py tasks.csv --target 80 --exclude-moscow C,W --format md
     ```
   - The script prints E = (O+4M+P)/6 per task, the total, P50–P95, and the contingency to the target. The cost line is hours × `<rate>`.
   - Details and pitfalls: `references/estimation-and-timeline.md`.
6. **Timeline.**
   - Convert hours to weeks with real capacity: weeks = hours ÷ productive hours a week. Never use 40.
   - Order the phases by dependency.
   - Set milestones that end in something the client can see and approve: discovery sign-off, design sign-off, beta, UAT done, launch.
   - Add buffers: a feedback buffer after each client review (2–5 working days), and a project buffer before launch.
   - Mark public holidays and client blackout dates.
7. **Risks.** Fill the register in `references/plan-doc-template.md`: risk, likelihood, impact, owner, mitigation, trigger. Always consider these: slow client feedback, unclear content ownership, third-party API or account access, store or platform review, scope creep, key-person absence.
8. **Write the plan doc** from `references/plan-doc-template.md`. Include scope in and out, assumptions, the estimate at the stated confidence, the timeline, risks, change control (every change gets an impact note in hours and days before work starts), and acceptance criteria.
9. **Review and sign-off.** Walk the client through it in a 30-min call. Record their decisions, update the doc, then get written approval (signature or a clear email "approved"). Contract terms are for the user's legal adviser; this skill gives the structure only.

## Quality bar

- [ ] Every Must/Should story has acceptance criteria; every task links to a story or an overhead line
- [ ] MoSCoW split checked: Must ≤ ~60 % of expected effort (or the deviation is justified), Could ≥ ~15–20 %
- [ ] Won't-have items are listed in the doc (prevents quiet scope return)
- [ ] All tasks have O ≤ M ≤ P, and none is larger than 16 h most-likely
- [ ] The estimate states its confidence level (e.g. "P80") and shows expected + contingency separately
- [ ] Overheads are included: PM, QA, UAT fixes, deployment, handover
- [ ] Timeline uses real weekly capacity and has review buffers plus a project buffer
- [ ] Each milestone ends in an approvable deliverable with a date
- [ ] Risk register has ≥ 6 risks with owner, mitigation and trigger
- [ ] Stack decision record exists with at least two options compared
- [ ] Change-control rule written; assumptions listed
- [ ] No prices or rates in the doc; cost lines are `hours × <rate>`
- [ ] Contract/legal wording flagged for professional review

## Common mistakes

- **Summing most-likely values.** Real tasks overrun more often than they underrun, so the M sum is too low. Fix: use PERT expected values and quote at P80 (the script shows the gap).
- **Trusting the independent-task maths too much.** Root-sum-of-squares gives a small contingency because it assumes overruns cancel out. Shared risks such as slow feedback or vague scope don't cancel. Fix: add a risk reserve (`--reserve-pct 10–20`) linked to named risks.
- **Everything is a Must.** Then there is no room to flex, and the date slips. Fix: enforce ~60 % Must, and use the "cancel the launch?" test.
- **40-hour weeks.** Meetings, email and context switching eat the time. Fix: plan with 20–30 productive hours a week per person.
- **No client-time budget.** Approvals take weeks. Fix: name the client reviewer, put review windows in the timeline, and state that delays move the date.
- **Estimating in the room under pressure.** Fix: in the session, give ranges only; the firm estimate comes after the breakdown.
- **Stack by fashion.** Fix: decide on team skill, hosting constraints, client maintenance ability, and ecosystem maturity (decision guide).
- **No Won't list.** Features come back as "we assumed". Fix: write them down, and get them signed.

## Verify before done

1. Run the estimator and paste the output into the plan's appendix:
   `python3 scripts/pert_estimate.py tasks.csv --target 80 --exclude-moscow W`
   It must exit 0. If it errors on a row, fix the O/M/P values.
2. Check the MoSCoW split from the "By MoSCoW" block: Must ÷ total expected ≤ ~0.6, or a justification is written.
3. Recompute the timeline: total plan hours ÷ weekly capacity + buffers = the end date in the plan.
4. Trace three random tasks to their story and acceptance criteria.
5. Run the privacy check: `grep -nE '[$€£¥]|\b(USD|EUR|GBP|INR|MYR|rupees?|ringgit)\b' plan.md` must be empty, unless the user supplied the rates.
6. Show the user the plan and the estimate before it goes to the client.

## Handover

- `plan.md` (client-facing; also export to PDF if asked)
- `requirements.md` (stories, acceptance criteria, MoSCoW, Won't list)
- `tasks.csv` + the estimator output (`estimate.txt`)
- `decisions/0001-stack.md` (decision record)
- `risks.md` (register)
- Signed-off approval (email or signature) stored with the project; `MEMORY.md` updated with the baseline

## Examples

1. "Run a planning session for a booking web app for a physio clinic: they want online booking, reminders and an admin panel by March." → Agenda, stories with criteria, MoSCoW, stack decision, `tasks.csv`, P80 estimate in hours, timeline with buffers, risks, plan doc.
2. "Here's my task list with best/likely/worst hours. Give me a PERT estimate at 90 % confidence and tell me how much contingency to add." → Script run with `--target 90`, totals and contingency explained, cost line as hours × `<rate>`.
3. "Should we build this client's internal tool in Next.js, Django or a no-code tool? Make a decision record." → Decision guide applied, comparison table, decision record with consequences.
4. "Client-ready plan doc for a 6-week brand video series: 8 videos, scripting to delivery." → Creative-project plan with per-video tasks, review rounds and buffers, risks (talent, locations, approvals).

## References

- `references/requirements-and-moscow.md`: user stories, acceptance criteria, non-functional checklist, MoSCoW rules and facilitation. Read at steps 2–3.
- `references/stack-decision-guide.md`: when to choose which kind of stack; decision record template. Read at step 4.
- `references/estimation-and-timeline.md`: PERT maths, confidence levels, contingency vs reserve, capacity, buffers, calibration. Read at steps 5–6.
- `references/plan-doc-template.md`: workshop agenda, plan document, risk register, change control and sign-off. Read at steps 1, 7–9.
- `scripts/pert_estimate.py`: estimator (hours only); sample `examples/tasks.csv` and `examples/sample-output.txt`.
- `references/sources.md`: sources for MoSCoW, PERT and three-point estimation.
