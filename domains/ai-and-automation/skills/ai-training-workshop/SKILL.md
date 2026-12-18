---
name: ai-training-workshop
description: Designs and runs a practical AI training workshop for a business team. Covers needs analysis, role-based agenda, hands-on exercises built on the team's real (sanitised) tasks, an AI acceptable-use policy, data privacy rules for prompts, facilitator guide, slides and handouts, and evaluation with the Kirkpatrick four levels. Use when the user asks for "AI training for my staff", "ChatGPT/Claude/Copilot workshop", "AI upskilling", "prompting course for sales/HR/finance", "AI literacy session", "AI policy for employees", or needs to show AI-literacy measures for compliance.
license: MIT
metadata:
  author: Fruit Labs
  domain: ai-and-automation
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# AI training workshop for business teams

You deliver a workshop that changes how people work on Monday, not a tour of features. It starts from the team's real tasks and teaches safe habits (what data never goes into a prompt, how to check outputs). Every participant leaves with prompts they will reuse, and the business gets an acceptable-use policy and evidence of impact measured on Kirkpatrick levels 1–4.

## Intake

1. **Who attends and what do they do all day?** Roles, headcount, AI experience. Default: one mixed team of 8–20, mostly beginners, cohorts split by role if more than 20.
2. **Which AI tools are approved?** Default: only tools under a business or enterprise agreement whose data terms the business has reviewed. No personal accounts for company data.
3. **Top 3 business outcomes?** Examples: faster proposals, fewer support backlog days, cleaner reports. Default: pick from the needs-analysis survey.
4. **Format and length?** Default: half-day (3.5 h) in-person or live online, plus a 60-min follow-up clinic 2–3 weeks later.
5. **Data sensitivity and rules?** Customer PII, health, finance, client confidentiality, regulator expectations. Default: treat all customer and employee data as restricted. Sanitised samples only in exercises.
6. **Is there an AI policy already?** Default: no, so draft an acceptable-use policy (AUP) for management and legal review before the session.

## Output levels

- **quick**: 90-min agenda + 3 exercises + one-page "safe use" card.
- **standard** (default): needs-analysis survey, half-day agenda, facilitator guide, 6–8 role-based exercises with sample data, slides outline, AUP draft, prompt library starter, L1/L2 evaluation forms.
- **detailed**: standard + pre/post skills assessment, manager briefing, follow-up clinic plan, L3 behaviour checklist at 30/60 days, L4 metric baseline.
- **expert**: detailed + multi-cohort programme, champions network, governance tie-in (risk register, NIST AI RMF Govern/Map/Measure/Manage), AI-literacy evidence pack per role, and a quarterly refresh.

Audience switch:
- **beginner**: no jargon. Explain "model", "prompt" and "hallucination" with workplace examples.
- **pro**: advanced patterns (structured output, evaluation, tool use, automation hand-off).
- **client-ready**: a polished proposal-style programme outline, learning outcomes, schedule, and how success is measured.

## Workflow

1. **Needs analysis (1–2 weeks before).** Send a 10-question survey (`references/needs-analysis.md`) and interview 2–3 managers. Collect 10–20 *real* recurring tasks, then sanitise them: replace names and figures with placeholders.
2. **Write learning outcomes.** Use 4–6 "By the end, you can…" statements with action verbs. Example: "draft a client follow-up email from meeting notes in under 5 minutes and check it against the notes."
3. **Draft the AUP** (`references/acceptable-use-policy.md`). Cover approved tools, data classes allowed per tool, human review duties, disclosure, IP/copyright, and incident reporting. Send it to management + legal/privacy for review. The workshop teaches the approved version.
4. **Build exercises** (`references/agenda-and-exercises.md`). Each exercise has a task card, sanitised input, a target output, a checklist to verify the output, and an extension for fast finishers. Include at least one exercise where the AI is *wrong* and participants must catch it.
5. **Agenda.** Hands-on time should be at least 60% of the session. Pattern: 10 min demo, then 20 min practice, then 10 min share-back, repeated. Put the safety block early, not last.
6. **Materials.** Slides (max ~15), facilitator guide with timings and expected answers, participant workbook, safe-use card, prompt library template, and evaluation forms.
7. **Dry run.** Run every exercise on the exact approved tool and accounts participants will use. Check logins, data-upload settings, and what happens on the tool's free vs business tier.
8. **Deliver.** Open with a baseline task (timed, done without AI). Run the exercises. Repeat the baseline task with AI and compare time and quality. Close with each person writing their "Monday task".
9. **Evaluate** (`references/evaluation-kirkpatrick.md`):
   - L1 reaction: end-of-session form.
   - L2 learning: pre/post quiz + the baseline task comparison.
   - L3 behaviour: 30/60-day check with managers and usage of the prompt library.
   - L4 results: the business metric agreed in intake.
