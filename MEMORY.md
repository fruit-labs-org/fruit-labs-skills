# Project memory
_Last updated: 2026-12-18 by Claude (Opus)_

## Current goal
Launch Fruit Labs Skills v1.0.0: every Fruit Labs service as an expert AI skill (24 domains), public repo + static site, linked from fruitlabs.online.

## In progress
- [ ] 8 agents writing domains, 1 agent building site/ (started 2026-12-18)
- [ ] Root files done: README, LICENSE, CONTRIBUTING, CHANGELOG, CI, validate + marketplace scripts

## Next steps
1. When agents finish: validate --strict, fix issues, regenerate the marketplace, build the site, check links.
2. Privacy review (grep + read samples), then create the public repo fruit-labs-org/fruit-labs-skills, push, tag v1.0.0.
3. Deploy site/dist to Cloudflare Pages + custom domain skills.fruitlabs.online.
4. Link from fruitlabs.online (repo fruit-labs-online) + add to its llms.txt.

## Decisions
- 2026-12-18: Static site + GitHub only; no npm, no hosted MCP in v1 (a static site can't host MCP).
- 2026-12-18: Bundled the user's own skills-manager-cli and the official ElevenLabs skills (MIT) with credit; not reachmora.
- 2026-12-18: The site says "senior-expert depth", not "60 years", to avoid unverifiable claims.
