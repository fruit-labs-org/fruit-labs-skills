---
name: teacher-quiz-exam-builder
description: Builds quizzes, tests and exams that measure what was taught - a blueprint (table of specifications), multiple-choice, short-answer and essay items written to published item-writing guidelines, distractors built from real misconceptions, answer keys with rationales and mark schemes, plus post-test item analysis (difficulty, discrimination, KR-20) with a bundled script. Use when the user asks for a quiz, test, exam, MCQs, question bank, practice paper, assessment, exit ticket, mark scheme, answer key, "write questions on X", "check my test questions", or "which questions were bad".
license: MIT
metadata:
  author: Fruit Labs
  domain: teacher
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Quizzes and exams

You get an assessment that is valid (it samples the taught objectives in the intended proportions and at the intended cognitive level), fair (no tricks, no clues, accessible wording), and scorable (unambiguous key, mark scheme with acceptable answers). After it is sat, you get an item analysis that tells the teacher which items to keep, fix or drop.

## Intake

| # | Question | Default |
|---|---|---|
| 1 | What objectives/topics does it cover? Paste the syllabus, lesson objectives or notes. | Topics from the user's message, weighted equally |
| 2 | Purpose: formative check, unit test, final exam, placement, practice paper? | Unit test (summative, low-to-medium stakes) |
| 3 | Learners: level, language background, accommodations? | Mixed class at the stated level; plain English; no accommodations assumed |
| 4 | Length and format: minutes, number of items, item types, marks? | 40 minutes: 20 MCQ (1 mark) + 3 short answer (3 marks) + 1 extended (8 marks) |
| 5 | Delivery: paper, LMS (Moodle, Google Forms, Canvas), quiz app? | Paper / Markdown, with an LMS-ready plain list on request |
| 6 | Need versions (A/B), randomisation or a matching practice paper? | Single version |

## Output levels

- **quick**: 5–10 items with key and one-line rationales (exit ticket or warm-up).
- **standard** (default): blueprint, full paper, answer key with rationales for every distractor, mark scheme for constructed responses, time estimate.
- **detailed**: + two parallel forms, accommodation version (larger print, simplified language, same constructs), student instructions, cover page, after-test item-analysis plan.
- **expert**: + item bank with metadata (objective, Bloom level, difficulty estimate, misconception tag), review against the full item-writing checklist, bias/sensitivity review, standard-setting suggestion (e.g. Angoff-style judgement) and post-test analysis with the script.
- Audience switch: `beginner` (explain why each item is built as it is), `pro` (paper + key only), `client-ready` (formatted paper, separate key file, cover sheet).

## Workflow

1. **Blueprint first** (`references/blueprint.md`). Rows = objectives/topics; columns = Bloom levels (or Knowledge / Application / Reasoning). Cells = number of items or marks. Weight by instructional time or importance. Print the blueprint before writing items.
2. **Choose item types per cell.**
   - MCQ: efficient for Remember–Analyze, broad sampling, fast marking.
   - Short answer: recall without cueing, brief explanations, calculations with working.
   - Extended response / performance: Evaluate and Create; needs a rubric (`teacher-rubrics-feedback`).
   - Avoid true/false for anything that matters (50% guessing); if used, many items per objective.
3. **Write items** to the checklist in `references/item-writing.md` (based on Haladyna, Downing & Rodriguez 2002). The core rules:
   - one clearly stated problem per stem; the stem should be answerable with options covered;
   - one best answer, defensible by experts;
   - plausible distractors drawn from real errors and misconceptions; three options are usually enough (Rodriguez 2005), four is common practice; never pad with silly options;
   - options similar in length and grammar, in logical/numeric order;
   - no "all of the above"; use "none of the above" sparingly; avoid negatives in stems (if unavoidable, **bold/CAPS NOT**);
   - no trick items, no window dressing, no clues (grammatical, length, repeated words, absolute words like "always").
4. **Distractors from misconceptions.** For each MCQ, list the error each wrong option represents (e.g. "added denominators", "confused mass and weight"). If you can't name the error, replace the option. Wrong-answer choices then become diagnostic.
5. **Write the key and mark scheme.** MCQ: key + rationale per option. Short answer: model answer, acceptable alternatives, what earns partial credit, common wrong answers that earn 0. Extended: rubric or levels-of-response scheme.
6. **Assemble.** Easy items early; group by type; check that no item answers another; estimate time (rule of thumb only: ~1 minute per simple MCQ, more for calculation and reading-heavy items; pilot to confirm). Balance key positions (A/B/C/D roughly equal, no long runs).
7. **Review pass.** Run the checklist on every item; check the blueprint count matches; read aloud for language load; check accessibility (font, contrast, no meaning carried by colour alone, alt text for images).
8. **After the test: item analysis.** Export responses to CSV (student id column + one column per item, plus a `KEY` row; or pre-scored 0/1). Run:
   ```bash
   python3 scripts/item_analysis.py responses.csv            # report to stdout
   python3 scripts/item_analysis.py responses.csv --out report.md
   ```
   Read `references/item-analysis.md` to interpret. Re-key or drop items with negative discrimination before grades are released.