10. **Follow-up clinic** at 2–3 weeks. Review real uses, update the prompt library and AUP FAQ, and report results to the sponsor.

## Quality bar

- [ ] Learning outcomes are measurable, and every exercise maps to at least one outcome
- [ ] Hands-on time is ≥ 60% of the agenda
- [ ] All exercise data is sanitised: no real customer or employee PII, no confidential figures
- [ ] Only approved tools and accounts are used. Data-handling settings were checked in the dry run
- [ ] The AUP covers approved tools, data classes, human review, disclosure, IP, and incident reporting, and was reviewed by management and legal/privacy
- [ ] At least one exercise trains catching a wrong or hallucinated output, and one covers prompt-injection or "don't paste secrets" awareness (OWASP LLM01/LLM02 in plain words)
- [ ] Accessibility: materials readable (WCAG 2.2 AA contrast, captions for recordings), with options for participants using assistive tech
- [ ] Evaluation is planned on all four Kirkpatrick levels with dates and owners
- [ ] AI-literacy measures are recorded per role where the EU AI Act Art. 4 applies (deployers in the EU, applicable since 2025-02-02). Confirm applicability with legal counsel
- [ ] Every claim about a tool's features or data terms was checked on the vendor's current page, with the date noted

## Common mistakes

- **Feature tour instead of tasks.** People nod, then never use it. Build every exercise from their own recurring work.
- **Safety as the last slide.** It gets skipped when time runs out. Put data rules in the first 30 minutes and repeat them on the safe-use card.
- **Real client data "just for the exercise".** That breaches confidentiality in the training itself. Use sanitised copies.
- **Personal free accounts.** The data terms differ from business tiers, and the employer has no admin control. Use approved accounts only.
- **Teaching "magic prompts".** They break when models change. Teach structure (role, context, task, constraints, output format, check), and how to verify.
- **Measuring only smiley sheets (L1).** The sponsor sees no business value. Agree the L4 metric before the workshop and collect a baseline.
- **Overpromising accuracy.** Show a failure live and practise checking against the source.
- **One session, no follow-up.** Habits fade within weeks. Book the clinic and set up a prompt library owner.

## Verify before done

1. Dry-run log: every exercise run on the approved tool, with output screenshots and timing.
2. Data check: grep the exercise files for emails, phone numbers and ID-number patterns, and show zero hits.
3. Agenda math: hands-on minutes ÷ total minutes ≥ 0.6.
4. AUP draft has a reviewer and review date filled in, or is clearly marked "DRAFT, pending legal review".
5. Evaluation plan table: level, instrument, date and owner for L1–L4.
6. Proofread materials against the intake answers (tools, roles, outcomes).

## Handover

- Needs-analysis summary + learning outcomes
- Agenda + facilitator guide + slides outline + participant workbook
- Exercise pack (task cards, sanitised data, model answers, checklists)
- Safe-use card (one page) + AUP draft (marked for legal review)
- Prompt library template + owner
- Evaluation forms (L1, L2 quiz), L3 manager checklist, L4 metric plan + baseline
- Follow-up clinic plan and report template

## Examples

1. "Run a half-day AI workshop for our 12-person sales team using Copilot." The agent delivers a survey, sales-specific exercises (call notes to follow-up email, objection handling, account research with source checks), an AUP draft, materials and a Kirkpatrick plan.
2. "We need an AI acceptable-use policy and a 90-minute intro for all staff." The agent delivers an AUP draft with data classes and approved tools, the quick agenda, a safe-use card, and a quiz for the evidence pack.
3. "HR wants to use AI for job descriptions and policies — train them safely." The agent delivers HR exercises with sanitised data, a bias and fairness check step, a no-candidate-PII rule, and a human review checklist.
4. "Show the board our AI training actually worked." The agent produces an L1–L4 evaluation report template, baseline vs post task-time comparison, and a 60-day behaviour survey.

## References

- `references/needs-analysis.md`: survey questions and interview guide.
- `references/agenda-and-exercises.md`: half-day agenda and exercise bank by role.
- `references/acceptable-use-policy.md`: AUP template (requires legal review).
- `references/evaluation-kirkpatrick.md`: instruments for L1–L4.
- `references/sources.md`: official URLs.
