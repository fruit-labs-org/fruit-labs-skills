---
name: trainer-corporate-workshop
description: Designs and runs corporate workshops and team training, including generative AI tools training with safe use (data privacy, company policy, no confidential data in public tools, verifying outputs, prompt patterns). It covers the needs analysis with the client, half-day, full-day and multi-day agendas, hands-on labs, a facilitator runsheet, pre/post assessment, Kirkpatrick-level evaluation and a materials pack. Use when the user says "corporate training", "team workshop", "train our staff on AI", "ChatGPT/Copilot/Claude training for employees", "AI literacy training", "EU AI Act Article 4 training", "half-day workshop agenda", "lunch and learn", "workshop runsheet" or "training evaluation".
license: MIT
metadata:
  author: Fruit Labs
  domain: trainer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Corporate workshop (incl. AI tools training)

You get a workshop built for one client's people and goals: a needs analysis, an agenda at the right length, hands-on labs on realistic (never confidential) material, a minute-by-minute facilitator runsheet, pre/post assessment, an evaluation plan across Kirkpatrick's four levels, and a materials pack. For AI tools training there is a safe-use module tied to the client's own AI policy. It sits within current frameworks: the EU AI Act Article 4 AI-literacy obligation, the NIST AI RMF and its Generative AI Profile, and ISO/IEC 42001. The standard: participants show the target behaviours in the room, the sponsor gets evidence, and nobody pastes confidential data into a public tool during or after training.

## Intake

Ask only what changes the workshop. Use the defaults when told "you decide".

1. **Business goal and target behaviours?** Default: "After the workshop, staff use <tool/skill> for <2–3 named tasks> safely and check every output." The goal comes from the sponsor; the topics follow from it.
2. **Audience: roles, number, current level, mixed or not?** Default: 12–20 people from one function, mixed level; a pre-survey decides the split.
3. **Length and format?** Default: full day (6 h of content) in person. Options: 90 min awareness, half day (3–3.5 h), full day, 2–3 day programme, or a series of 2 h online sessions.
4. **For AI training: which tools are approved, and is there a written AI-use policy?** Default: train only on the approved, business-tier tools. If there's no policy, deliver a draft "interim rules" page for the client's legal/IT review. Never use unapproved tools in labs.
5. **Data classes and what's off-limits?** Default: public / internal / confidential / personal / regulated; only public data and synthetic examples go into labs.
6. **EU exposure?** Default: if the client provides or deploys AI systems in the EU, frame the session as part of their Article 4 AI-literacy measures and give them a training record.
7. **Evaluation depth?** Default: levels 1–2 on the day, a level-3 check at 30 days, and a level-4 metric agreed with the sponsor up front.

## Output levels

| Level | You deliver |
|---|---|
| quick | Agenda + slide outline + one lab + feedback form |
| standard (default) | Needs-analysis summary, agenda, runsheet, 3–5 labs, AI safe-use module (if AI), pre/post check, L1–L2 evaluation, materials pack list, follow-up email |
| detailed | + participant workbook, prompt library for their tasks, manager briefing for L3 support, 30-day L3 survey, training record for compliance files |
| expert | + multi-day programme with champions track, L4 metric plan with baseline, train-the-trainer kit, policy-gap notes for the client's legal/IT review |

Audience switch: `beginner` (gentle pace, more guided labs), `pro` (advanced patterns, edge cases, evaluation of outputs), `client-ready` (branded pack with `<brand>` and `<client>` placeholders).

## Workflow

1. **Needs analysis** (call with the sponsor + 1–2 future participants; `references/needs-analysis.md`).
   - Business goal → target behaviours → the gaps → whether training is the fix. If the cause is a missing tool, policy or process, say so.
   - Agree on the success measure (L4) and how managers will support it (L3).
   - Send a 5–8 item pre-survey to participants.
2. **Pick the format and agenda** from `references/agendas-and-runsheet.md`: 90-min awareness, half day, full day or multi-day. Rule: about 60 % hands-on, ≤ 20 min of input per block, a break every 60–90 min.
3. **For AI training, build the safe-use module** (`references/ai-safe-use-module.md`):
   - what the tools are and aren't (they predict text; they can be confidently wrong)
   - the client's policy and approved tools
   - data classes: what never goes into a public tool
   - verifying outputs (sources, numbers, code, names)
   - prompt patterns
   - bias and IP considerations
   - incident reporting
   Get the client's policy owner to review the module before the day.
4. **Design the labs** on realistic, sanitised tasks from the needs analysis. Each lab has a goal, steps, a "done looks like" checklist, and a debrief question. AI labs always include a verify step and one "spot the hallucination / data leak" exercise.
5. **Write the runsheet**: minute-by-minute, with materials, facilitation moves, breakout instructions, and contingencies (tool outage → offline lab cards; login problems → pairs share one approved account). Template in `references/agendas-and-runsheet.md`.
6. **Prepare the assessment**: a pre/post check with the same items (scenario-based), plus an in-room skill demonstration during the final lab (`references/evaluation-forms.md`).
7. **Deliver.**
   - Open with the business goal and ground rules: confidentiality, no real client data, phones.
   - Facilitate; don't lecture: explain the purpose, steps and time limit of each activity, and show instructions on screen.
   - Run the post-check and the feedback form before people leave.
8. **Follow up** within 2 working days: a summary to the sponsor (L1–L2 results, themes, risks spotted, recommendations), materials to participants, and a manager briefing for L3.
9. **Evaluate at 30 and 60–90 days**: an L3 behaviour survey/observation; the L4 metric against the baseline. Report it.

