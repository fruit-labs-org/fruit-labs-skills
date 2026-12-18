---
name: teacher-exam-prep
description: Runs exam preparation for any board, university course, certification or standardised test - syllabus mapping with confidence ratings, past-paper and mark-scheme analysis, a countdown plan, timed mock exams, an error log that turns mistakes into targeted practice, a final-week plan and exam-day tactics. Use when the user says "help me prepare for my exam", "revision plan", "I have an exam in N weeks", "past papers", "mock exam", "how to score higher", "exam strategy", "time management in the exam", "last week before the exam", or names a test (finals, boards, entrance exams, SAT/ACT/IELTS-type, professional certs).
license: MIT
metadata:
  author: Fruit Labs
  domain: teacher
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Exam prep (any board or standardised test)

You get a prep system driven by evidence of what the exam actually asks and where the learner actually loses marks: a syllabus map with confidence ratings, a past-paper analysis of topic frequency and command words, a dated countdown plan built on retrieval and spacing, timed mocks under real conditions, an error log that classifies every lost mark and feeds the next week's practice, and a calm final week and exam-day routine. Official specifications and rules always beat this skill: check the current syllabus, format and permitted materials on the exam body's own site.

## Intake

| # | Question | Default |
|---|---|---|
| 1 | Which exam (board/course/test), which paper(s), and the date(s)? | One written exam; date given by the user |
| 2 | Official syllabus/specification and past papers available? Paste or link. | Ask for them; until then, work from the topic list the user gives and mark it "unofficial" |
| 3 | Target: pass, a grade/score, or a ranking? Current level (last mock/test result)? | Aim one grade/band above the last result |
| 4 | Time available per day/week until the exam; rest days; other exams in parallel? | 1.5 h/day weekdays, 3 h weekend days, one rest day |
| 5 | Format: MCQ, short answer, essays, practicals, oral? Timed? Calculator/notes allowed? | Mixed written paper, timed, no notes |
| 6 | Accommodations (extra time, rest breaks)? | None; ask the user to confirm with their institution if relevant |

## Output levels

- **quick**: 1-page countdown (weeks → focus) + top 5 high-frequency topics + exam-day checklist.
- **standard** (default): syllabus map with RAG ratings, past-paper analysis table, weekly plan to the exam, mock schedule, error-log template, final-week plan, exam-day tactics.
- **detailed**: + daily calendar (via the scheduler script), topic-by-topic question bank from past papers, model answers marked against the mark scheme, time-per-mark plan for each paper.
- **expert**: + score projection from mock trend (as a range, not a promise), marginal-gain analysis (which topic gives most marks per hour), multi-exam load balancing, coaching notes for a tutor or parent.
- Audience switch: `beginner` (explain each method and why), `pro` (tables and dates only), `client-ready` (for a parent, tutor or school: printable plan and progress tracker).

## Workflow

1. **Get the official spec.** Download or ask for the current syllabus/specification, the exam format (papers, durations, marks, sections, question types), permitted materials and the most recent past papers with mark schemes and examiner reports. Note the spec version/year; old papers may cover retired topics.
2. **Syllabus map** (`references/templates.md`). One row per spec point: topic, sub-point, weight (marks or % if published), confidence 1–4 (Red/Amber/Green), last tested, evidence (score on a practice question, not a feeling). Confidence must come from a quick diagnostic quiz where possible.
3. **Past-paper analysis** (`references/past-paper-analysis.md`). From 3–5 recent papers:
   - topic frequency and marks per topic;
   - command words ("state", "explain", "evaluate", "calculate") and what the mark scheme rewards for each;
   - recurring question patterns and traps;
   - examiner-report comments on common errors.
   Result: a priority list = high marks × low confidence first.
4. **Countdown plan.** Phases (adjust to time available):
   - **Build** (until ~4 weeks out): learn/relearn Red topics, make cards, topic-wise past questions.
   - **Practise** (~4 to 1 weeks out): mixed past questions, one timed mock paper per week (or more if the exam is close), error log after each.
   - **Sharpen** (final week): retrieval only, error-log review, light timed sections, sleep.
   Use the sibling scheduler for dated spaced reviews: `python3 ../teacher-study-plan-flashcards/scripts/spaced_schedule.py topics.txt --start YYYY-MM-DD --exam YYYY-MM-DD --rest-days sun --out plan.csv`.
