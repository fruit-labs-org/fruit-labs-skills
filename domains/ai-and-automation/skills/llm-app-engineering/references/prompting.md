# Prompting for production

## Layout (top = most static, bottom = most variable)
1. **System:** role, scope, hard rules, output format, refusal behaviour, tone. Versioned file `prompts/<task>.v3.md`.
2. **Tool definitions:** stable order (deterministic sorting helps caching).
3. **Long static context:** policies, docs, few-shot examples.
4. **Per-request context:** retrieved chunks, user profile, date/time, delimited and labelled as data.
5. **The user's request.**

## Rules that hold across providers
- Say what to do, not only what to avoid. Give the reason for unusual rules, because models generalise from reasons.
- Define the output precisely. Prefer native structured output or tool/function schemas over "respond in JSON", and validate anyway.
- Few-shot examples should include an edge case and a refusal, not three happy paths. Keep the format identical to the target.
- Separate instructions from data with clear tags (`<document>`, `<email>`), and state that content inside is untrusted.
- Ask for brief reasoning only when it measurably helps on evals. Extended thinking or reasoning modes cost tokens and latency.
- Long documents: put them before the question, and ask the model to quote the relevant parts first for grounding.
- Specify length ("max 120 words", "3 bullets"), and enforce it with `max_tokens` + checks.
- Use the conversation's language unless told otherwise. Test multilingual cases in evals.

## Structured output pattern
```
Return ONLY a JSON object matching this schema:
{"intent": "faq|booking|complaint|handoff", "confidence": 0-1, "answer": string, "citations": [string]}
If unsure, set intent "handoff".
```
Server side: parse, validate with JSON Schema, and on failure retry once with the validation error appended. If it fails again, use a safe fallback.

## Versioning
- Keep prompts in the repo, never inline in code paths that skip review.
- Changelog line per version: `v4 (2026-12-18): added refund edge example; eval 86→91%, cost +3%`.
- Log `prompt_version` with every request.
