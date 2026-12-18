# Diagnosis, options and recommendation templates

## Diagnosis pattern

Write one line per finding: **Because <cause>, <symptom>, which costs <impact>.** Rate each finding:

| # | Finding | Evidence (their words / data) | Impact H/M/L | Urgency H/M/L |
|---|---|---|---|---|
| 1 | Because orders arrive by phone and chat, staff re-type them, which costs ~8 h a week and causes errors | "We lose an order a week" | H | H |

Use 5 Whys when the cause is unclear: ask "why?" until the answer is something the client can change. Stop at the first cause that is in their control.

## Options table

Two to four options. Include "do nothing / defer" when it's honest.

| | Option A | Option B | Option C: defer |
|---|---|---|---|
| What it is | | | Keep current setup, revisit in <n> months |
| Effort band | e.g. 20–40 h | e.g. 120–200 h | 0 |
| Time to first result | e.g. 2 weeks | e.g. 8 weeks | none |
| Needs from client | | | |
| Main risks | | | Problem grows; <impact> continues |
| Reversible? | Yes / partly / no | | Yes |
| Fits the goal because | | | |

Rules:
- Effort is a range, never a single number. Cost lines are `<hours> × <rate>`; never write a price unless the user gives one.
- One row must link back to the client's stated success measure.
- If an option touches legal, tax, finance, health or employment matters, add: "Get professional review before acting."

### Weighted decision matrix (detailed/expert)

| Criterion (from the client) | Weight | A | B | C |
|---|---|---|---|---|
| Speed to first result | 0.3 | 4 | 2 | 1 |
| Running effort for staff | 0.3 | 3 | 5 | 1 |
| Upfront effort | 0.2 | 4 | 2 | 5 |
| Risk | 0.2 | 4 | 3 | 2 |
| **Weighted score** | 1.0 | | | |

Scores are 1–5. Weights come from the client's answers to "which matters more?". Show the matrix, but recommend with judgement; the numbers support the reasoning and don't replace it.

## Recommendation doc (1–2 pages)

```markdown
# <Client/project>: consultation summary
Date: <date> · Attendees: <roles> · Prepared by: <brand>

## The decision
<One question, e.g. "Should we fix the current site or rebuild it on a new platform?">

## What we heard
- Goal: <their words>
- Success looks like: <measure>
- Constraints: <deadline, team time, policy>

## Diagnosis
1. Because <cause>, <symptom>, which costs <impact>.
2. ...

## Options
<options table>

## Our recommendation
**Option <X>**, because <one line tied to the goal and constraints>.
We'd change this view if <condition>.

## Next steps
| # | Action | Owner | By |
|---|---|---|---|
| 1 | Decide on option X | <client role> | <date> |
| 2 | Send detailed plan and effort estimate | <brand> | <date> |

## Open questions
- <question> (owner)

_Effort figures are estimates in hours. A detailed plan follows if you go ahead.
Anything touching legal, tax or financial matters needs review by a qualified professional._
```

## Follow-up email

```
Subject: Summary and next step: <topic>

Hi <first name>,

Thanks for today. The summary is attached (2 pages). In short:
- The core issue: <one line>
- Our recommendation: <option>, because <reason>
- The one decision we need from you: <decision> by <date>

If that works, the next step is <next step>, and we can start <when>.
Anything we got wrong? Reply and we'll correct it.

<sign-off>
```

## Follow-up cadence

| When | What |
|---|---|
| Within 24 h | Summary + email |
| +3 working days, no reply | One short nudge: "Any questions on the summary?" |
| +2 weeks, no reply | Something useful (a quick win, a relevant article), no chase |
| After that | Stop. Log it as "parked" with the reason |