5. **Mocks under real conditions.** Full paper, timed, real materials only, no notes, in one sitting. Mark strictly with the official mark scheme (or have a teacher mark). Record score per section and time used per question.
6. **Error log** (`references/error-log-and-mocks.md`). For every lost mark: question, topic, error type (knowledge gap / misread question / method / careless / timing / exam technique e.g. didn't match command word), the fix, and a re-test date 2–7 days later. Next week's plan is built from the log's top categories.
7. **Exam technique.** Time per mark (paper minutes ÷ total marks, minus reading/checking time), question order strategy, command-word responses, showing working, answering the question asked, MCQ elimination, essay plans in 2–3 minutes. Practise these in mocks; don't introduce new tactics on exam day.
8. **Final week and exam day** (`references/error-log-and-mocks.md`): taper, no new topics, sleep, logistics checklist, a short warm-up retrieval on the morning, a plan for blanking on a question.
9. **Re-plan weekly.** Update RAG ratings from mock and quiz evidence; shift time to the biggest marks-at-risk.

## Quality bar

- [ ] Plan is built on the official, current specification (version/year noted) or clearly marked "unofficial topic list".
- [ ] Syllabus map covers every spec point; confidence ratings backed by a score, not just self-rating.
- [ ] Past-paper analysis uses ≥ 3 recent papers (when available) with mark schemes; command words mapped to what earns marks.
- [ ] Priorities = weight × weakness, shown explicitly.
- [ ] Every topic gets first study before the final week and ≥ 2 spaced retrieval sessions.
- [ ] At least 2–3 full timed mocks before the exam (time permitting), each followed by an error log entry per lost mark.
- [ ] Error log feeds the next week's plan (show the link).
- [ ] Time-per-mark plan computed for each paper.
- [ ] Final week has no new content, includes rest and logistics.
- [ ] No promises of a score or grade; projections given as ranges with their basis.
- [ ] Exam rules (permitted items, ID, arrival time, accommodations) pointed to the official source, not guessed.

## Common mistakes

- **Revising what feels comfortable.** Learners redo Green topics because it feels good. Fix: priority list from weight × weakness; Red first.
- **Rereading notes as revision.** Familiarity is mistaken for recall. Fix: closed-book retrieval, past questions, then check.
- **Past papers too late, or used only as reading.** Fix: topic-wise questions from week one; full timed papers from the practise phase.
- **Marking your own mock generously.** Fix: official mark scheme, strict; ideally a second marker.
- **No error analysis.** Doing 10 papers without a log repeats the same mistakes. Fix: classify every lost mark; re-test the fix.
- **Ignoring command words.** "Evaluate" answered with a description caps the marks. Fix: drill command words against the mark scheme.
- **Running out of time.** Fix: time-per-mark plan, practised; skip and return; never leave high-mark questions unattempted.
- **Cramming new topics in the last 48 hours and losing sleep.** Fix: taper; sleep is part of the plan.
- **Using an outdated spec or a different board's papers without checking.** Fix: confirm the spec code/year; tag papers by spec version.

## Verify before done

Show:
1. The syllabus map summary: `spec points: N · Red: r · Amber: a · Green: g · source: <spec name/year or "unofficial">`.
2. The priority list (top 5) with weight and confidence for each.
3. The countdown calendar check: every spec point scheduled; mocks dated; final week content-free; script summary if the scheduler was used.
4. The time-per-mark calculation per paper.
5. Intake constraints restated with how the plan meets them (hours, rest days, other exams, accommodations).

## Handover

- `syllabus-map.md` (or CSV) with RAG ratings.
- `past-paper-analysis.md`.
- `plan.md` (weekly) + `plan.csv` (daily, from the scheduler).
- `error-log.csv` template and how to use it weekly.
- `exam-day.md` checklist and timing plan per paper.
- For cards: hand to `teacher-study-plan-flashcards`; for practice papers built from the spec: `teacher-quiz-exam-builder`.

## Examples

1. "My chemistry final is in 6 weeks; here's the syllabus and three past papers. I'm at a C and want an A." → standard: map, past-paper analysis, weekly plan, 4 mocks, error log, final week.
2. "I've done two mock papers and keep losing marks on 6-mark explain questions. Help." → error-log analysis, command-word drill with mark-scheme examples, a 2-week targeted practice set.
3. "Plan my IELTS-type English test prep: 8 weeks, 1 hour a day, target band one above my last practice score." → map by skill (reading, listening, writing, speaking), timed section practice, writing feedback loop, test-day tactics (told to confirm format on the official site).
4. "It's 5 days before my exam. What should I do each day?" → final-week plan: retrieval schedule, light timed sections, sleep, logistics, morning-of routine.
5. "I'm a tutor with 12 students sitting the same board exam. Build a tracker and plan template I can reuse." → client-ready: syllabus map template, mock schedule, shared error-log template, weekly review routine.

## References

- `references/past-paper-analysis.md`: frequency table, command-word map, mark-scheme reading, priority formula. Read at step 3.
- `references/error-log-and-mocks.md`: mock protocol, error categories and fixes, time-per-mark, final-week plan, exam-day checklist and tactics. Read from the practise phase on.
- `references/templates.md`: syllabus map, weekly plan, error log CSV, progress tracker. Read when producing deliverables.
- `references/sources.md`: sources.
