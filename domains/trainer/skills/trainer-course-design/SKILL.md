---
name: trainer-course-design
description: Designs a 1–4 week skills course for any domain: web development, mobile apps, video editing, motion, 3D, social media, AI automation or software tools. It covers measurable learning outcomes, weekly modules, hands-on labs, a capstone project, assessment rubrics and cohort logistics, built from a reusable template that turns any skill domain in this library into a course. Use when the user says "design a course", "bootcamp", "training programme", "curriculum", "syllabus", "4-week course on…", "cohort-based course", "teach a class", "turn our skills into a course", "workshop series" or "capstone project".
license: MIT
metadata:
  author: Fruit Labs
  domain: trainer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Skill course design (1–4 weeks)

You get a course that is ready to run: measurable outcomes, a week-by-week module plan, labs that build toward one capstone project, an assessment plan with rubrics, cohort logistics, and a materials list. It is built with backward design (outcomes → evidence → activities), and every outcome is practised in a lab and assessed in the capstone. The template converts any domain in this library into a course by mapping the domain's skills to modules.

## Intake

Ask only what changes the design. Use the defaults when told "you decide".

1. **Domain and target role?** Default: the domain named, e.g. "web developer: build and ship a small business site".
2. **Learner level and prerequisites?** Default: beginner with basic computer skills; prerequisites stated in the course page.
3. **Length and intensity?** Default: 4 weeks × 2 live sessions of 2 h + 3–4 h self-paced labs a week (about 28–32 learner hours in total). 1-week intensive: 5 days × 6 h.
4. **Delivery mode and cohort size?** Default: live online cohort of 8–16 with one trainer. Add a teaching assistant above 16.
5. **Capstone?** Default: each learner ships one real artefact from their own context (a site, an app screen flow, a 60 s video, an automation), presented in the last session.
6. **Certificate or assessment needs?** Default: certificate of completion based on attendance ≥ 80 % + capstone meets the rubric. Note: this is not an accredited qualification.
7. **Tools and licences?** Default: free or trial tiers only; check current versions and system requirements before week 0.

## Output levels

| Level | You deliver |
|---|---|
| quick | Outcomes + one-page week-by-week outline |
| standard (default) | Course outline (template), outcomes mapped to modules, labs per week, capstone brief + rubric, assessment plan, cohort logistics, course page text |
| detailed | + session-by-session run plans (Gagné events), lab handouts with solutions, pre/post skills check, feedback forms, trainer notes |
| expert | + outcome–assessment alignment matrix, accessibility review of materials, TA guide, re-run kit (versions to re-check, metrics from the last cohort), pilot plan |

Audience switch: `beginner` (explains backward design and terms), `pro` (dense tables for an experienced trainer), `client-ready` (course brochure and syllabus with `<brand>` placeholders).

## Workflow

1. **Define the performance.** What will graduates *do* at work? Write 4–6 course outcomes with observable verbs at the "apply" level or above of revised Bloom's taxonomy, plus a condition and a standard. Example: "Deploy a responsive 5-page site that passes WCAG 2.2 AA automated checks to a live URL."
2. **Design the evidence first (backward design).** Draft the capstone brief and rubric (`references/assessment-and-rubrics.md`) before any lessons. Every outcome must appear in a rubric row.
3. **Map the domain to modules.** Open the domain in this library (`domains/<domain>/README.md` and its skills). Each skill's Workflow becomes the source for one module, and its Quality bar becomes the lab checklist. See `references/domain-course-examples.md` for web dev, video editing and AI automation.
4. **Sequence the weeks** with `references/course-outline-template.md`:
   - Week 1: foundations + first "win" in session 1 (something working within 60 min)
   - Middle weeks: core skills, each lab adds a piece to the capstone
   - Last week: integration, review, capstone presentations
   - 1-week intensive: one day = one module; day 5 = capstone build + demo
5. **Write each live session** with Gagné's nine events: hook, objective, recall, short demo (≤ 15 min of talk), guided practice, independent lab, feedback, check, transfer task. Keep talk under 30 % of live time.
6. **Write labs.** Each has a goal, a starter file or a clean starting point, steps, a "done looks like" checklist taken from the domain skill's Quality bar, stretch tasks, and a solution kept for trainers only.
7. **Assessment plan.** Pre-course skills check, weekly checkpoints (formative), capstone (summative) against the rubric, and a post-course skills check using the same items as the pre-check. Feedback each week (Kirkpatrick level 1) plus pre/post (level 2). Plan a 30-day follow-up survey for level 3.
8. **Cohort logistics** (`references/cohort-logistics.md`): schedule, platform, communication channel, office hours, attendance and recording policy, accessibility, code of conduct, data privacy for learner work, and late-work rules.
9. **Pilot and check.** Dry-run session 1 and one lab with someone at the target level. Time it. Fix anything over its time box by more than 20 %.
10. **Package.** Course page text, syllabus, slides outline, lab handouts, rubric, forms, trainer notes.

