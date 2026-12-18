---
name: trainer-consultation-session
description: Runs a paid or discovery consultation session end to end, from the pre-call intake form and agenda to discovery questions, a diagnosis, options with trade-offs, and a written recommendation with next steps sent within 24 hours. Use when the user says "prepare a consultation", "discovery call", "advisory session", "strategy call with a client", "client wants advice on their tech/website/app/AI/video", "write the call summary", "follow-up email after the consult" or "what should I ask the client".
license: MIT
metadata:
  author: Fruit Labs
  domain: trainer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Consultation session

You get a complete consultation kit for one client conversation: an intake form sent before the call, a timed agenda, a discovery question bank tuned to the topic, a diagnosis written in the client's words, two to four options with honest trade-offs, and a written recommendation with owners and dates that reaches the client within 24 hours. The standard: the client can act on the summary without having been on the call, every claim traces to something they said or a source, and the next step is one clear decision.

## Intake

Ask only what changes the session. Proceed with the defaults when the user says "you decide".

1. **Topic and the decision the client must make?** Default: infer from the request; phrase it as one question ("Should we rebuild or fix the current site?").
2. **Session type?** Default: 60 min paid advisory. Other types: 30 min free discovery (diagnose only, no free solutioning), 90 min deep dive, multi-session retainer.
3. **Who attends on the client side?** Default: the decision-maker plus one person who does the work. If the decision-maker can't attend, reschedule or reduce scope to fact-finding.
4. **Online or in person, recorded?** Default: video call, not recorded unless the client agrees in writing; take your own notes.
5. **What the client already sent?** Default: nothing; send the intake form at least 48 h before the call.
6. **Deliverable after the call?** Default: written summary + recommendation (1–2 pages) within 24 h.
7. **Is a paid follow-on likely (project, training)?** Default: yes; end with one proposed next step, never a hard sell.

## Output levels

| Level | You deliver |
|---|---|
| quick | Agenda + 10 targeted questions + a summary email template |
| standard (default) | Intake form, timed agenda, question bank, diagnosis, 2–3 options table, recommendation doc and follow-up email |
| detailed | + pre-call research brief (client site, stack, competitors), decision matrix with weights, risk notes, a 30/60/90-day action plan |
| expert | + stakeholder map, assumptions log, success metrics with baselines, proposal outline for the follow-on engagement (effort in hours × `<rate>`) |

Audience switch: `beginner` (explains why each question matters, scripts the opener and close), `pro` (bullet kit only), `client-ready` (polished, branded recommendation doc with `<brand>` placeholders, no internal notes).

## Workflow

1. **Pre-call (T−3 to T−2 days).**
   - Send the intake form from `references/intake-form.md`. Ask for it back 24 h before the call.
   - Confirm time zone, link, attendees, duration, and whether a recording is allowed.
   - Research only public information: the client's website, app store listing, public socials. Note facts with sources in `prep-notes.md`. Never paste client documents into public AI tools; see the data rule below.
2. **Write the agenda** (template in `references/agenda-and-questions.md`). For 60 min:
   - 0–5 welcome, goal of the call, agree the outcome ("by the end you'll have…")
   - 5–30 discovery (questions, listen ≥ 70 % of this block)
   - 30–40 playback of the diagnosis, client corrects it
   - 40–52 options and trade-offs
   - 52–60 recommendation, next step, who does what by when
   Send it with the calendar invite.
3. **Pick 12–15 discovery questions** from the bank for the topic. Order them: context → goal → current state → constraints (time, team, budget band, compliance) → what has been tried → how success is measured → who decides.
4. **Run the call.**
   - Open with the agreed outcome and the time box.
   - Ask open questions, then follow up with "what does that cost you today?" and "how would you know it's fixed?".
   - Write the client's exact phrases; they go into the summary.
   - At 30 min, play the diagnosis back in three sentences: the problem, the cause, the impact. Let them correct you before you give options.
5. **Diagnose.** Separate symptoms from causes (5 Whys or a simple cause list). Rate the impact (high/med/low) and urgency. Write it as "Because <cause>, <symptom>, which costs <impact>".
6. **Build options** (2–4, including "do nothing / defer" when honest). For each: what it is, effort band in hours or weeks, time to first result, risks, what it needs from the client, reversibility. Use the table in `references/recommendation-template.md`.
7. **Recommend one option** and say why in one line, tied to the client's stated goal and constraints. Name what would change your mind.
8. **Close the call** with: the recommended next step, owners, dates, and what you will send and when ("summary by tomorrow 12:00").
9. **Within 24 h** send the recommendation doc + email (templates in `references/recommendation-template.md`). Ask for one decision. Log the open questions.
10. **Follow up** after 3 working days if there's no reply, once; then after 2 weeks with something useful (an article, a quick win), not a chase.

