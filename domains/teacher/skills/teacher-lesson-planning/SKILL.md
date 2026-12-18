---
name: teacher-lesson-planning
description: Designs lesson plans, unit plans, schemes of work and whole courses with backward design (Understanding by Design), revised Bloom's taxonomy and measurable learning objectives, plus an alignment matrix that ties every objective to an activity and an assessment. Use when the user asks for a lesson plan, unit plan, scheme of work, syllabus, course outline, curriculum map, workshop agenda, training session, "plan my class", "write learning objectives", "make this lesson more engaging" or "align my assessments to outcomes", for schools, universities, tutoring or corporate training.
license: MIT
metadata:
  author: Fruit Labs
  domain: teacher
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Lesson plans and curriculum design

You get a plan a substitute teacher could run tomorrow: measurable objectives written with revised-Bloom verbs, the evidence that will prove each one was met (designed before the activities, as Understanding by Design requires), a timed lesson sequence with checks for understanding, differentiation, and an alignment matrix in which every objective has at least one activity and one assessment, and nothing is assessed that was never taught.

## Intake

Ask only what changes the plan. If the user says "you decide", use the default and state it at the top.

| # | Question | Default |
|---|---|---|
| 1 | Learners: age/grade or level, group size, prior knowledge? | Mixed-ability class of 25–30 with the usual prior course content, no prerequisites assumed beyond it |
| 2 | Scope: one lesson, a unit (how many lessons), or a full course? Lesson length? | One lesson of 50 minutes |
| 3 | Standard or syllabus the plan must hit (paste the outcome codes or text)? | No external standard; write objectives from the topic and say so |
| 4 | Setting and constraints: in person / online / hybrid, devices, lab, materials? | In person, whiteboard + projector, no student devices |
| 5 | Learner needs: EAL/ELL, SEN/IEP, gifted, very mixed levels? | Build in one support and one stretch option per main task |
| 6 | Output style: teacher-facing plan, student-facing handout, or both? | Teacher-facing plan + a one-slide "today we will" for students |

## Output levels

- **quick**: 3 objectives, a timed outline (5–7 rows), one exit ticket.
- **standard** (default): full lesson plan template (see `references/templates.md`), alignment matrix, checks for understanding every 10–15 minutes, differentiation row, materials list.
- **detailed**: unit plan with UbD Stage 1–3 page, essential questions, a GRASPS performance task with rubric outline, lesson-by-lesson sequence, formative assessment calendar.
- **expert**: course or curriculum map: outcomes across terms, spiral/prerequisite graph, assessment blueprint across the course, coverage and load audit, review against the external standard line by line.
- Audience switch: `beginner` (new teacher: explain why each step is there, script key teacher talk), `pro` (terse plan, no pedagogy explanation), `client-ready` (for a department head, school leader or training client: clean formatting, rationale section, standards references).

## Workflow

1. **Pin the destination (UbD Stage 1).**
   - Copy the standard/outcome text verbatim if given. Unpack it: nouns = content (what), verbs = cognitive process (how well).
   - Write a **transfer goal** (what learners do with it on their own, in a new situation) for units and courses.
   - Write 1–3 **enduring understandings** ("Students will understand that …", a full-sentence generalisation, not a topic) and 1–3 **essential questions** (open, arguable, recurring) for units.
   - Write **objectives**: `By the end of the lesson, learners will be able to <one observable verb> <content> <condition/criterion>.` One verb per objective. Use `references/blooms-verbs.md` to place each one on the cognitive-process × knowledge grid.
   - Lesson: 1–3 objectives. Unit: 4–8. If you have more, you are listing activities, not outcomes.
2. **Design the evidence (Stage 2) before any activity.**
   - For each objective, choose the assessment that matches its level: Remember/Understand → retrieval quiz, explain-in-own-words, concept map; Apply → novel problem; Analyze → compare/categorise/diagnose a flawed example; Evaluate → judge against criteria and justify; Create → produce an original product (performance task + rubric).
   - Write the exit ticket and the success criteria now. If you can't write the question that proves the objective, rewrite the objective.
   - Units: draft one GRASPS performance task (Goal, Role, Audience, Situation, Product, Standards) for the transfer goal.
3. **Plan the learning (Stage 3).**
   - Sequence: hook/retrieval starter (5 min) → new content in chunks of ≤10–15 min → guided practice → independent practice → check for understanding → exit ticket. Use WHERETO as a checklist (see `references/ubd.md`).
   - Every chunk ends with a check for understanding that all learners answer (mini whiteboards, hinge question, cold call with no hands up, polling), not "any questions?".
   - Write minute timings that add up to the lesson length. Leave 3–5 minutes slack in a 50-minute lesson.
   - Differentiation: support (worked example, sentence starters, partially completed table) and stretch (transfer question, constraint added) for the main task, plus accommodations named in intake.
4. **Build the alignment matrix** (`references/templates.md`): rows = objectives; columns = Bloom level, activity(ies), formative check, summative evidence, success criteria. Then audit:
   - every objective has ≥1 activity at the same or higher Bloom level and ≥1 assessment at the same level;
   - every assessment item traces back to an objective;
   - time spent roughly matches objective weight.
