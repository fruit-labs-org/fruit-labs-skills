---
name: ux-research-user-flows
description: Plans and runs lean UX research and turns it into decisions - research plan, screener, interview guide, surveys, synthesis (affinity mapping), personas or jobs-to-be-done, customer journey maps, and task flows / user flows as Mermaid diagrams or FigJam boards. Use when the user asks to "do user research", "write an interview script", "make personas", "map the user journey", "draw the user flow", "what do users need", "validate this idea with users", "synthesise these interview notes", or before designing screens for a new product or feature.
license: MIT
metadata:
  author: Fruit Labs
  domain: ui-ux-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# UX research and user flows

You get research that changes what gets built: a one-page plan tied to a decision, the right method for the question, interview and survey instruments that don't lead people, a synthesis that separates what people did from what they said, and design-ready artifacts (JTBD statements or evidence-based personas, a journey map, and user flows in Mermaid) that the next step (wireframes) can use directly.

## Intake

1. **What decision will this research inform?** Default: **"what to build first for <feature>"**; if no decision depends on it, push back: research without a decision is a report nobody reads.
2. **What do we already know?** Analytics, support tickets, reviews, sales notes, past studies. Default: **mine existing data first (1 day) before recruiting**.
3. **Who are the users, and can we reach them?** Default: **5–8 interviews per distinct user group** recruited from customers/waitlist with a screener.
4. **Timebox?** Default: **2 weeks**: plan 2 days, recruit + interview 6 days, synthesis 2 days.
5. **Artifacts wanted?** Default: **JTBD statements + journey map + user flows**. Personas only when several teams need a shared picture, and only from evidence.
6. **Constraints on data?** Default: **consent before recording, pseudonymise notes (P1, P2), store recordings privately, delete after the agreed period**.

## Output levels

- `quick`: desk research summary + assumptions list + one user flow (Mermaid) for the core task.
- `standard` (default): plan, screener, interview guide, 5–8 interviews synthesised, 3–6 JTBD statements, one journey map, user flows for the 1–3 core tasks.
- `detailed`: standard + survey to size findings (n ≥ 100 per segment), evidence-based personas, opportunity tree, research repository entries.
- `expert`: detailed + mixed-method plan across segments, diary or field study, prioritised opportunity backlog with confidence ratings, readout deck.
- Audience: `beginner` explains each method; `pro` gives instruments and outputs; `client-ready` adds an executive summary (5 bullets, each with evidence count).

## Workflow

1. **Research plan** (`references/research-plan-and-interviews.md` template): decision, questions, assumptions to test, method, participants, timeline, ethics. One page.
2. **Pick the method** by question type:
   - *Why/how do people do X today?* → interviews (5–8 per segment), contextual inquiry.
   - *How many / how much?* → survey, analytics. Never use a survey to discover; use it to size.
   - *Can people use it?* → usability test (see `ux-wireframe-to-prototype`).
   - *What do they do, not say?* → analytics funnels, session recordings (with consent/notice), diary studies.
   - *How do they group things?* → card sorting; *can they find things?* → tree testing.
3. **Desk research first:** support tickets, app reviews, search terms, funnel drop-offs. Write findings as hypotheses to probe.
4. **Recruit** with a screener: behaviour-based questions ("In the last month, how many times did you…?"), not identity or "would you" questions. Over-recruit by 1–2 for no-shows.
5. **Interview** (45–60 min) with the guide: warm-up → last specific time they did the task (story) → workarounds and tools → pains → wrap-up. Ask about past behaviour, not future intent. Note verbatim quotes with timestamps.
6. **Synthesise within 48 h** (`references/synthesis-and-artifacts.md`):
   - one observation per sticky (quote or behaviour, participant ID);
   - affinity-cluster bottom-up;
   - name clusters as insights ("People re-check delivery time 3+ times because the estimate changes"), each with "seen in n/N";
   - turn insights into JTBD statements and opportunities.
