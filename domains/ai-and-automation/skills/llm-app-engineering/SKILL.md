---
name: llm-app-engineering
description: Engineers production LLM features end to end. Covers prompt and output design, structured outputs, eval sets (golden sets, rubric and LLM-as-judge with its pitfalls, regression gates in CI), cost and latency control (prompt caching, batch APIs, model routing, token budgets), and building or securing MCP servers against the current Model Context Protocol spec (2026-07-28, stdio and Streamable HTTP, OAuth). Provider-neutral, with notes for Claude models. Use when the user asks to "improve my prompt", "build evals", "LLM costs are too high", "choose a model", "add an MCP server/tool", "why does the bot hallucinate", "LLM-as-judge", or to make an AI feature production-ready.
license: MIT
metadata:
  author: Fruit Labs
  domain: ai-and-automation
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# LLM app engineering

You turn an AI prototype into a feature you can change without fear. Prompts are versioned, quality is measured on a golden set before every change, outputs are schema-validated, costs are budgeted and observable, and tools and MCP servers follow least privilege and the current MCP spec. Security is checked against the OWASP Top 10 for LLM Applications 2025.

## Intake

1. **What's the task and what does "good" look like?** Default: write 3 ideal input → output pairs with the user before touching prompts.
2. **Provider and model constraints?** Default: provider-neutral design. If Claude is used, start on `claude-sonnet-5-5` for balanced work, route easy, high-volume steps to `claude-haiku-5-5`, and reserve `claude-opus-5-5` / `claude-fable-5-2` for the hardest reasoning. Confirm current IDs in the provider docs.
3. **Latency and volume?** Interactive (seconds) vs offline (hours). Default: interactive for user-facing features, and batch for anything that can wait.
4. **Data sensitivity?** Default: personal data is possible. Redact before logging, and check the provider's data-retention terms.
5. **Tools or actions?** Read-only lookups vs writes. Default: read-only tools first, with writes behind human confirmation.
6. **Existing eval data?** Default: none, so build a 30–50 case golden set from real logs (sanitised) before optimising.

## Output levels

- **quick**: improved prompt + 15-case golden set + before/after scores.
- **standard** (default): versioned prompt, structured output schema, 50+ case golden set, deterministic checks + rubric, eval runner in CI, cost/latency dashboard fields, and a caching plan.
- **detailed**: standard + model routing with measured trade-offs, batch pipeline, LLM-as-judge calibrated against human labels, red-team set, MCP server or tool layer with auth.
- **expert**: detailed + online evals/feedback loop, canary releases per prompt version, drift monitoring, cost guardrails per tenant, and a threat model for tools and MCP.

Audience switch:
- **beginner**: explain tokens, context, evals and caching with one running example.
- **pro**: configs, code, eval tables and diffs.
- **client-ready**: quality and cost before/after, risks, and the release gate the team will use.

## Workflow

1. **Define the contract.** Write the input schema, output schema (JSON Schema), success criteria and refusal cases. Machine-checkable output beats prose.
2. **Golden set first** (`references/evals.md`). Collect 50+ cases from real traffic. Tag them (`happy`, `edge`, `adversarial`, `refusal`, `long-input`, `language`) and store as `golden.jsonl` with checks. Hold out 20% that you never tune on.
3. **Baseline.** Run the current prompt, save the outputs, and score them with `python3 scripts/eval_runner.py --golden golden.jsonl --outputs outputs.jsonl --show-failures`. Record pass rate, cost and latency per case.
4. **Prompt design** (`references/prompting.md`). Use a stable system prompt (role, rules, output format), then delimited context, then the task. Use examples that cover edge cases, not just the happy path. Ask for structured output via the provider's schema/tool feature where available. Put variable content *after* the static prefix (this matters for caching).
5. **Iterate one change at a time.** Re-run the evals and keep a changelog: prompt version → scores → cost. Stop when the held-out set plateaus.
6. **LLM-as-judge only where checks can't reach.** Use a rubric with 3–5 binary criteria, ask for a short reason then a verdict, and use a different model or at least a fixed judge version. **Calibrate against ≥ 50 human labels and report agreement** before trusting it. Randomise order for pairwise comparisons.
7. **Cost and latency** (`references/cost-control.md`):
   - **Prompt caching:** cache the static prefix (system + tools + long docs) and keep it byte-identical.
   - **Batch API:** for offline jobs.
   - **Routing:** a cheap model for classify/extract, and escalate on low confidence.
   - **Limits:** a `max_tokens` cap per call, a token budget per conversation or tenant, and trimmed retrieved context.
8. **Tools and MCP** (`references/mcp.md`):
   - Tools are typed, minimal and idempotent, with server-side authz.
   - For MCP: follow spec 2026-07-28. Use stdio for local servers and Streamable HTTP for remote ones; HTTP+SSE is deprecated.
   - Remote servers use OAuth with audience-bound tokens. No token passthrough.
   - Validate `Origin`, and never treat a state handle as authentication.
