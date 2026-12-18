---
name: teacher-study-plan-flashcards
description: Builds evidence-based study plans and flashcard decks - retrieval practice, spacing, interleaving, a dated review calendar, well-formed cards (minimum information, cloze, no orphans) and Anki-importable TSV export, with correct facts about Anki's FSRS and SM-2 schedulers and two tested helper scripts. Use when the user asks for a study plan, revision timetable, study schedule, spaced repetition, flashcards, Anki deck, Quizlet cards, "help me memorise", "how should I study", "make cards from my notes", "import into Anki", or "FSRS settings", for school, university, language learning or professional certifications.
license: MIT
metadata:
  author: Fruit Labs
  domain: teacher
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Study plans, spaced repetition and flashcards

You get a study system built on the two techniques with the strongest evidence for durable learning: practice testing (retrieval) and distributed practice (spacing), rated "high utility" by Dunlosky et al. (2013), plus interleaving for problem types. Deliverables are a realistic dated calendar the learner can actually keep, flashcards that follow card-writing rules, and a file that imports into Anki without manual fixing.

## Intake

| # | Question | Default |
|---|---|---|
| 1 | What are you studying, and what's the goal (exam on a date, ongoing course, language, cert)? | Exam on a date the user gives; if none, an ongoing 8-week plan |
| 2 | Time available: minutes per day, days per week, rest days? | 45 min/day, 6 days/week, one rest day |
| 3 | Material: notes, textbook chapters, syllabus? Paste or list topics. | Topics listed in the message, in syllabus order |
| 4 | Card tool: Anki, Quizlet, paper, other? | Anki (desktop/mobile), Basic + Cloze note types |
| 5 | Current level: starting fresh, or partly learned? | Partly learned: diagnose with a quick self-quiz first |
| 6 | Card volume you can sustain? | ≤ 20 new cards/day (Anki's default new-card limit is 20; verify in your deck options) |

## Output levels

- **quick**: a one-week plan + 10–20 cards for one topic.
- **standard** (default): dated plan to the exam (topics, reviews, practice tests), 30–100 cards as Anki TSV, a daily routine, and Anki settings advice.
- **detailed**: + interleaved problem sets, weekly self-test checkpoints, load check (reviews per day), adaptation rules ("if you miss a day…"), cloze and image-occlusion suggestions.
- **expert**: + FSRS configuration and optimisation guidance, deck/tag architecture for a multi-year course (e.g. medicine, law, languages), card-quality audit of an existing deck, leech handling.
- Audience switch: `beginner` (why each method works, step-by-step Anki setup), `pro` (calendar + file only), `client-ready` (for a parent, tutor or school: printable plan, no jargon).

## Workflow

1. **Inventory.** List topics/chapters with an estimated size (S/M/L) and the learner's confidence (1–4). Put weak and foundational topics early.
2. **Choose the mix** (`references/learning-science.md`):
   - facts, vocabulary, definitions, formulas → flashcards with spaced retrieval;
   - procedures and problem types → interleaved practice problems (mix types after each has been learned once);
   - concepts → self-explanation, "why/how" questions, teach-back, then cards for the key claims;
   - every week → a mixed self-test under exam-like conditions.
3. **Build the calendar.** Put topics in a text file (one per line) and run:
   ```bash
   python3 scripts/spaced_schedule.py topics.txt --start YYYY-MM-DD --exam YYYY-MM-DD \
       --new-per-day 1 --rest-days sun --out plan.csv
   ```
   Defaults: reviews after 1, 3, 7, 14, 30, 60 days (a heuristic expanding schedule; the optimal gap grows with how long you need to remember), plus a final pass in the 3 days before the exam. Read the stderr summary: if topics are unscheduled or days exceed the load limit, raise `--new-per-day`, start earlier, or cut scope. Add the weekly mixed self-test as a fixed slot.
4. **Write cards** to the rules in `references/card-writing.md`: understand first, then one fact per card, question → single answer, cloze for lists and sentences in context, no orphan facts without context, both directions only where both are needed. Put cards in a CSV with `front,back,tags` (optional `deck`).
5. **Export to Anki.**
   ```bash
   python3 scripts/cards_to_anki.py cards.csv --out cards_anki.txt --deck "Subject::Topic"
   python3 scripts/cards_to_anki.py cloze.csv --out cloze_anki.txt --notetype Cloze
   ```
   The file uses Anki's text-import headers (`#separator:tab`, `#html:`, `#notetype:`, `#deck:`, `#columns:`, `#tags column:`), supported from Anki 2.1.54. Import with File → Import; check the field mapping preview. Fix all script warnings (empty fronts, duplicates, long backs) first.
6. **Scheduler settings** (`references/anki-fsrs.md`): FSRS is off by default and enabled globally in Deck Options → FSRS. Default desired retention is 90%; keep it below 97% (workload climbs steeply). Keep learning steps under one day (e.g. 10m, or 10m 1h). Click "Optimize" once there are a few hundred reviews, then monthly. Don't change interval modifiers that FSRS ignores. Never promise a specific retention outcome.
7. **Daily routine.** Reviews first (they're due now), then new cards, then practice problems. Grade honestly (Again when you failed to recall). Cap new cards when reviews pass the daily time budget.
8. **Adapt weekly.** Check: reviews per day vs time, self-test score per topic, leeches (cards failed repeatedly: rewrite or split them). Move time to weak topics.

## Quality bar

- [ ] Plan uses retrieval and spacing for every topic; rereading/highlighting is not the main method.
- [ ] Calendar is dated, respects rest days and daily time, and finishes first study of every topic before the final review window (script summary shows 0 unscheduled).
- [ ] Peak daily load fits the stated time (rule of thumb only: measure your own seconds per review in the first week).
- [ ] A weekly mixed self-test is scheduled; problem types are interleaved once each has been learned.
- [ ] Every card: one fact, one unambiguous answer, context in the prompt, no "list all 12" cards, no yes/no cards.
- [ ] Cloze cards hide one key term per deletion number; context stays visible.
- [ ] Anki file imports cleanly: headers present, UTF-8, no empty fronts, duplicates resolved, script warnings cleared.
- [ ] Anki/FSRS facts stated match the current manual (FSRS opt-in, desired retention default 90%, learning steps < 1 day).
- [ ] Facts on cards are correct (checked against the source material).

## Common mistakes

- **Making cards for things not yet understood.** Cards become meaningless strings. Fix: learn the concept first (explain it back), then card the key facts.
- **Monster cards** ("List the 8 causes of …"). Recall is all-or-nothing, so they fail forever. Fix: split into cloze per item, or a mnemonic card plus one card per item.
- **Too many new cards.** Reviews snowball a few weeks later and learners quit. Fix: budget reviews, not new cards; start low and raise.
- **Cramming the plan into the last week.** Spacing needs calendar time. Fix: start first study early; the script warns when topics can't fit.
- **Blocked practice only.** Doing 20 of the same problem type feels productive but doesn't train choosing the method. Fix: interleave types after initial learning.
- **Grading "Hard" when you forgot.** Inflates intervals. Fix: Again = failed to recall.
- **Raising desired retention to 97–99% "to be safe".** Workload rises sharply for little gain. Fix: stay around the default unless an exam is imminent; see the reference.
- **Copying shared decks blindly.** Others' cards may not match your syllabus or be correct. Fix: suspend what's not in your syllabus; fix errors.
- **Mixed separators/HTML in imports.** `<` in text vanishes when HTML is on. Fix: plain text (`#html:false`) unless you need formatting; then escape `<`, `>`, `&`.

## Verify before done

Show:
1. The script summaries: `spaced_schedule.py` (topics scheduled, peak items/day, warnings) and `cards_to_anki.py` (notes written, warnings resolved).
2. The first 6 lines of the TSV (headers) and 3 sample cards.
3. A card audit: count of cards checked, any rewritten (and why).
4. Plan check: each intake constraint (time, rest days, exam date) restated with how the plan meets it.

## Handover

- `plan.csv` (and a readable weekly table in Markdown) with the daily routine.
- `cards.csv` (source, editable) and `cards_anki.txt` (import file), plus import steps.
- Anki settings note: FSRS on/off, desired retention, learning steps, daily limits, when to optimise.
- Weekly review checklist (load, self-test scores, leeches).

## Examples

1. "I have a biology exam on 15 March and 10 chapters; I can do 1 hour a day except Sundays. Make me a plan." → dated plan via the script, weekly self-tests, routine, load summary.
2. "Turn these lecture notes into Anki cards: <paste>." → 30–60 cards following the rules, CSV + Anki TSV, warnings cleared, 3 sample cards shown.
3. "Should I switch my Anki deck to FSRS, and what desired retention should I use for the bar exam in 4 months?" → FSRS facts from the manual, setup steps, retention trade-off explained, no outcome guarantees.
4. "Make 50 Spanish vocab cards both directions with example sentences, as cloze." → cloze cards with context, tags by unit, import file.
5. "Audit my 3,000-card deck; I'm drowning in reviews." → expert: load diagnosis, new-card cap, leech rewrite rules, suspend/split plan, retention setting check.

## References

- `references/learning-science.md`: retrieval, spacing, interleaving, elaboration, what doesn't work, spacing-gap guidance. Read when designing the plan.
- `references/card-writing.md`: 15 card rules with bad → good rewrites, cloze rules, CSV format. Read before writing cards.
- `references/anki-fsrs.md`: FSRS vs SM-2 facts, settings, import headers, troubleshooting. Read when exporting or advising on Anki.
- `scripts/spaced_schedule.py`, `scripts/cards_to_anki.py`; samples in `examples/` (`topics.txt` → `plan.csv`, `cards.csv` → `cards_anki.txt`).
- `references/sources.md`: sources.
