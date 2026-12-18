---
name: trainer-one-to-one-training
description: Plans and runs 1-to-1 hands-on training or coaching for one learner. It covers a skills baseline, learner goals, sessions built on "I do, we do, you do" pairing, practice tasks on the learner's own project, session notes, homework and a progress tracker. Use when the user says "1-on-1 training", "one-to-one coaching", "mentor a junior", "teach my client to use their new website/app/CMS", "private lessons in video editing/coding/AI tools", "tutoring plan", "training handover after the project", "session notes" or "progress tracker for a learner".
license: MIT
metadata:
  author: Fruit Labs
  domain: trainer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# 1-to-1 hands-on training

You get a personal training plan and the material to run it: a skills baseline, goals the learner wrote with you, a session plan per meeting built on gradual release ("I do, we do, you do"), practice tasks on the learner's own project, session notes, homework, and a progress tracker that shows movement against the baseline. The standard: by the last session, the learner does the target tasks alone, on their own work, without prompts, and you have evidence of it.

## Intake

Ask only what changes the plan. Use the defaults when told "you decide".

1. **Skill area and the learner's real project?** Default: the tool or system just delivered (e.g. their new site's CMS) and their live content.
2. **Learner's starting level?** Default: unknown → run the baseline in session 1 (`references/baseline-and-goals.md`).
3. **Goal: what should they be able to do alone, by when?** Default: 3–5 "can do" statements, e.g. "publish a blog post with images and SEO fields", reached by the final session.
4. **Number and length of sessions?** Default: 4 × 90 min, weekly, online with screen share. Handover training after a project: 2 × 60 min.
5. **Between-session time?** Default: 1–2 h of homework a week.
6. **Recording allowed?** Default: yes for the learner's own reference, with written consent; you keep no copy unless agreed.
7. **Accessibility or language needs?** Default: ask once, privately, and adapt (captions, pace, larger UI, written steps).

## Output levels

| Level | You deliver |
|---|---|
| quick | One session plan + a cheat sheet of the steps taught |
| standard (default) | Baseline, goals, 4-session plan, session notes template filled after each session, homework, progress tracker |
| detailed | + per-session practice tasks graded by difficulty, quick-reference guide for their system, recorded-demo list, a final "solo run" assessment |
| expert | + a skills matrix across several learners or roles, a maintenance runbook so they can train the next person, a 30-day follow-up check |

Audience switch: `beginner` (plain words, one action at a time, screenshots), `pro` (peer-level coaching, focus on judgement and edge cases), `client-ready` (branded plan and tracker with `<brand>` placeholders).

## Workflow

1. **Before session 1.** Send a 5-question pre-form: their goal, current use, what frustrates them, their device/OS/browser, and when they'd use the skill. Get access to *their* project (a staging copy, sandbox account or sample files). Never train on live production data you could break; never ask for their passwords. They log in themselves.
2. **Session 1: baseline + goals (first 30 min).**
   - Run the baseline: they try 4–6 real tasks while you watch silently, and you score each 0–3 (`references/baseline-and-goals.md`).
   - Turn the gaps into 3–5 "I can…" goals with them. Adults learn best when they see why it matters to their own work (Knowles).
   - Agree on the plan and the session rhythm.
3. **Plan each session** with `references/session-plan-and-notes.md`. The 90-min shape:
   - 0–10 recap the homework; the learner shows, not tells
   - 10–25 **I do**: demonstrate one skill on their project; think aloud; they take notes
   - 25–50 **We do**: they drive, you navigate; prompt with questions, not instructions
   - 50–75 **You do**: a new practice task on their project; you stay silent unless they are stuck for over 2 min
   - 75–85 reflect: what was hard, what to remember; they write the steps in their own words
   - 85–90 set the homework and confirm the next date
4. **Practice tasks** use their own content, graded from easy to hard: copy a worked example → change a variable → do a new case → fix a broken case → teach it back. Examples by domain are in `references/session-plan-and-notes.md`.
5. **Pairing rules.**
   - The learner holds the keyboard and mouse in "we do" and "you do".
   - Ask "What would you try next?" before you tell them.
   - Let them make safe mistakes. Stop them only before data loss or a live publish they didn't intend.
   - Explain *why* once, then *how*.
