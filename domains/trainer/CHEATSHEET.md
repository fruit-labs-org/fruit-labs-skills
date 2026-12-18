# Trainer cheatsheet

## Consulting
- Send the intake form ≥ 48 h before; put the agenda in the invite; name the one decision the client must make.
- Listen first: no options until the diagnosis is played back and confirmed in the client's words.
- Diagnosis line: "Because <cause>, <symptom>, which costs <impact>."
- 2–4 options, including "defer" when honest; each with effort band, time to first result, risks, reversibility.
- One recommendation, one ask, owners + dates. Summary within 24 h.

## Planning and estimating
- User story: "As a <role>, I want <capability>, so that <benefit>", with 2–5 acceptance criteria.
- MoSCoW: Must ≤ ~60 % of effort, Could ~20 % (the contingency pool); write down the Won'ts.
- Must test: "Would you cancel the launch without it?"
- PERT: E = (O + 4M + P) / 6 · SD = (P − O) / 6 · project SD = √ΣSD².
- Commit at P80 = E + 0.84 SD (P90: 1.28, P95: 1.645). Never sum the most-likely values.
- RSS understates shared risks → add a named risk reserve (10–20 %).
- `python3 scripts/pert_estimate.py tasks.csv --target 80 --exclude-moscow W --reserve-pct 10`
- Plan with 20–30 productive h/week; add review buffers (2–5 days) and a project buffer.
- Cost = hours × `<rate>`. No prices in shared files.

## Teaching adults (Knowles)
- They need to know why; they bring experience; they're problem-centred and internally motivated.
- Use their real project. Start from their problem, not the tool's menu.

## Sessions (Gagné + gradual release)
- Attention → objective → recall → present → guide → practise → feedback → assess → transfer.
- I do (≤ 15 min talk) → we do (they drive) → you do (you stay silent).
- Talk ≤ 30 % of live time. Learner holds the mouse.
- Outcomes use observable verbs (Bloom: apply and above) + condition + standard.

## Courses
- Backward design: outcomes → capstone + rubric → labs → sessions.
- Every lab adds a piece to the capstone. First session ends with a working result.
- Same items in the pre- and post-check. Re-verify tool versions before each cohort.

## Workshops and AI training
- Needs analysis first: business goal (L4) → behaviours (L3) → gaps → is training the fix?
- ≥ 50 % hands-on; input ≤ 20 min; breaks every 60–90 min; instructions on screen.
- Approved tools only; labs on public or synthetic data; never real client data.
- Never-paste list: passwords/keys, personal data, client confidential info, unreleased financials.
- Verify every AI output: facts, numbers, citations, code; a human owns the decision.
- EU AI Act Art. 4 AI literacy: applies since 2 Feb 2025; enforcement from 2 Aug 2026; no certificate required, keep internal records.
- Frameworks: NIST AI RMF (Govern, Map, Measure, Manage), NIST AI 600-1 GenAI Profile, ISO/IEC 42001.

## Evaluation (Kirkpatrick)
- L1 Reaction (form) · L2 Learning (pre/post) · L3 Behavior (30-day survey + manager check) · L4 Results (sponsor metric).
- Plan L4 and L3 with the sponsor before you design the content.

## Always
- Privacy: no names, passwords or client data in shared templates; learners log in themselves.
- Legal, tax and financial topics: give structure, and recommend professional review.