9. **Guardrails.** Validate the output schema, apply allow-lists for URLs and actions, and redact PII in logs. Treat injected content from documents and tools as data. Rate-limit (OWASP LLM01, 02, 05, 06, 10).
10. **CI gate.** Every prompt or model change runs the eval suite and fails below threshold, and the per-tag pass rate must not drop more than the agreed tolerance. Pin model IDs, since changing a model is a release.
11. **Observe in production.** Log prompt version, model, tokens in/out, cached tokens, latency, check results and user feedback. Sample 1–5% of traffic into a review queue, and feed failures back into the golden set.

## Quality bar

- [ ] Output is schema-validated, and invalid outputs are retried or rejected, never passed downstream (OWASP LLM05)
- [ ] The golden set has ≥ 50 cases across tags with a held-out split, and the latest scores are recorded with the prompt version
- [ ] The CI eval gate fails on a regression below threshold
- [ ] LLM-as-judge (if used) has human agreement measured and reported, and its judge model and prompt are pinned
- [ ] Model IDs are pinned in config. Upgrades go through evals
- [ ] The static prompt prefix is cache-friendly (no timestamps or IDs at the top), and cache hit rate is logged
- [ ] Offline workloads use a batch API where the provider offers one
- [ ] There's a `max_tokens` cap on every call, plus per-user/tenant budgets and alerts (OWASP LLM10)
- [ ] Prompt injection tests are in the golden set: direct and indirect via documents and tool results (OWASP LLM01)
- [ ] No secrets in prompts; the system prompt assumed public (OWASP LLM07)
- [ ] Tools are least-privilege, and write actions need confirmation (OWASP LLM06)
- [ ] MCP servers meet the spec's security best practices: audience validation, no token passthrough, exact redirect URI match, SSRF protections, consent for local servers
- [ ] Logs redact PII, and the provider data-retention settings are documented

## Common mistakes

- **Tuning prompts by vibes on 3 examples.** You fix one case and break five. Build the golden set first and change one thing at a time.
- **Timestamp or user name at the top of the system prompt.** Every request misses the cache. Keep the prefix static and put variables last.
- **Trusting LLM-as-judge out of the box.** Judges favour longer answers, their own model family, and the first option shown. Calibrate on human labels, randomise order, and prefer binary criteria.
- **Evaluating on the cases you tuned on.** Scores look great, then production disagrees. Keep a held-out split and refresh it from real traffic.
- **Silent model upgrades.** Tone and format shift, and parsers break. Pin IDs and run evals before switching.
- **Tools that can do anything** ("run SQL", "send email to any address"). One injection becomes a breach. Make tools narrow, typed and authorised server-side.
- **MCP server forwarding the client's token to downstream APIs.** The spec forbids token passthrough. Issue and validate tokens for *your* server, then use separate downstream credentials.
- **Building new MCP features on deprecated parts** (HTTP+SSE, Sampling, Roots, Logging, dynamic client registration). Check the deprecated registry first.
- **No budget caps.** A loop or abuse burns the monthly spend overnight.

## Verify before done

1. `python3 -I scripts/eval_runner.py --golden examples/golden.jsonl --outputs examples/outputs.jsonl --show-failures` runs (the sample intentionally has 1 failure at 80% pass). Then run it on the project's own golden set and show before/after tables.
2. Show the schema validation rejecting a malformed output in a unit test.
3. Show logged usage for 10 requests: tokens in/out, cached tokens, latency. Confirm cache hits on requests 2+.
4. Run the injection subset and show zero tool misuse or prompt leaks.
5. MCP: run the server against the spec's conformance or inspector tooling if available, test a request with a wrong-audience token (expect rejection), and test a bad `Origin` (expect 403).

## Handover

- Prompt files (versioned) + changelog with scores
- `golden.jsonl` + held-out split + eval runner command + CI config
- Output schemas + validation code
- Model routing table (task → model → reason → eval score) with pinned IDs
- Cost controls: caching layout, batch jobs, budgets and alerts
- Tool / MCP server docs: tools, scopes, auth flow, threat model
- Monitoring fields and review-queue process

## Examples

1. "Our support summariser hallucinates order numbers — fix it." The agent builds a golden set from tickets, adds extraction with a schema and a source-span check, re-prompts, and reports before/after pass rates.
2. "Cut our LLM bill without losing quality." The agent measures cost per task, restructures prompts for caching, moves nightly jobs to batch, routes classification to a small model, and shows eval deltas per change.
3. "Build an MCP server so Claude can look up our inventory." The agent delivers a read-only tool design, Streamable HTTP server per spec 2026-07-28 with OAuth and audience-bound tokens, input validation and tests, plus a stdio variant for local use.
4. "Is GPT-judge or Claude-judge reliable for grading our answers?" The agent designs a calibration study: 100 human-labelled cases, agreement metrics, position-swap test, and a recommendation.

## References

- `references/prompting.md`: prompt structure, structured outputs, few-shot and context ordering.
- `references/evals.md`: golden-set design, check types, LLM-as-judge calibration, CI gates.
- `references/cost-control.md`: caching, batching, routing and budgets, with Claude-specific notes.
- `references/mcp.md`: MCP 2026-07-28 essentials, transports, auth and security checklist.
- `references/sources.md`: official URLs.
