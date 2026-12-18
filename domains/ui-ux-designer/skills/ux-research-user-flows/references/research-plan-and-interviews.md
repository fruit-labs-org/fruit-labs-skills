# Research plan, screener, interviews, surveys

## One-page research plan
```markdown
# Research plan: <feature/product>
Decision this informs: <e.g. build subscriptions in Q1 or not>
Owner / date / timebox: <role> / <date> / 2 weeks
Background: what we know (analytics, tickets, reviews) — 3 bullets with sources
Research questions (3–5):
  RQ1 How do <users> currently <do task>?
  RQ2 What makes <task> fail or take longer than expected?
  RQ3 What have they tried instead (tools, workarounds, money spent)?
Assumptions to test (riskiest first): A1 …, A2 …
Method: semi-structured interviews, 45 min, remote; + funnel analysis
Participants: 6 per segment × 2 segments (+2 spare); screener below
Ethics: consent form, recording opt-in, pseudonymised notes, deletion after <n> days
Deliverables: insights with evidence, JTBD, journey map, user flows, readout
Timeline: plan d1–2, recruit d2–5, interviews d5–9, synthesis d10–11, readout d12
```

## Sample sizes (rules of thumb)
- Interviews: 5–8 per distinct segment; stop when new sessions stop producing new themes.
- Usability tests: 5 per round per user group; several small rounds beat one big round.
- Surveys: margin of error at 95% confidence for a proportion ≈ ±10% at n=100, ±5% at n≈385 (large population). Report n and the margin.
- Card sort (open): ~15+ participants; tree test: ~50+ for stable success rates.

## Screener (behaviour, not identity)
```
1. In the past 30 days, how often did you <do task>?  0 / 1–2 / 3–5 / 6+   → recruit 3+
2. Which of these have you used for <task>? (list incl. decoys)          → reject if decoys picked
3. When did you last <do task>?  this week / this month / longer          → recruit this week/month
4. Do you work in <UX, market research, our industry>?                    → reject yes
5. Availability for a 45-min video call (slots)
```
Avoid "Would you be interested in…" (everyone says yes).

## Interview guide (45 min)
- **Intro (3 min):** purpose, no right answers, recording consent, they can stop anytime.
- **Warm-up (5 min):** role/context related to the task.
- **Story of the last time (20 min):** "Walk me through the last time you <task>. Start from what triggered it."
  - Probes: "What happened next?" "How did you decide?" "What did you use?" "What was the hardest part?" "Can you show me?" (screen share)
- **Workarounds & spend (7 min):** "What have you tried to make this easier?" "What does it cost you in time or money?"
- **Pains & priorities (5 min):** "If you could fix one thing…" (listen for the problem, not the feature).
- **Wrap-up (5 min):** "What should I have asked?" Thank, incentive, next steps.

Rules: ask open questions; one question at a time; silence is fine (count to 5); ask "why" as "what made you…"; never pitch the idea; never correct them.

Bad → good:
- "Would you use a feature that…?" → "Tell me about the last time you needed…"
- "Is checkout confusing?" → "Walk me through how you paid last time."
- "How often do you X?" (vague) → "How many times did you X last week?"

## Survey rules
- Interview first; survey sizes what interviews found.
- One idea per question; no double-barrelled ("fast and reliable").
- Balanced scales with neutral midpoint; label endpoints.
- Put demographics at the end; keep under 10 minutes.
- Include "Other (please specify)" and "Not applicable".
- Pilot with 3 people; check completion time and confusing wording.

## Consent text (adapt; get legal review for your jurisdiction)
"We're asking about your experience with <topic> to improve <product>. The session lasts about 45 minutes. With your permission we'll record audio and screen; recordings are only seen by the research team and deleted after <n> days. Notes use a participant number, not your name. You can skip any question or stop at any time. Do you agree to take part, and to the recording?"
