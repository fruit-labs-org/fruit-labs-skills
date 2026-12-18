---
name: ba-requirements-elicitation
description: Plans and runs requirement gathering the way a senior business analyst does - stakeholder map (power/interest grid, RACI), interview guide and question banks, workshops, observation and document analysis, then turns raw notes into a clean requirement log, resolves conflicts and confirms understanding. Use when the user says "gather requirements", "stakeholder interview", "discovery session", "requirements workshop", "what should I ask the client", "elicitation plan", "turn these meeting notes into requirements", or "who are the stakeholders".
license: MIT
metadata:
  author: Fruit Labs
  domain: business-analyst
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Requirements elicitation and stakeholder interviews

You get an elicitation plan, a stakeholder map, ready-to-run interview or workshop guides, and a requirement log built from the notes, with every item traced to a source and confirmed back to the stakeholder. The method follows the BABOK Guide v3 knowledge areas Elicitation and Collaboration (prepare, conduct, confirm, communicate, manage stakeholder collaboration) and Business Analysis Planning and Monitoring (stakeholder engagement). Requirement wording is checked against ISO/IEC/IEEE 29148:2018 characteristics before anything leaves the log.

## Intake
Ask only what changes the plan. Offer the default so the user can say "you decide".
1. **What decision or change is this for?** (new system, process change, replacement, compliance fix). Default: treat as a new or changed software solution and elicit business, stakeholder and solution requirements.
2. **Who can we reach, and how much time do they have?** Default: 45-60 min interviews with 1 sponsor, 1-2 process owners, 2-3 end users; one 2-3 h workshop after interviews.
3. **What already exists?** (procedures, old specs, reports, screenshots, tickets, contracts). Default: ask for every artefact first and do document analysis before any interview.
4. **Remote or in person, and can we watch the work?** Default: remote interviews plus one observation (screen-share job shadowing) of the busiest role.
5. **Sensitivities?** (politics, layoffs, regulated data). Default: treat notes as confidential, anonymise quotes by role, never record without consent.
6. **Output format?** Default: requirement log CSV/table plus a bulleted summary for the client.

## Output levels
- `quick`: stakeholder list with power/interest quadrant + one interview guide (10-15 questions).
- `standard` (default): elicitation plan, stakeholder map + RACI, interview guide per role, workshop agenda, requirement log template, confirmation email draft.
- `detailed`: standard + question banks per area, observation checklist, document-analysis worksheet, conflict log, playback deck outline.
- `expert`: detailed + elicitation risk plan (unavailable SMEs, conflicting sponsors), BABOK technique selection rationale, metrics (open questions, confirmation rate, churn).
- Audience: `beginner` explains each technique in one line; `pro` is terse checklists; `client-ready` removes internal notes and uses plain bullets.

## Workflow
1. **Frame the problem before any meeting.** Write one paragraph: current problem, desired outcome, scope boundary, known constraints. Use BACCM (Change, Need, Solution, Stakeholder, Value, Context) as the checklist. If you cannot write it, your first interview is with the sponsor.
2. **Document analysis first.** Read what exists. Fill `references/techniques.md` > Document analysis worksheet: source, date, owner, what it says, what is stale. Every interview question you can answer from a document is a question you don't waste a stakeholder's time on.
3. **Stakeholder map.** List every role that pays, uses, approves, operates, supports, is affected, or can block (legal, security, finance, data owners). Place on the power/interest grid: high power + high interest = manage closely (interview + workshop + approve); high power + low interest = keep satisfied (short briefing, decisions only); low power + high interest = keep informed (users: interview/observe, they know the real process); low/low = monitor. Build a RACI per deliverable with exactly one A per row.
4. **Pick techniques per stakeholder.** Decision guide:
   - Interview: individual goals, politics, tacit knowledge. 1:1 or 1:2 max.
   - Workshop: cross-team agreement, prioritisation, process walk-through. 5-9 participants, a facilitator and a separate scribe.
   - Observation / job shadowing: when users say "it's simple" or the process has workarounds. Always do at least one.
   - Survey: many users, closed questions, after you know what to ask.
   - Prototype / wireframe: users can't describe it but will recognise it.
   - Document and data analysis: legacy rules, reports, regulations.