## Quality bar

- [ ] Needs analysis names the business goal, 3–5 target behaviours, the L4 metric and the L3 manager support
- [ ] Agenda is ≥ 50 % hands-on; no input block runs over 20 min; breaks every 60–90 min
- [ ] Every lab uses public or synthetic data only and has a "done looks like" checklist
- [ ] AI module covers: approved tools, data classes, "no confidential/personal data in public tools", verifying outputs, prompt patterns, bias/IP, incident reporting, and was reviewed by the client's policy owner
- [ ] AI labs include a verify step and a hallucination/data-leak exercise
- [ ] Pre/post check uses the same scenario items; post-check run before people leave
- [ ] Kirkpatrick plan covers L1–L4 with method, timing and owner
- [ ] Runsheet has timings, materials and contingencies for tool or login failure
- [ ] Materials are accessible (captions, alt text, contrast, readable fonts)
- [ ] For EU clients: a training record (date, content, attendees by role, materials) is provided for their AI-literacy files
- [ ] Legal statements on the AI Act or data protection are framed as information, with "confirm with your legal adviser"
- [ ] No prices in the materials; the proposal uses effort in hours × `<rate>`

## Common mistakes

- **Topic-led, not goal-led.** "Intro to AI" with no target tasks leads to no change. Fix: start from 2–3 real tasks per role.
- **Demo-heavy AI sessions.** People watch the trainer prompt for 3 hours. Fix: every concept goes straight into a lab on their own (sanitised) tasks.
- **Training on unapproved or personal accounts.** This creates the data risk the training should prevent. Fix: only the approved business tools; sandbox accounts; synthetic data.
- **Ignoring the policy.** The trainer's rules contradict the company's. Fix: get the policy first, align the module, and have the policy owner review it or co-present.
- **"Never trust AI" or "AI is magic".** Both stop adoption. Fix: teach calibrated trust: use it for drafts and ideas, verify facts, and keep a human decision for anything consequential.
- **Only happy sheets.** Fix: pre/post check + 30-day behaviour check + a sponsor metric.
- **Mixed levels with no plan.** Fix: the pre-survey; pair experienced with new people; stretch tasks.
- **No manager involvement.** Behaviour fades in weeks. Fix: a manager briefing with 3 things to ask their team in the next month.
- **Overstating the law.** Calling the training "AI Act certified" when no certificate is required. Fix: say it supports the organisation's Article 4 AI-literacy measures; records are kept internally.

## Verify before done

1. Trace each target behaviour → the lab that practises it → the post-check item that measures it. No gaps.
2. Dry-run every lab on the approved tool with the client's account type (features differ by plan). Note the date and version.
3. Time the runsheet: the sum of blocks equals the session length, with breaks.
4. Data check on all materials: `grep -rniE '@[a-z0-9-]+\.[a-z]|password|api[_-]?key|token|\b[0-9]{10,}\b' materials/` returns nothing real; all sample data is synthetic.
5. Policy check: the client's policy owner has approved the AI module (record the date).
6. Show the user the agenda, runsheet and pack before anything goes to the client.

## Handover

- `needs-analysis.md` (signed off by the sponsor)
- `agenda.md` (participant version) + `runsheet.md` (facilitator version)
- `slides-outline.md`, `labs/` (handouts + facilitator notes), `prompt-library.md` (AI)
- `assessment/` pre/post check, feedback form, L3 survey, L4 metric plan
- `materials-pack.md` checklist, participant quick-reference card
- `training-record.md` (date, duration, content, roles attending, materials) for the client's files
- Sponsor summary + follow-up email; manager briefing

## Examples

1. "Full-day generative AI training for a 15-person marketing team at a mid-size company. They have business-tier access to one approved AI assistant and a draft policy." → Needs-analysis questions, full-day agenda, safe-use module aligned to their policy, 4 labs on sanitised marketing tasks, pre/post check, L1–L4 plan, materials pack.
2. "Half-day AI literacy session for all staff of an EU-based firm to support their AI Act Article 4 obligation." → Awareness agenda, plain-language module on risks and safe use, training record template, notes that no certificate is required and that the legal framing needs their adviser's confirmation.
3. "Two-day workshop teaching a client's in-house team to maintain the website and app we built." → Needs analysis, 2-day agenda with labs on their staging environment, runsheet, post-check, handover pack (links to `trainer-one-to-one-training` for champions).
4. "Write the evaluation plan and forms for a leadership workshop on AI strategy." → Kirkpatrick L1–L4 table, pre/post scenario items, 30-day behaviour survey, L4 metric options agreed with the sponsor.

## References

- `references/needs-analysis.md`: sponsor interview, pre-survey, goal → behaviour → gap mapping, training-or-not check. Read at step 1.
- `references/agendas-and-runsheet.md`: 90-min, half-day, full-day and multi-day agendas; runsheet template; contingencies. Read at steps 2 and 5.
- `references/ai-safe-use-module.md`: AI safe-use content, data classes, prompt patterns, verify checklist, labs, frameworks and dates. Read at steps 3–4.
- `references/evaluation-forms.md`: pre/post check, feedback form, L3 survey, L4 plan, sponsor summary, training record. Read at steps 6–9.
- `references/materials-pack.md`: what goes in the pack, accessibility, room/online setup. Read before delivery.
- `references/sources.md`: EU AI Act, NIST, ISO/IEC 42001, NCSC, OWASP, Kirkpatrick and facilitation sources.
