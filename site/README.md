# Fruit Labs Skills site

Static, zero-dependency site. Reads `../domains`, `../templates`, `../CHANGELOG.md`, `../version.json` at build time.

- Build: `node site/build.mjs` (writes `site/dist`; `--root <dir>` to read another repo root)
- Serve: `node site/serve.mjs [--port 4321]` (or `PORT=...`)
- Check: `node site/check-links.mjs` (internal links; external links are not fetched)
- Test: `node --test site/test/site.test.mjs`

## Layout
- `build.mjs`: all pages, `skills.json`, `llms.txt`, `llms-full.txt`, `/raw/<domain>/<skill>/...`, `sitemap.xml`, `robots.txt`, `feed.xml`, `changelog.json` (from `CHANGELOG.md`), `_headers`
- `lib/markdown.mjs`: markdown renderer
- `assets/`: `tokens.css` (Fruit Labs tokens), `style.css`, `app.js`, `install-core.mjs` (install prompt/command logic, also shipped to the browser)
- `assets/og.png`: the 1200x630 share image
- `data/agents.json`: per-agent skills folders, with source URLs and a `status` (verified / caveat / generic)
- `data/bundles.json`: install bundles; `data/overrides.json`: per-domain/skill metadata overrides
- `content/guides/*.md`: guides
- `test/fixtures/`: sample repo for `--root`

## Notes
- Skills without Fruit Labs metadata get their domain from the path. Third-party skills (ElevenLabs) show a badge and credit linking to their NOTICE.md.
- Domains/skills missing `SKILL.md`, `README.md` or `CHEATSHEET.md` are skipped or shown without that part, with a build warning.
- Templates are listed at `/guides/templates/` (`/templates/` redirects there).
- The build does not deploy or run git.