7. **Journey map** for the end-to-end experience: stages × (doing, thinking, feeling, touchpoints, pains, opportunities). Evidence for every cell, or mark it as assumption.
8. **User flows** (`references/user-flows.md`): one per core task, starting from the entry point and ending at the success state, with decisions, errors and exits. Write in Mermaid (renders in GitHub, many docs tools, and can be recreated in FigJam). Count steps; each one is a chance to drop off.
9. **Readout:** top 5 insights with evidence counts, what to build/stop/test next, open questions. Hand the flows to wireframing.

## Quality bar

- [ ] Plan names the decision and the research questions; every interview question maps to one.
- [ ] Screener selects on behaviour; participants match the target segment (show the matrix).
- [ ] Interview guide has no leading or hypothetical questions ("Would you use…?", "Don't you think…?").
- [ ] Written consent captured before recording; notes pseudonymised (P1…Pn); no personal data in shared artifacts (GDPR-style data minimisation).
- [ ] Every insight shows its evidence count (n/N) and at least one verbatim quote.
- [ ] Said vs did separated; behaviour weighted over opinion.
- [ ] Personas (if any) are built from research clusters, not demographics invented in a workshop.
- [ ] Journey map cells are evidence-backed or explicitly flagged as assumptions.
- [ ] Each user flow has one entry, a success end state, error/exit paths, and renders without syntax errors.
- [ ] Survey (if any): one idea per question, balanced scales, n stated with margin of error.

## Common mistakes

- **Asking people what they want.** They'll describe a faster horse. Ask about the last time they did the task, what they used, and what went wrong.
- **Hypothetical questions** ("Would you pay for…?"). Future-intent answers are unreliable. Ask about past behaviour and money/time already spent on workarounds.
- **Recruiting friends and colleagues.** Biased and too knowledgeable. Recruit real or target users via screener.
- **Synthesis by memory.** The loudest participant wins. Use stickies with IDs and count.
- **Personas as fiction.** Stock photo + invented hobbies = no decision value. Base them on behaviour clusters; JTBD often serves better.
- **Surveys for discovery.** Closed questions only return the options you thought of. Interview first, survey to size.
- **Flows without errors.** Happy-path-only flows hide where users actually fail (wrong password, out of stock, timeout).
- **Storing raw recordings in shared drives** with names and faces. Pseudonymise and restrict access.

## Verify before done

- Show the plan → question → finding traceability (each research question answered or flagged open).
- Show the insight table with n/N counts and quotes.
- Render each Mermaid flow (paste into a Mermaid-capable viewer or run `npx -y @mermaid-js/mermaid-cli -i flow.mmd -o flow.svg` if the project allows npx) and confirm no syntax errors.
- Grep shared artifacts for emails, phone numbers and full names: none present.
- Re-read the intake decision: the readout answers it.

## Handover

- `research-plan.md`, `screener.md`, `interview-guide.md`, consent text.
- `synthesis.md` (insights with evidence), `jtbd.md` or `personas.md`, `journey-map.md` (table) or FigJam link.
- `flows/*.md` with Mermaid user flows.
- Readout (5 insights, recommendations, open questions). Raw notes stay private.

## Examples

1. "We want to add subscriptions to our coffee shop app. What should we research first?" → research plan tied to the go/no-go decision, desk research checklist, screener, interview guide, timeline.
2. "Here are 7 interview transcripts. Synthesise them." → affinity clusters, 5–8 insights with counts and quotes, JTBD statements, opportunities ranked.
3. "Draw the user flow for resetting a password, including errors." → Mermaid flowchart with entry, email/SMS branch, expired link, rate limit, success; step count.
4. "Make a customer journey map for first-time home buyers using our mortgage tool." → stages × lanes table with evidence flags; pains and opportunities; note that financial content needs professional review.

## References

- `references/research-plan-and-interviews.md`: plan template, screener, interview guide, survey rules, consent text. Read at steps 1–5.
- `references/synthesis-and-artifacts.md`: affinity method, insight format, JTBD, personas, journey map template. Read at steps 6–7.
- `references/user-flows.md`: task flow vs user flow vs journey, Mermaid patterns, FigJam conventions. Read at step 8.
- `references/sources.md`: sources.