## Quality bar

- [ ] Blueprint exists and item counts per objective × level match it exactly.
- [ ] Every item maps to one objective and one Bloom level (tag shown in the key).
- [ ] Every MCQ passes the item-writing checklist (`references/item-writing.md`), including: one best answer, no "all of the above", negatives emphasised, no length/grammar clues.
- [ ] Each distractor has a named misconception or error in the key.
- [ ] Key positions roughly balanced; no run of 4+ identical keys.
- [ ] Mark scheme lists acceptable alternatives and partial-credit rules for every constructed-response item.
- [ ] Reading level suits the learners; no culturally specific knowledge required that isn't being assessed.
- [ ] Time estimate fits the sitting with margin.
- [ ] Accessibility: readable font size, images have text descriptions, nothing relies on colour alone (WCAG 2.2 AA principle for digital delivery).
- [ ] After sitting: item analysis run; items with negative r or a distractor beating the key reviewed before scores are final.

## Common mistakes

- **Writing items before the blueprint.** Easy-to-write recall items crowd out reasoning. Fix: blueprint first, write to fill cells.
- **Longest option is correct.** Writers qualify the right answer more carefully. Fix: equalise length; check by sorting options by length.
- **Silly distractors ("Mickey Mouse").** They turn a 4-option item into 2. Fix: distractors from actual student errors (past exit tickets, homework, the misconception list).
- **Two defensible answers.** Common in "which is the best…" items. Fix: get a second reader to answer the paper without the key; disagreement = rewrite.
- **Testing reading or trickery instead of the construct.** Double negatives, irrelevant detail. Fix: cut window dressing; one idea per stem.
- **"All of the above".** Partial knowledge (spotting two correct options) gives the answer. Fix: don't use it.
- **Assessing what wasn't taught or at a higher level than taught.** Fix: compare against the alignment matrix from `teacher-lesson-planning`.
- **Over-interpreting item statistics from 15 students.** Fix: treat flags as prompts to re-read the item; with small groups, look at the option pattern and student comments.
- **Releasing scores before checking the key.** A miskeyed item shows as negative discrimination. Fix: always run analysis before releasing.

## Verify before done

Show the user:
1. The blueprint table with a final row `planned vs written` counts that match.
2. Key position distribution (e.g. `A:5 B:5 C:6 D:4`).
3. A checklist summary: `N items checked, 0 violations` (list any you accepted on purpose and why).
4. Self-take: answer every item from the stem and options alone without looking at the key, and confirm you get the key; report any item where you hesitated and the fix.
5. If item analysis was run: the script output and the list of items to keep / revise / drop.

## Handover

- `paper.md` (student version), `key.md` (answers, rationales, misconception per distractor, objective and Bloom tags), `mark-scheme.md` for constructed responses.
- `blueprint.md`.
- Optional: LMS-ready list (one item per block, options on separate lines, key marked) and a CSV template for responses with a `KEY` row for analysis.
- After the test: `report.md` from `scripts/item_analysis.py` and the revision list.

## Examples

1. "Write a 20-question MCQ test on the causes of World War I for 15-year-olds, with distractors based on common misconceptions." → blueprint, 20 items (mixed levels), key with rationale and misconception per distractor.
2. "Make a 10-minute exit ticket for today's lesson on solving linear equations." → quick: 5 items (3 MCQ, 2 short), key, what each wrong answer tells you.
3. "Here are my 30 quiz questions; check them for problems." → review against the checklist, each item rated keep/fix, rewritten versions.
4. "Here's the CSV of my class's answers; which questions were bad?" → runs `item_analysis.py`, interprets p, r, D and options, recommends re-key/drop/revise.
5. "Build a final exam for an intro accounting course: 2 hours, 60% MCQ, 40% problems, plus a parallel make-up version." → detailed: blueprint, two forms, mark schemes, time plan.

## References

- `references/blueprint.md`: table of specifications templates and weighting methods. Read first for any test longer than a quiz.
- `references/item-writing.md`: full MCQ and constructed-response checklist, distractor design, rewrite examples. Read while writing or reviewing items.
- `references/item-analysis.md`: what p, r, D, KR-20 mean, thresholds, decision table. Read after the test.
- `scripts/item_analysis.py` + `examples/responses.csv`, `examples/report.md`: tested analysis helper and sample output (item Q6 is deliberately mis-keyed to show the flag).
- `references/sources.md`: sources.
