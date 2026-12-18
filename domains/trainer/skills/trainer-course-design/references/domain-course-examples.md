# Turning any library domain into a course

## Mapping method

1. Open `domains/<domain>/README.md` and list its skills.
2. Choose the 3–6 skills that serve the target role. Not every skill belongs in a beginner course.
3. For each chosen skill:
   - its **Workflow** steps → the module's session content (simplify for the level)
   - its **Quality bar** → the lab "done looks like" checklist and the rubric rows
   - its **Common mistakes** → the trainer's "watch for" notes and the debugging labs
   - its **Examples** → lab and capstone prompts
4. Order the modules by dependency (what must exist before what).
5. Choose one capstone that touches every module.
6. Fit to the length: 1 week = 1 module a day; 2 weeks = 2–3 modules a week; 4 weeks = 1–2 modules a week + integration week.

Always check tool versions and platform rules on official sites before each cohort. The domain skills note what to re-check.

## Example A: 4-week web development course (beginner)

Outcome headline: build and launch a small business website that passes accessibility and performance checks.

| Week | Theme | Labs (each adds to the capstone) | Source skills (web-developer domain) |
|---|---|---|---|
| 0 | Setup | Editor, Git, hosting account, "hello world" live | |
| 1 | Structure + content | L1 semantic HTML for 3 pages; L2 Git commit and push | landing page / frontend skills |
| 2 | Layout + responsive | L3 responsive layout; L4 forms with validation | frontend skills |
| 3 | Quality | L5 accessibility pass (WCAG 2.2 AA automated + keyboard); L6 performance + SEO basics | frontend / landing page skills |
| 4 | Ship | L7 deploy to a live URL with a custom domain; demo day | deployment-related skills |

Capstone: the learner's own 3–5 page site, live, with an accessibility report. Rubric rows: structure, responsive, accessibility, performance, deployment, presentation.

## Example B: 1-week video editing intensive (marketing team)

Outcome headline: edit and export platform-ready short videos from raw footage, on brand.

| Day | Module | Labs | Source skills (motion-and-audio / social-media-manager) |
|---|---|---|---|
| 1 | Project setup, ingest, story cut | Organise bins; rough cut 60 s | editing skills |
| 2 | Pacing, B-roll, captions | Tighten to 30 s; burned-in captions | editing + captions skills |
| 3 | Audio | Clean voice, music bed, loudness to the platform target | audio skills |
| 4 | Graphics + brand | Lower thirds, logo, colour basics | motion skills |
| 5 | Export + publish pack, capstone | 3-video pack: vertical + square; thumbnail; caption copy | social-media skills |

Capstone: a 3-video pack from the team's own footage. Rubric rows: story, pacing, audio, captions/accessibility, brand, export specs.

## Example C: 2-week AI automation course (operations staff)

Outcome headline: automate one low-risk repetitive task with an approved AI tool, with human review and a risk note.

| Week | Sessions | Labs | Source skills |
|---|---|---|---|
| 1A | Safe AI use: policy, data classes, what never goes into public tools, verifying outputs | L1 classify 10 sample data items as OK / anonymise / never | `trainer-corporate-workshop` AI module |
| 1B | Prompt patterns: role, context, task, format, examples, constraints | L2 rewrite 5 weak prompts; L3 test against a checklist | |
| 2A | Workflow automation: trigger → steps → AI step → human review → output | L4 build the flow on sample (fake) data | software-solutions / automation skills in the library |
| 2B | Measure + hand over, capstone demo | L5 time saved log; risk note; runbook | |

Capstone: one working automation on anonymised or synthetic data, with a human-review step, an error path, a risk note (data, accuracy, who checks) and a runbook. Rubric rows: works end to end, data handling, verification step, documentation, measured benefit.

## Other domains (quick mapping)

| Domain | Typical capstone |
|---|---|
| mobile-developer | A 3-screen app running on a device, with an accessibility check |
| desktop-developer | A small signed desktop utility with an installer |
| 3d-artist | A 10 s product turntable render with lighting and materials |
| social-media-manager | A 2-week content calendar + 6 produced posts + caption set |
| devops-and-qa | A CI pipeline with tests and a deploy to staging |
| software-solutions | A configured plugin or integration with docs |
