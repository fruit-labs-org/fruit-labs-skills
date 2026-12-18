---
name: teacher-rubrics-feedback
description: Creates grading rubrics (analytic, holistic, single-point, checklists) with criterion-referenced level descriptors, and writes actionable feedback on student work using evidence-based feedback models (feed up / feed back / feed forward, glow-and-grow, task-process-self-regulation). Use when the user asks for a rubric, marking scheme, grading criteria, scoring guide, success criteria, "grade this essay", "give feedback on my student's work", "comment bank", "moderate marking", "make my grading consistent", or "peer-assessment checklist", for school, university or workplace training.
license: MIT
metadata:
  author: Fruit Labs
  domain: teacher
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Grading rubrics and feedback

You get a rubric that two independent markers would apply the same way (criteria that are distinct, observable and tied to the learning objectives; levels described by quality, not by counting or vague adjectives), and feedback that tells the learner where they are going, where they are now, and the one or two next steps that will move them, written so they can act on it.

## Intake

| # | Question | Default |
|---|---|---|
| 1 | The task: paste the assignment brief and the objectives it assesses. | Use the user's description; derive 3–5 criteria from it |
| 2 | Purpose: formative (feedback, no grade), summative (grade), or both? | Both: levels for grading + space for comments |
| 3 | Rubric type: analytic, holistic, single-point, checklist? | Analytic for summative; single-point for drafts/formative |
| 4 | Number of levels and labels; points or grade bands? | 4 levels: Beginning / Developing / Proficient / Exemplary, no midpoint |
| 5 | Learners' level and whether they'll read the rubric themselves? | Yes: write a student-facing version |
| 6 | For feedback on work: paste the work (anonymised) and the rubric. | Use the rubric above; feedback ≤ 150 words per piece |

## Output levels

- **quick**: single-point rubric (criteria + space for "concerns" and "evidence of exceeding"), or 3–5 feedback comments on one piece.
- **standard** (default): analytic rubric (3–6 criteria × 4 levels) with descriptors, weights and points, student-facing version, plus a feedback template.
- **detailed**: + anchor descriptions (what a typical piece at each level looks like), a comment bank keyed to criterion × level, peer/self-assessment checklist, grade conversion table.
- **expert**: + moderation protocol (blind double-marking of a sample, agreement check, calibration notes), bias check of criteria and language, alignment to external standards, revision after moderation.
- Audience switch: `beginner` (explain rubric design choices), `pro` (rubric only), `client-ready` (formatted for an LMS or department handbook).

## Workflow

1. **Derive criteria from objectives, not from the task surface.** For each objective the task assesses, write one criterion (e.g. "Use of evidence", not "Has 3 quotes"). 3–6 criteria. Each must be:
   - distinct (no double counting: "organisation" and "structure" are one criterion);
   - observable in the work;
   - about the learning, not compliance (font, length and lateness go to a checklist or policy, not the quality grid).
2. **Pick the type** (`references/rubric-types.md`):
   - Holistic: one overall judgement, fast, for large volumes and short tasks; weak diagnostic value.
   - Analytic: one row per criterion; slower, diagnostic, best for summative grading and feedback.
   - Single-point: only the "proficient" description per criterion, with columns for "needs work" and "beyond"; best for drafts and conferencing.
   - Checklist: yes/no items for procedures and requirements.
3. **Write level descriptors.**
   - Write **Proficient** first (the standard you taught to), then Exemplary, then Developing and Beginning.
   - Describe the quality of the work at that level, in parallel language across levels (same dimension changes level to level).
   - Avoid counting ("3 sources") unless quantity is the learning, and avoid vague ladders ("excellent / good / fair / poor"). Use observable qualities: "claims supported by relevant, explained evidence" vs "evidence present but not linked to the claim".
   - Even number of levels (4) avoids a default middle.
4. **Weight and score.** Weight criteria by objective importance. Don't let mechanics outweigh thinking. Convert to grades with a table, not by plain percentage of rubric points (a "Developing" across the board shouldn't fail if Developing means passing in your system). State the conversion.
5. **Write the student version.** "I can …" statements; same criteria; examples where helpful. Give it with the task, not after.
6. **Calibrate (detailed/expert).** Two markers score the same 3–5 samples independently, compare, discuss differences, refine descriptors, re-score. Record anchor examples.
7. **Feedback on work** (`references/feedback-models.md`):
   - Read against the rubric; decide the level per criterion with evidence (quote or point to the line).
   - Feed up: restate the goal/criterion. Feed back: where the work is now, with evidence. Feed forward: 1–2 specific next steps the learner can do in the next draft.
   - Aim feedback at the task, the process and self-regulation; avoid praise of the person ("you're so smart") that carries no information.
   - Fewer, sharper comments beat many. Prioritise the criterion with the biggest gain.
   - Build in a response: the learner acts on it (redraft one paragraph, answer a question) before the next task.