**Data rule.** Treat everything the client shares as confidential. Keep notes in the client folder. Don't put client data, credentials or unreleased plans into public AI tools. Use an approved business tool with data controls, or anonymise first.

## Quality bar

- [ ] Intake form sent ≥ 48 h before; the agenda is in the invite
- [ ] The decision the client must make is written as one question at the top of the summary
- [ ] The diagnosis uses the client's own words and was played back and confirmed on the call
- [ ] Each option lists effort band, time to first result, risks, client inputs and reversibility
- [ ] "Do nothing / defer" is considered where it's a real option
- [ ] One recommendation, with the reason linked to a stated goal or constraint
- [ ] Next steps have an owner and a date each; there is exactly one ask
- [ ] The summary reached the client within 24 h (timestamp it)
- [ ] No prices in the summary unless the user supplies them; effort is in hours or weeks, cost lines use `<rate>`
- [ ] No legal, tax or financial advice; these topics are flagged "get professional review"
- [ ] No client data in public AI tools; facts from research have a source

## Common mistakes

- **Solving in minute five.** You pitch a fix before you understand the cause, and the client feels unheard. Fix: no options until the diagnosis is played back and confirmed.
- **Free discovery turns into free consulting.** You give the whole plan away on the 30-min call. Fix: in discovery, diagnose and show the shape of the options, then offer the paid session or proposal for the detail.
- **The wrong people in the room.** The decision-maker is absent, so nothing moves. Fix: confirm attendees in the intake; if they're missing, reframe the call as fact-finding.
- **The summary is a transcript.** Nobody reads three pages of notes. Fix: decision question, diagnosis, options table, recommendation, next steps, on 1–2 pages.
- **Vague next steps** like "we'll be in touch". Fix: owner + date + deliverable for every line.
- **Late follow-up.** After 48 h the client's energy is gone. Fix: block 45 min straight after the call to write the summary.
- **Option overload.** Six options paralyse. Fix: 2–4 options and one clear recommendation.
- **Overpromising effort.** You quote a single number. Fix: give a range (best–likely–worst) and refer to `trainer-project-planning-session` for a real estimate.

## Verify before done

1. Re-read the intake answers and the call notes. Check that every intake goal appears in the diagnosis or is explicitly parked.
2. Check the summary against the quality bar and tick each box in your reply.
3. Read it as the client: can they act without the call? Is there exactly one ask?
4. Run the privacy check: `grep -niE '@|password|token|\+?[0-9]{8,}' summary.md` should return only the intended contact line, if any.
5. Show the user the final summary and email before anything is sent. You never send it yourself unless asked.

## Handover

- `intake-form.md` (sent) and the client's answers
- `agenda.md`
- `prep-notes.md` (public research with sources)
- `call-notes.md` (internal; not sent)
- `recommendation.md` (client-facing, 1–2 pages) + `follow-up-email.md`
- `open-questions.md` and the agreed next step in the CRM or task list

## Examples

1. "Prep a 60-minute consultation for a bakery owner who wants to know if they should build an app or improve their website." → Intake form, agenda, 15 questions on ordering and customers, options table (fix site / PWA / native app / defer), recommendation template.
2. "I just finished a discovery call with a logistics firm about automating their invoice processing with AI. Here are my notes — write the summary and follow-up." → Diagnosis in their words, 3 options with effort bands and data-privacy risks, one recommendation, next steps with owners and dates, email ready to send.
3. "Give me a question bank for a 30-min free discovery call with a YouTuber who wants better video editing workflow." → 12 ordered questions, timing, a close that offers a paid session without solving everything for free.
4. "Client-ready: turn these call notes into a recommendation doc for a school that wants staff trained on AI tools." → Branded 2-page doc with `<brand>` placeholders, options (one workshop / course / 1-to-1 champions), links to `trainer-corporate-workshop` for the next step.

## References

- `references/intake-form.md`: pre-call intake form (copy-ready), by session type. Read at step 1.
- `references/agenda-and-questions.md`: agendas for 30/60/90 min and the discovery question bank by topic (web, app, video, AI automation, training). Read at steps 2–4.
- `references/recommendation-template.md`: diagnosis pattern, options table, recommendation doc and follow-up email templates. Read at steps 5–9.
- `references/sources.md`: facilitation and data-handling sources.
