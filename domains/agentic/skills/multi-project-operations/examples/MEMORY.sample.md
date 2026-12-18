# Project memory
_Last updated: 2026-12-17 by claude-code_

## Current goal
Add idempotent checkout webhooks so retries never double-charge.

## In progress
- [ ] Webhook handler in src/webhooks/checkout.ts: signature check done, dedupe table next
- [x] Migration 014 for processed_events

## Next steps
1. Write the dedupe insert with ON CONFLICT DO NOTHING and a test that replays the same event twice
2. Wire the handler into the router

## Decisions
- 2026-12-16: Dedupe by provider event id, not payload hash, because payloads change between retries

## Open questions / blockers
- None

## Log
- 2026-12-15: Migration 014 merged