6. **After each session (within 24 h).** Send the notes: what we covered, their steps in their words, homework, and resources. Update the tracker.
7. **Homework**: 1–3 tasks, about 30–60 min each, on their real work. Each has a "done looks like" line. Start the next session by reviewing it.
8. **Final session: solo run.** The learner does the target tasks end to end without help. Score them against the baseline. Hand over the quick-reference guide and the tracker.
9. **30-day follow-up (detailed/expert).** A 15-min check: are they using it? What's blocking them? Use this to propose a refresher if needed.

## Quality bar

- [ ] Baseline scored on real tasks (0–3 scale), not a self-rating only
- [ ] 3–5 "I can…" goals, written with the learner, each observable
- [ ] Every session follows I do → we do → you do, and the learner drives for ≥ 50 % of the time
- [ ] Practice uses the learner's own project or content (or a safe copy of it)
- [ ] Notes sent within 24 h, with the learner's own written steps
- [ ] Homework has a "done looks like" line and is reviewed next session
- [ ] Tracker shows the baseline vs. the current score per goal
- [ ] Final solo run is observed, and each goal is marked met / not yet
- [ ] No passwords shared; no training on live data that could break; recording consent written
- [ ] Accessibility needs asked for and met (captions, pace, written steps)

## Common mistakes

- **Trainer drives the mouse.** It looks fast, but they learn nothing. Fix: hands off; navigate with words.
- **Teaching the whole tool.** Feature tours are forgotten by the next week. Fix: teach only the tasks in their goals, in the order they'll use them.
- **Generic demo data.** They can't transfer it to their own work. Fix: practise on their content or a safe copy of it.
- **Rescuing too early.** You jump in after 10 seconds. Fix: wait; ask "What does the screen tell you?"; give a hint, not the answer.
- **No written steps in their words.** Your notes use your vocabulary. Fix: they write the steps during reflection; you tidy them up only.
- **Skipped homework review.** The next session builds on sand. Fix: the first 10 min is always "show me".
- **No baseline,** so progress can't be shown. Fix: score session 1 and re-score at the end on the same tasks.
- **Unsafe access.** Sharing admin passwords in chat. Fix: they log in; use roles or sandbox accounts; revoke temporary access after training.

## Verify before done

1. Tracker: every goal has a baseline score, a latest score, and a date. Show it.
2. Solo run evidence: a checklist of the target tasks the learner did alone (or a short recording they own), with any "not yet" items given a plan.
3. Notes for each session exist and were sent (dates listed).
4. Re-read the intake goals; each one is met, or has a reason and a next step.
5. Run the privacy check on the files you hand over: `grep -niE 'password|passwd|token|secret' notes/*.md` returns nothing.

## Handover

- `training-plan.md` (goals, sessions, dates)
- `baseline.md` + `progress-tracker.md` (before/after scores)
- `notes/session-0N.md` for each session
- `quick-reference.md`: the learner's steps for each goal, in their words, with screenshots if helpful
- Homework list with "done looks like" lines
- Next steps: refresher offer, related course (`trainer-course-design`) or team workshop (`trainer-corporate-workshop`)

## Examples

1. "Plan four 1-to-1 sessions to teach a café owner to update their new website: menus, opening hours, blog posts and photos." → Baseline tasks, goals, 4 session plans with I do / we do / you do on their CMS, homework, tracker.
2. "I'm mentoring a junior developer on Git and code review using our real repo. Build me the plan and session notes template." → Baseline on branch/commit/PR tasks, graded practice on a sandbox branch, pairing rules, tracker.
3. "One-to-one video editing lessons for a creator on their own footage, beginner level, 6 sessions." → Baseline edit, goals (cut, captions, audio levels, export), practice on their clips, homework per week.
4. "After session 2 today: the learner got scheduled posts but struggled with image alt text. Write the session notes and homework." → Notes in the template, the learner's steps, targeted homework, tracker update. (Use the learner's name only in private notes, never in shared templates.)

## References

- `references/baseline-and-goals.md`: pre-form, baseline task design, 0–3 scoring, goal writing. Read at steps 1–2.
- `references/session-plan-and-notes.md`: 90/60-min session plans, practice-task ladder with domain examples, notes and homework templates. Read at steps 3–7.
- `references/progress-tracker.md`: tracker table, solo-run checklist, 30-day follow-up. Read at steps 6–9.
- `references/sources.md`: andragogy, gradual release, Gagné, Bloom.