## Quality bar

- [ ] Every criterion maps to a stated objective; no objective assessed by the task is missing.
- [ ] Criteria are distinct (no double counting) and about learning, not compliance.
- [ ] Descriptors are parallel across levels and describe quality, not just quantity or adjectives.
- [ ] Proficient level = what was taught; Exemplary reachable, not "perfect".
- [ ] Weights stated; points-to-grade conversion stated.
- [ ] Student-facing version exists and is shared before the task.
- [ ] Two markers would agree: tested on at least one sample (show the dry run).
- [ ] Feedback for each piece: goal, evidence-based current state, 1–2 actionable next steps; no person-praise-only comments.
- [ ] Feedback language is respectful, specific, free of sarcasm; no personal data in shared comment banks.
- [ ] Grades and feedback are presented as the teacher's decision; the agent's marking is a draft for teacher review.

## Common mistakes

- **Counting rubrics ("uses 5 sources = 4 points").** Rewards quantity over quality. Fix: describe what good use of sources looks like.
- **Adjective ladders ("excellent, good, fair, poor").** Markers disagree; learners can't act. Fix: observable descriptors.
- **Overlapping criteria.** "Argument" and "Thesis" both penalise the same flaw. Fix: merge or redefine.
- **Too many criteria (10+).** Slow, and marks get spread so thin nothing matters. Fix: 3–6.
- **Rubric as hidden scoring key.** Learners never see it until the grade. Fix: share it with the brief and use it for self-check.
- **Grade + comment together.** Learners often look at the grade and ignore the comment. Fix: for formative work, return comments first; give the grade after the learner responds (a common practitioner approach).
- **Feedback as editing.** Correcting every error teaches nothing. Fix: mark the pattern once, show one corrected example, ask the learner to find the rest.
- **Vague feedback ("expand this", "good work").** Fix: name the criterion, point to the line, give the next step.
- **AI marking without review.** Fix: the agent drafts; the teacher confirms levels on every piece before release.

## Verify before done

Show:
1. The objective → criterion map.
2. A dry run: score one sample (provided or invented and clearly labelled as invented) and show the evidence used for each criterion level.
3. A descriptor scan: list any vague words found (good, adequate, appropriate, some, many) and the replacement.
4. The weight table and the grade conversion; check totals add up.
5. For feedback: each comment checked for goal/now/next and ≤ the word limit.

## Handover

- `rubric.md` (teacher version: criteria, levels, descriptors, weights, conversion) and `rubric-student.md` ("I can" version).
- Optional `rubric.csv` for LMS import (criterion, level, points, description).
- `comment-bank.md` (criterion × level → feed-forward comments).
- Feedback documents per piece, anonymised, marked "draft for teacher review".
- Moderation notes and anchor samples (detailed/expert).

## Examples

1. "Make a rubric for a Year 10 persuasive essay: thesis, evidence, counter-argument, structure, style." → analytic 5 × 4 with weights, student version, conversion table.
2. "Single-point rubric for a first draft of a lab report." → criteria in the middle column, blank concern/beyond columns, three guiding questions.
3. "Give feedback on this student's paragraph using my rubric: <paste>." → level per criterion with quoted evidence, one strength, two next steps, a redraft task.
4. "Build a comment bank for marking 120 history essays quickly but specifically." → criterion × level comments with fill-in slots for evidence.
5. "Our department grades inconsistently; set up a moderation process for the Year 12 coursework rubric." → expert: calibration protocol, agreement check, descriptor revisions.

## References

- `references/rubric-types.md`: decision guide, templates for holistic, analytic, single-point and checklist, descriptor-writing rules. Read before designing.
- `references/feedback-models.md`: feed up/back/forward, four feedback levels, glow-and-grow, comment bank pattern, moderation protocol. Read before writing feedback.
- `references/sources.md`: sources.