5. **Write the plan** in the template. Add materials list, teacher prep steps, key vocabulary, likely misconceptions with the response for each, and homework/retrieval follow-up spaced 1–7 days later.
6. **Units and courses:** add the sequence map (prerequisites first, spiral back to earlier ideas with retrieval), a formative-check calendar, and the summative blueprint (hand to `teacher-quiz-exam-builder`). For rubrics, hand to `teacher-rubrics-feedback`.
7. **Run the verify checklist** below and fix before delivering.

## Quality bar

- [ ] Every objective has exactly one observable verb (no "understand", "know", "learn", "appreciate", "be aware of" as the objective verb).
- [ ] Each objective is placed on the revised Bloom grid (process + knowledge type), and the set is not all Remember/Understand unless the brief demands it.
- [ ] Stage 2 evidence was written before Stage 3 activities (UbD backward design) and is shown in the plan.
- [ ] Alignment matrix: no orphan objectives, no orphan assessments, Bloom level of the assessment equals the objective's.
- [ ] Timings add up to the stated lesson length, with slack.
- [ ] A check for understanding that every learner answers appears at least every 10–15 minutes of instruction.
- [ ] Success criteria are written in student-facing language.
- [ ] At least one support and one stretch path for the main task; named accommodations addressed.
- [ ] Likely misconceptions listed with a planned response.
- [ ] Retrieval of prior learning at the start and a spaced follow-up after the lesson.
- [ ] If a standard was given, each outcome code appears in the matrix.

## Common mistakes

- **Activity-first planning ("we'll do a poster on volcanoes").** Fun tasks chosen before outcomes produce busy lessons with no evidence of learning. Fix: write the exit ticket first, then ask whether the poster produces that evidence.
- **"Students will understand photosynthesis."** Not observable, not assessable. Fix: "Explain, using the terms reactant and product, why a plant in the dark stops producing glucose."
- **Verb-level mismatch.** Objective says "evaluate", assessment is a recall quiz. Fix: alignment audit row by row; rewrite either the objective or the item.
- **Treating Bloom as a ladder learners must climb in order.** Learners can analyse a case before they can define every term; and verb lists are inconsistent across institutions. Fix: use the verb as a hint, judge the level by what the task actually requires.
- **Content stuffing.** Six objectives in 50 minutes means none are reached. Fix: 1–3 objectives per lesson; move the rest to the next lesson or homework.
- **"Any questions?" as the only check.** Silence is not understanding. Fix: hinge questions or whole-class response with a planned "if <40% right, reteach this way" branch.
- **Lecture blocks of 30+ minutes.** Fix: chunk to ≤10–15 minutes, each followed by active processing.
- **Differentiation that only lowers the ceiling.** Fix: scaffold the route, keep the same objective; give stretch through depth, not more of the same.
- **No plan B.** Tech fails, the class is faster than expected. Fix: a no-tech fallback and an extension task in every plan.

## Verify before done

Show the user, in the reply:
1. The alignment matrix with an "audit" line: `objectives: N, all with activity: yes/no, all with assessment: yes/no, orphan items: 0`.
2. The timing sum: `5 + 12 + … = 50 min`.
3. A verb check: list every objective verb and its Bloom level; flag any banned verb.
4. If a standard was supplied: a coverage list `code → objective #`.
5. Re-read the intake answers and confirm each constraint (devices, length, needs) is honoured.

## Handover

- `lesson-plan.md` (or unit/course plan) using the template.
- Alignment matrix (Markdown table; CSV on request for spreadsheets).
- Student-facing slide/handout text: objectives as "I can …", success criteria, exit ticket.
- Notes for the teacher: misconceptions, materials prep, what to look for in exit tickets and how to adjust the next lesson.
- Pointers: quiz/exam → `teacher-quiz-exam-builder`; rubric → `teacher-rubrics-feedback`.

## Examples

1. "Plan a 50-minute Year 8 science lesson on photosynthesis for a mixed-ability class with 4 EAL students." → standard plan: 3 objectives, timed sequence, hinge question, EAL supports, exit ticket, matrix.
2. "Build a 6-week unit on persuasive writing for grade 10, aligned to these standards: <paste>." → detailed: UbD Stage 1–3 page, essential questions, GRASPS task, lesson sequence, matrix with standard codes.
3. "Turn this 2-hour onboarding talk into an interactive workshop for new sales staff; they must be able to handle 5 common objections." → standard, client-ready: objectives at Apply level, role-play practice blocks, observation checklist as evidence.
4. "Rewrite these learning objectives so they're measurable: <list>." → quick: rewritten objectives with verb, condition, criterion and Bloom level, plus one matching assessment idea each.
5. "Map a one-year intro statistics course for first-year university students, 2 lectures + 1 lab per week." → expert: outcome map, prerequisite sequence, assessment blueprint, load audit.

## References

- `references/blooms-verbs.md`: revised Bloom's process × knowledge grid, verb bank by level, banned verbs, objective formula. Read when writing or auditing objectives.
- `references/ubd.md`: the three UbD stages, transfer/meaning/acquisition, six facets, WHERETO, GRASPS. Read for units and courses.
- `references/templates.md`: lesson plan, unit plan and alignment matrix templates. Read when producing the deliverable.
- `references/sources.md`: sources and what was verified.