5. **Prepare the guide.** Use `references/interview-guide.md`. Send the 3-5 topic headings (not all questions) 24-48 h before. Pick 10-15 questions from `references/question-bank.md`; order: context -> current process -> pains -> goals and success measures -> rules and exceptions -> data -> constraints -> close.
6. **Conduct.** Open with purpose and how notes will be used. Ask open questions, then funnel to specifics ("walk me through the last time you did X"). Ask for numbers (volumes, frequency, time taken, error rate). Capture verbatim quotes for pains. Park solution debates in a "solutions parking lot" - record the need behind them. Close with: "What did I not ask that I should have?" and "Who else should I talk to?"
7. **Notes -> requirement log within 24 h.** Turn notes into atomic statements. One row per need. Fields (see `examples/requirement-log.example.csv`): ID, type (business / stakeholder / solution-functional / solution-non-functional / transition / constraint / assumption), statement, rationale, source (session ID + role, never a person's name in public docs), priority (MoSCoW, provisional), status (draft / confirmed / disputed / deferred), open question, related IDs. Rewrite "the system should be fast" into a measurable draft and mark it `draft - confirm number`.
8. **Conflict resolution.** When two sources disagree, log both in the conflict log with the underlying interest of each. Resolve in this order: check the objective/business case -> data (volumes, error cost) -> regulation/policy -> the decision owner (the A in RACI). Never resolve by averaging or by whoever spoke last. Record the decision and reason.
9. **Confirm understanding.** Play back within 48 h: bulleted summary per session (what we heard, what we'll do, open questions, decisions needed by date). Ask for corrections by a stated date. A requirement is `confirmed` only after the source agrees in writing (email or comment is enough).
10. **Gate before expensive work.** Do not start BRD/SRS writing, estimation or design until the sponsor has confirmed scope and the top-priority requirements. This review gate saves the most rework.

## Quality bar
- [ ] Problem statement covers all six BACCM concepts (BABOK v3).
- [ ] Every stakeholder role has a quadrant, an engagement approach and a RACI entry; each deliverable has exactly one Accountable.
- [ ] At least one observation or walk-through of real work, not only interviews.
- [ ] Every requirement row has a source and a rationale (BABOK: traceability to need).
- [ ] Statements are singular, unambiguous and verifiable, or flagged as draft with the missing number (ISO/IEC/IEEE 29148:2018 characteristics).
- [ ] Solution ideas are logged as needs, not as requirements, unless they are real constraints.
- [ ] Every conflict has a decision owner, a decision, a reason and a date, or is listed as open.
- [ ] Every session got a written playback and a confirmation or a chase.
- [ ] No personal data in shared artefacts: roles, not names; quotes anonymised.

## Common mistakes
- **Interviewing before reading.** Juniors burn stakeholder time on facts in the existing procedure. Fix: document analysis first, and open with "I read X; is it still how it works?"
- **Asking "what do you want?".** You get a feature wish list shaped by the old system. Fix: ask about the last real occurrence, the outcome, the pain and the cost of the pain.
- **Only talking to managers.** Managers describe the official process; users run the real one with workarounds. Fix: observe at least one user per main role.
- **Leading questions** ("You'd want an approval step, right?"). Fix: neutral questions, then confirm in playback.
- **Recording solutions as requirements** ("needs a dropdown"). Fix: ask "what would that let you do?" and log the need.
- **Silent conflicts.** Two departments' needs both go in and the developer picks. Fix: conflict log with a named decision owner.
- **Notes rot.** Converting notes a week later loses context. Fix: requirement log within 24 h, playback within 48 h.
- **Vague non-functionals.** "Fast, secure, user-friendly". Fix: ask for the number now (how many users, how fast at what percentile, what happens if down for an hour).

## Verify before done
Show these, not just say them:
1. Requirement log: count by type and status; every row has source + rationale (filter for blanks = 0).
2. Run the 29148 check from `ba-requirements-documents` weak-word list over the statements (e.g. `grep -inE 'fast|easy|user-friendly|flexible|etc\.|and/or|as appropriate|TBD' requirement-log.csv`) and fix or flag each hit.
3. Stakeholder map: every role in the RACI appears on the grid and vice versa.
4. Playback sent for every session; list unconfirmed items with chase date.
5. Re-read the intake answers: does the plan match the time and access the user actually has?

## Handover
- `elicitation-plan.md` (scope frame, techniques per stakeholder, schedule)
- `stakeholder-map.md` (grid + RACI)
- `interview-guide-<role>.md`, `workshop-agenda.md`
- `requirement-log.csv` and `conflict-log.md`
- Client status summary as a plain bulleted list (decisions needed, open questions with owners and dates) so it can be pasted into a message; tables only inside formal documents.

## Examples
1. "We're replacing our spreadsheet-based leave approval. Plan the requirement gathering and give me the interview questions for HR and for line managers." -> Elicitation plan, stakeholder grid, two role-specific guides, workshop agenda.
2. "Here are my notes from three client calls (pasted). Turn them into requirements and tell me what's still unclear." -> Requirement log rows with sources, open questions list, conflict log, playback email draft.
3. "Sales wants auto-discounts, finance says no. How do I handle this in the requirements?" -> Conflict entry with each side's interest, data to collect, decision owner from RACI, proposed workshop agenda.
4. "Who should I involve for a new customer portal? Quick version." -> Quick stakeholder list with quadrants and engagement approach.

## References
- `references/interview-guide.md` - interview structure, opening/closing scripts, note template. Read before preparing any interview.
- `references/question-bank.md` - questions by area (goals, process, data, rules, NFRs, constraints). Read when picking questions.
- `references/techniques.md` - workshop agenda, observation checklist, document-analysis worksheet, conflict log, playback template.
- `examples/requirement-log.example.csv` - log columns with sample rows.
- `references/sources.md` - standards and sources with URLs.
