# Crawlers and policy recipes

Always re-check the vendor page (see `sources.md`) before deploying; tokens change.

## Three job types
| Type | Purpose | Blocking it means |
|---|---|---|
| Training crawler | Collects data for model training | Opt out of training for that vendor |
| Search/index crawler | Builds the index behind AI search answers | You may disappear from that vendor's AI search |
| User-initiated fetcher | Fetches a page when a user asks | Vendors say robots.txt may not apply |

Control tokens (e.g. Google-Extended, Applebot-Extended) have no crawler of their own; they only signal usage permission to the vendor's existing crawler.

## Recipes
- **Appear in AI search, opt out of training:** disallow training tokens (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot); leave search tokens (OAI-SearchBot, Claude-SearchBot, PerplexityBot, Googlebot, Bingbot) allowed. See `../examples/robots.txt`.
- **Open to all:** no AI-specific rules; keep `Disallow` for private paths.
- **Closed:** disallow all listed tokens; accept loss of AI search visibility; fetchers that ignore robots.txt need server-side rules (WAF or auth).
- Google AI Overviews and AI Mode draw on the Search index: blocking Googlebot removes you from Search; `Google-Extended` does not affect Search.

## Rules
- Longest matching path wins; `Allow` beats `Disallow` on equal length (RFC 9309).
- A bot obeys the most specific `User-agent` group that matches, not all groups.
- robots.txt is public and advisory; do not list secret paths.
- Verify enforcement in access logs by user-agent; spoofing is possible, so use vendor-published IP lists when blocking matters.