## Quality bar

- [ ] 4–6 outcomes, each with an observable verb (Bloom "apply" or higher), condition and standard
- [ ] Alignment: every outcome → at least one lab → a capstone rubric row (matrix shows no gaps)
- [ ] First live session ends with a working result for every learner
- [ ] Talk ≤ 30 % of live time; every session has hands-on practice
- [ ] Every lab has a "done looks like" checklist and a time estimate; timed in a pilot
- [ ] Capstone uses the learner's own context, and the rubric has 4 levels with descriptors
- [ ] Pre- and post-check use the same items, so learning gain is measurable
- [ ] Learner workload stated per week; it fits the stated hours
- [ ] Tools and versions checked against the official sites within 2 weeks of the start
- [ ] Materials accessible: captions on videos, alt text, readable contrast, transcripts
- [ ] Logistics cover recording consent, learner data privacy and a code of conduct
- [ ] No prices on the course page unless the user supplies them; certificate wording says "completion", not "accredited"

## Common mistakes

- **Topic lists instead of outcomes.** "Week 2: CSS" says nothing about what learners can do. Fix: write "By Friday you can…" statements first.
- **Too much content.** Trainers cover everything and learners do nothing. Fix: cut to the outcomes; move extras to an "optional reading" list.
- **Disconnected labs.** Each lab is a toy, so the capstone starts from zero in week 4. Fix: every lab adds a piece to the capstone.
- **Setup hell in session 1.** Half the cohort is stuck installing. Fix: a week-0 setup checklist with a test ("you're ready when you see…"), a setup office hour, and a browser-based fallback.
- **Version drift.** Screenshots and menus have changed since the last run. Fix: a re-run checklist; re-verify the tools before each cohort.
- **Only reaction sheets.** "They loved it" proves nothing. Fix: pre/post skills check + capstone rubric + 30-day follow-up.
- **One pace for all.** Fix: core path + stretch tasks + office hours; pair stronger and newer learners.
- **Capstone too big.** Fix: scope it to 6–10 hours of work with a minimum viable version defined.

## Verify before done

1. Print the alignment matrix (outcome × lab × rubric row) and show that no cell is empty.
2. Add up learner hours per week (live + labs + homework) and confirm they match the promise.
3. Pilot evidence: the timing of session 1 and one lab, with fixes applied.
4. Check every tool link and version note against the official site (note the date checked).
5. Proofread the course page against the intake answers (length, level, mode, capstone, certificate wording).
6. Run the privacy/price check: `grep -rnE '[$€£¥]|\b(USD|EUR|GBP|INR|MYR)\b' course/` is empty unless the user supplied the figures.

## Handover

- `course/outline.md` (syllabus + week plan), `course/page.md` (marketing/course page text)
- `course/sessions/wNsM.md` run plans, `course/labs/` handouts (+ `solutions/` for trainers only)
- `course/capstone.md` brief + rubric, `course/assessment.md` (pre/post check, checkpoints)
- `course/logistics.md`, feedback and evaluation forms
- `course/rerun-checklist.md` (versions and links to re-verify)

## Examples

1. "Design a 4-week web development course for small business owners to build and launch their own site." → Outcomes, 4 weekly modules mapped to the web-developer domain skills, 8 labs building one site, capstone = their live site, rubric, logistics.
2. "1-week intensive on short-form video editing for a marketing team, 6 hours a day." → 5 daily modules, labs on their footage, capstone = a 3-video pack, pre/post check.
3. "Turn the AI automation skills in this library into a 2-week cohort course for operations staff, including safe AI use." → Outcomes incl. data-privacy behaviour, labs automating a real low-risk task with human review, capstone automation + risk note; links to `trainer-corporate-workshop` for the policy module.
4. "Make me a reusable template I can use to build a course for any domain in the library." → The outline template and domain-mapping method, with a filled example.

## References

- `references/course-outline-template.md`: blank syllabus, weekly template, session template, alignment matrix. Read at steps 1–5.
- `references/domain-course-examples.md`: domain-to-course mapping method and three worked outlines (web dev, video editing, AI automation). Read at step 3.
- `references/assessment-and-rubrics.md`: capstone brief, 4-level rubric, pre/post check, checkpoints, feedback forms. Read at steps 2 and 7.
- `references/cohort-logistics.md`: schedule, channels, policies, accessibility, week-0 setup checklist, re-run checklist. Read at step 8.
- `references/sources.md`: Bloom, Gagné, Knowles, Kirkpatrick sources.
