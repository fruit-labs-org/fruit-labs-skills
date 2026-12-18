# Cost and latency control

No prices here, because they change. Read the provider's pricing page. Measure **cost per successful task**, not per call.

## Levers, in order of effort

| Lever | When | How | Watch out |
|---|---|---|---|
| Trim context | Always | Send fewer, better retrieved chunks. Drop unused history and summarise long threads | Quality on long-context cases (eval) |
| Cap output | Always | `max_tokens` per call, length instructions | Truncated JSON: check the stop reason |
| Prompt caching | Repeated static prefix (system, tools, docs) | Mark the cache breakpoint after the static part, and keep it byte-identical | Any change above the breakpoint (timestamp, reordered tools) misses the cache |
| Batch API | Offline: nightly summaries, backfills, eval runs | Submit a batch, poll, match results by custom ID | Results arrive out of order. Not for interactive use |
| Model routing | Mixed difficulty | Small model for classify/extract/route, and escalate to a larger one on low confidence or failed checks | Measure each route on evals, and log route decisions |
| Caching answers | Identical FAQ-type questions | Key by normalised question + content version | Stale answers after content changes |
| Budgets | Always | Per user, tenant and day token budgets. Alerts at 50/80/100% | Graceful message when over budget |

## Claude-specific notes (verified on platform docs, 2026-12-18)
- **Current model IDs:** `claude-fable-5-2` (Fable 5.2), `claude-opus-5-5` (Opus 5.5), `claude-sonnet-5-5` (Sonnet 5.5), `claude-haiku-5-5` (Haiku 5.5). Pin them in config.
- **Prompt caching:**
  - Use `cache_control` on content blocks, or automatic caching.
  - Two lifetimes are available, 5-minute and 1-hour. Hits require the prompt prefix to be byte-for-byte identical to a recent request.
  - The docs have a cache-diagnostics page for finding where prefixes diverged.
  - Minimum cacheable lengths differ by model, so check the docs.
- **Message Batches API:**
  - Asynchronous, and most batches finish within 1 hour.
  - Results are available when all requests finish or after 24 h. Unfinished requests expire at 24 h, and results are downloadable for 29 days.
  - Limit: 100,000 requests or 256 MB per batch.
  - Match results by `custom_id` (1–64 chars, `[a-zA-Z0-9_-]`).
  - Not supported in batches: `stream`, `max_tokens: 0`, and a few others.
  - Caching works in batches on a best-effort basis. Use identical `cache_control` blocks, and consider the 1-hour lifetime.
- Use the official SDKs and the `claude-api` reference or platform docs for parameters. Don't copy parameter names from memory.

## Other providers
Most major providers offer some form of prompt or context caching and a batch endpoint, with different rules (automatic vs explicit, minimum lengths, lifetimes). Check each provider's current docs and keep the same layout discipline: static first, variable last.

## Metrics to log per request
`provider, model, prompt_version, input_tokens, output_tokens, cache_read_tokens, cache_write_tokens, latency_ms, stop_reason, route, checks_passed, tenant_id(hash)`
