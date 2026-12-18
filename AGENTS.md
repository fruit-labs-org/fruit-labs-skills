# Fruit Labs Skills (repo facts)

- Public skill library for AI agents: `domains/<domain>/skills/<skill>/SKILL.md`. The format is in `docs/AUTHORING.md`; agent brief in `docs/AGENT_BRIEF.md`.
- Static site in `site/` (zero-dependency Node build): `node site/build.mjs` → `site/dist`, preview with `node site/serve.mjs`. Deployed as a Cloudflare Worker with static assets (`npx wrangler@4 deploy`) at `skills.fruitlabs.online` (Fruit Labs Cloudflare account; check `wrangler whoami` first).
- Checks: `node scripts/validate.mjs [--strict]`, `node scripts/gen-marketplace.mjs` (rewrites `.claude-plugin/marketplace.json`), `claude plugin validate .`.
- Release zips per domain: push a tag `vX.Y.Z` (`.github/workflows/release.yml`). The version lives in `version.json`.
- Third-party skills (`domains/voice-ai-elevenlabs`) keep NOTICE.md and their licence text; only the names are prefixed.
- Rules: English only. No personal data, client names, prices or secrets. Commits carry no Claude attribution (org preference). Author is "Fruit Labs".
- `.progress/` is a local build-progress page (gitignored): `python3 -I .progress/server.py` → http://127.0.0.1:8768.
