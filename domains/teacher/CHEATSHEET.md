# Teacher cheatsheet

## Plan backwards (UbD)
- Stage 1 results → Stage 2 evidence → Stage 3 activities. Write the exit ticket before the activity.
- Objective = one observable verb + content + condition (+ criterion). Never "understand/know/learn" as the verb.
- Revised Bloom: Remember → Understand → Apply → Analyze → Evaluate → Create; × Factual / Conceptual / Procedural / Metacognitive. Verbs are hints; judge by the task.
- 1–3 objectives per lesson, 4–8 per unit.
- Alignment matrix: every objective has an activity and an assessment at the same level; no orphan items.
- A check that every learner answers every 10–15 min; "any questions?" doesn't count.

## Explain
- Core idea in one sentence first (Feynman test).
- Concrete example → pattern → name → rule.
- One analogy at a time; map it explicitly; state where it breaks.
- Worked example, then faded example.
- Misconceptions: elicit → confront with evidence → resolve → apply to a new case.
- Check with recall + why + transfer questions, never "does that make sense?".

## Tests
- Blueprint (objectives × levels × marks) before writing any item.
- MCQ: one clear problem in the stem; one best answer; plausible distractors from real errors; 3–4 options; no "all of the above"; emphasise **NOT**; equal option length; balanced key positions.
- Self-take the paper without the key before release.
- After the test: `python3 scripts/item_analysis.py responses.csv`. p ≥ .85 easy, ≤ .50 hard; r > .30 good, < .10 poor; negative r → check the key first.
- KR-20: ≥ .80 very good for a classroom test; < .60 low.

## Rubrics and feedback
- Criteria from objectives; 3–6, distinct, about learning not compliance.
- Write Proficient first; parallel, observable descriptors; no counting, no adjective ladders.
- Analytic for grading, single-point for drafts, holistic for volume, checklist for procedures.
- Feedback: feed up (goal) → feed back (evidence) → feed forward (1–2 next steps); learner acts on it.
- Target task, process and self-regulation; not person praise.
- AI-drafted grades are drafts; the teacher decides.

## Study and flashcards
- High utility: practice testing + distributed practice (Dunlosky et al. 2013). Rereading and highlighting are low.
- Interleave problem types after each is learned.
- Cards: understand first; one fact per card; context in the prompt; cloze for lists; no yes/no cards.
- Anki import: `#separator:tab`, `#html:false`, `#notetype:`, `#deck:`, `#columns:`; quote fields containing tabs/newlines, double inner quotes.
- FSRS: off by default; enable globally; desired retention default 90%, keep < 97%; learning steps < 1 day; optimise monthly after a few hundred reviews.
- `python3 scripts/cards_to_anki.py cards.csv --out cards_anki.txt --deck "Subject::Topic"`
- `python3 scripts/spaced_schedule.py topics.txt --start YYYY-MM-DD --exam YYYY-MM-DD --out plan.csv`

## Exam prep
- Official current spec first; note its version.
- Priority = marks per paper × weakness; Red topics first.
- Command words decide marks: explain = because-chains; evaluate = judgement.
- Timed mocks, strictly marked, then an error log entry for every lost mark.
- Time per mark = usable minutes ÷ total marks.
- Final 48 hours: no new topics, retrieval only, sleep, logistics.

## Safety and privacy
- Anonymise student work and IDs before using any tool or sharing files.
- No grade or score guarantees; projections as ranges.
- Exam rules and accommodations: check the official source.
