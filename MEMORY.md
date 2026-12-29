# Project memory
_Last updated: 2026-12-29 by Claude_

## Current goal
v1.1.0 is live at https://skills.fruitlabs.online (171 skills, 24 domains). Keep it current and add skills over time.

## In progress
- Nothing.

## Next steps
1. Re-check facts flagged in each skill's `references/sources.md` (versions, tax rules, platform limits).
2. User to review the "proven" labels; agents assigned some by judgement.
3. Optional: check Cloudflare Web Analytics for visits (zone-level automatic beacon, no manual snippet).

## Decisions
- 2026-12-18: Static site + GitHub only; no npm, no hosted MCP in v1 (a static site can't host MCP).
- 2026-12-18: Bundled the user's own skills-manager-cli and the official ElevenLabs skills (MIT) with credit; not reachmora.
- 2026-12-18: The site says "senior-expert depth", not "60 years", to avoid unverifiable claims.
- 2026-12-18: Hosted as a Cloudflare Worker with static assets (`npx wrangler@4 deploy`), on the Fruit Labs account.
- 2026-12-18: Mobile navbar is the floating pill with menu button and dropdown card, same as Fruit Design (user's choice; not a full-screen overlay).

- 2026-12-18: The site UI follows Fruit Design (user's main requirement): same tokens, self-hosted DM Sans, bar, hero, step blocks, cards, menu and search palette. Source of truth: fruit-labs-design/apps/web/src/app/globals.css. Header wordmark is "Fruit Skills".

## Log
- 2026-12-29: 1.1.0 released: 8 skills distilled from the Obsidian vault playbooks (cloud GPU render, human motion, admin panel, page standard, in-app assistant, cartoon reel, retail reel, release everywhere). Human motion and assistant are `starter`.
- 2026-12-23: 1.0.1 released (8 source links repaired, Malaysia e-invoice phase 4 and exemption checked on the LHDN page). Release order: push main, push tag, deploy the site at once so checksums match. Later: Firebase now prefers Installation IDs over registration tokens; the push guide still uses tokens.
- 2026-12-23: Website fix pass; `?ref=` on /install/ could inject commands into the copied text, now only `main` or `vX.Y.Z` tags are accepted. Commit d235e0c, deployed (Worker version 6b6c2b54), checked live. The 8 dead source links were repaired in 1.0.1.
- 2026-12-18: Repo public, tag v1.0.0, site live, linked from fruitlabs.online.
- 2026-12-20: Home hero redesigned to match Fruit Brain: a cut orange whose slices are fields; you ask, one slice lifts out, the skill asks, does and checks. Files: `site/lib/hero.mjs`, `site/assets/hero.css`. Examples come from the real skills.
- 2026-12-20: New hero and the Fruit Design look deployed to https://skills.fruitlabs.online (version cd045d77) and pushed.
