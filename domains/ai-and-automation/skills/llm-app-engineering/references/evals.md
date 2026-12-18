# Evals

## Golden set
- **Source:** real, sanitised traffic beats invented cases. Add every production failure as a new case.
- **Size:** start at 50. Grow to 200+ for important features. Cover each tag with at least 5 cases.
- **Tags:** `happy`, `edge`, `adversarial` (injection, jailbreak, PII bait), `refusal`, `long-input`, `language`, `format`.
- **Split:** 80% dev (tune on it), 20% held-out (only for release decisions). Refresh held-out cases quarterly.
- **Format** (works with `scripts/eval_runner.py`):
```json
{"id":"refund-07","tags":["edge","policy"],"input":"...","checks":[{"type":"contains","value":"14 days"},{"type":"not_contains","value":"guarantee"}]}
```

## Check types: cheapest first
1. **Deterministic:** schema valid, contains/not-contains, regex (citation format), exact label, length, numeric tolerance.
2. **Reference-based:** compare to a gold answer (exact match for labels, token F1 or key-fact coverage for text).
3. **Model-graded (LLM-as-judge):** only for qualities checks can't capture (helpfulness, tone, faithfulness to a long source).
4. **Human review:** a sample each release, and always for new tags.

## LLM-as-judge: known pitfalls and mitigations

| Pitfall | Mitigation |
|---|---|
| Position bias in pairwise comparison | Run both orders and count a win only if consistent |
| Verbosity bias | Rubric criteria about correctness and length limits. Normalise length or penalise padding |
| Self-preference (same model family) | Use a different model family as judge, or verify with human labels |
| Vague rubric → noisy scores | 3–5 binary criteria with definitions and examples. Avoid 1–10 scales |
| Judge drift after a provider update | Pin the judge model ID and prompt. Re-calibrate on upgrade |
| Faithfulness judged without the source | Give the judge the source and ask it to quote support for each claim |

**Calibration:** label 50–100 cases by hand (two people if possible) and run the judge. Report agreement as percentage agreement plus Cohen's kappa. Trust the judge only for criteria where agreement is high enough for the decision at stake, and state the number.

## CI gate
- Run on every PR that touches prompts, tools, retrieval or model config.
- Fail if the overall pass rate is below threshold, **or** any tag drops more than X points vs main, **or** any `adversarial` case fails.
- Store outputs as artefacts so reviewers can diff answers, not just numbers.
- Non-determinism: run temperature-0 where supported. Otherwise run 3× and use majority or the mean, and report variance.

## Online evaluation
- Log check results on live traffic where checks are cheap (schema, citations present).
- Collect explicit feedback (thumbs) and implicit signals (handoff requested, retry, edit distance).
- Weekly: sample failures, label them, and add them to the golden set.
