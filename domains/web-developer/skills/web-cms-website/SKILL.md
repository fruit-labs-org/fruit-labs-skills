---
name: web-cms-website
description: Builds a content-managed website with an admin panel and blog that non-developers can edit safely, choosing the right CMS (Payload, Sanity, Strapi, Directus, WordPress, or a Git-based CMS) for the team, hosting and budget. Use when the user asks for a CMS website, a site with an admin panel, a blog, "let my team edit the content", headless CMS, WordPress site, news or articles section, or to migrate content between CMSs. Covers content modelling, roles, drafts and preview, media, SEO, RSS, caching/revalidation, backups, security hardening and editor handover.
license: MIT
metadata:
  author: Fruit Labs
  domain: web-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# CMS website (admin panel + blog)

You get a website whose content editors can change pages and publish blog posts from an admin panel without touching code, with drafts, preview, roles, image handling, SEO fields, RSS and backups. The public site stays fast (static or cached pages, Core Web Vitals good) and accessible (WCAG 2.2 AA), and the admin is locked down (OWASP Top 10 2025: access control, misconfiguration, supply chain).

## Intake

1. **Who edits, how many, how technical?** Default: 1–5 non-technical editors, roles Admin + Editor.
2. **Hosting constraint?** Default: self-host on the same server as the site (Postgres as a separate standalone database resource). If no server → hosted CMS (Sanity) or WordPress managed hosting.
3. **Existing content to migrate?** Default: none. If yes: source format, URL list for 301s, number of posts and media files.
4. **Content types beyond pages and posts?** Default: Pages, Posts, Authors, Categories, Media, Site settings (global).
5. **Preview before publish needed?** Default: yes, draft preview via a signed preview route.
6. **Plugin ecosystem required (forms, memberships, multilingual, page builder)?** Default: no; if the client insists on a large plugin ecosystem or a hosting partner who only knows WordPress → WordPress.
7. **Languages?** Default: one; multi-locale fields only if asked.

## Output levels

| Level | Produces |
|---|---|
| `quick` | Git-based CMS (Markdown + Keystatic/Decap) on a static site; blog list/detail, RSS |
| `standard` (default) | Chosen CMS + Next.js/Astro front end, content model, roles, drafts + preview, media pipeline, SEO fields, sitemap/RSS, revalidation, backups |
| `detailed` | Standard + content migration with 301 map, scheduled publishing, editorial workflow, editor guide with screenshots |
| `expert` | Detailed + multi-locale, search (Postgres FTS or a search service), audit log, CI migration checks, staging content sync |

Audience switch: `beginner`, `pro`, `client-ready` (editor training guide, roles handover, no jargon).

## Workflow

1. **Project memory.** `AGENTS.md` (stack, CMS, commands, env var names, hosting/account), `MEMORY.md` (state, decisions with reasons), `CLAUDE.md` = `@AGENTS.md`.
2. **Choose the CMS** with the decision guide in `references/cms-decision-guide.md`. Summary:
   - Next.js team, self-host, typed code-first config → **Payload 3** (installs into the Next.js `app/` folder; Postgres via `@payloadcms/db-postgres`). Payload 4 is in beta at time of writing — don't use for client work until stable.
   - Real-time collaborative editing, no server to run, structured content → **Sanity** (hosted content lake, self-hosted or hosted Studio).
   - Separate standalone CMS service with a REST/GraphQL API for several front ends → **Strapi 5**.
   - Data already lives in a SQL database, or an internal-tool admin over existing tables → **Directus**.
   - Editors know WordPress, large plugin needs, budget hosting → **WordPress 7** (classic or headless).
   - Developers are the only editors → Git-based Markdown/MDX, no CMS server.
   Record the choice and the reason in `MEMORY.md` → Decisions.
3. **Content model first.** Write `docs/content-model.md`: each collection, fields, validation, relations, who can create/publish. Required for Posts: title, slug (unique, auto from title, editable), excerpt, cover image (with required alt text), body (rich text), author, categories, `publishedAt`, status (draft/published), SEO group (meta title, description, OG image, `noindex`). See `references/content-model.md`.
4. **Scaffold.** Example Payload: `npx create-payload-app@latest` (choose the Postgres template) or add to an existing Next.js app. Set `DATABASE_URI`, `PAYLOAD_SECRET` as env vars. On Coolify, create Postgres as its own standalone database resource and pass its internal URL.
5. **Access control.** Roles: Admin (users, settings), Editor (create/edit/publish content), optionally Author (own drafts only). Deny by default; public API exposes published documents only. Enforce on the server in the CMS access functions, never only by hiding UI.
6. **Drafts and preview.** Enable versions/drafts. Preview route requires a secret and sets draft mode (`await draftMode()` in Next 16 — async). Never cache draft responses.
7. **Front end.**
   - Blog index (paginated, newest first), post page, category pages, author pages, RSS (`/rss.xml`), sitemap, `Article`/`BlogPosting` JSON-LD.
   - Images through the framework image component; width/height from the media record; required alt text.
   - Mobile-first layout, readable measure (≈ 65–75 chars), code blocks and tables scroll horizontally on small screens.
   - Loading states (search, pagination, admin actions in custom components) use the same spinner everywhere.
8. **Caching and revalidation.** Public pages static or cached; on publish, a CMS `afterChange` hook calls on-demand revalidation (`revalidateTag(tag, 'max')` / `revalidatePath` in Next 16; Astro: rebuild webhook or server render with CDN cache). Test that a publish appears within the expected time.
9. **Media.** Store uploads in object storage (S3-compatible / R2) in production, not the container filesystem (lost on redeploy). Limit upload types and size (e.g. images ≤ 10 MB, no SVG uploads from untrusted users unless sanitised).
10. **Hardening.** Admin on HTTPS only, strong passwords + 2FA where the CMS supports it, rate-limited login, admin path not indexed, dependency audit (`npm audit`, Dependabot/Renovate), WordPress: minimal plugins, auto-updates for minor/security releases, disable file editing (`DISALLOW_FILE_EDIT`).
11. **Backups.** Nightly Postgres dump + media bucket versioning; test a restore into a scratch database before launch.
12. **Localhost demo** of both the public site and the admin (create → preview → publish a post). **Deploy only after approval.** Cloudflare deploy: `npx wrangler whoami` first. Every domain (site and admin) gets SSL.
13. **Report** as bullets: what, where (site URL, admin URL, environment), version/commit, what's left. Update `MEMORY.md`.

## Quality bar

- [ ] Editors can create, preview, schedule (if in scope) and publish a post without developer help (tested by someone non-technical or by following the editor guide literally)
- [ ] Drafts are never publicly reachable; public API returns published docs only (tested with an anonymous request)
- [ ] Roles enforced server-side; Editor cannot create users or change settings (OWASP A01 Broken Access Control)
- [ ] Admin: HTTPS, rate-limited login, 2FA if available, not in sitemap, `noindex`
- [ ] Required alt text on images; headings in order in rich text output; WCAG 2.2 AA on public templates
- [ ] CWV good / Lighthouse mobile Performance ≥ 90 on home, blog index and a long post with images
- [ ] Publish → live within the agreed time (e.g. ≤ 60 s) via revalidation, verified
- [ ] RSS validates (W3C Feed Validator), sitemap lists published posts only, `BlogPosting` JSON-LD passes Rich Results Test
- [ ] Media in object storage; survives a redeploy
- [ ] Backups automated and one restore tested
- [ ] Dependencies current, no known critical vulnerabilities (OWASP A03 Software Supply Chain Failures)

## Common mistakes

| Failure | Why | Fix |
|---|---|---|
| Uploaded images vanish after redeploy | Media written to the container disk | S3/R2 storage adapter from day one |
| Editors see old content for hours | Full static build with no revalidation hook | `afterChange` hook → on-demand revalidation; test it |
| Draft posts indexed by Google | Preview URL without auth, or drafts in API | Signed preview secret, draft mode, `noindex` on preview |
| WordPress hacked via abandoned plugin | 30 plugins, no updates | Minimal plugin set, auto-updates, remove unused, WAF |
| Rich text produces div soup and H1s in posts | Editor allows every block/heading level | Restrict editor features: H2–H4 only, no inline colour, alt required |
| Database inside the app's docker-compose wiped on redeploy | Compose volume tied to the app | Standalone database resource with its own backups |
| Slug changes break links | No redirect on slug edit | Store previous slugs, auto-301 |
| Wrong CMS for the team | Chosen by developer taste | Decide by editor skills, hosting and integrations; record why |

## Verify before done

1. Run the editor flow on localhost and show screenshots: create post → preview → publish → visible on the public page.
2. Anonymous `curl` of the CMS API for a draft returns 401/403/404, not the document.
3. Log in as Editor; attempt to open user management → denied (screenshot or response code).
4. Lighthouse mobile on home, blog index, a long post; `npx @axe-core/cli` on the same URLs → 0 violations.
5. RSS through the W3C Feed Validator; `BlogPosting` through the Rich Results Test.
6. Redeploy, then confirm an uploaded image still loads.
7. Restore last night's backup into a scratch DB and count rows in posts.
8. Post-deploy: HTTPS valid for site and admin domains, HTTP redirects.

## Handover

- Repo with `AGENTS.md`, `MEMORY.md`, `CLAUDE.md`, `README.md`, `docs/content-model.md`
- Editor guide (create, images and alt text, SEO fields, preview, publish, unpublish), with screenshots
- Admin accounts created for the client (they set their own passwords); our account removed or downgraded on handover if agreed
- Env var names and where set: `DATABASE_URI`, `PAYLOAD_SECRET` (or CMS equivalent), `S3_*`/`R2_*`, `PREVIEW_SECRET`, `REVALIDATE_SECRET`
- Backup schedule, restore steps, update policy
- Deploy report bullets: what, where, version, what's left

## Examples

1. "Build our company site with a blog my marketing team can update themselves." → Payload 3 inside Next.js 16, Postgres standalone resource, Editor role, drafts + preview, revalidation on publish, editor guide.
2. "We have 400 WordPress posts; move to something faster but keep SEO." → Headless choice or modernised WordPress per decision guide, migration script, 301 map, image re-hosting, ranking-safe launch.
3. "Simple blog for a developer, posts in Markdown, no admin server." → Quick level: Astro content collections + Keystatic, RSS, sitemap.
4. "Add an admin panel to manage team members and case studies on our Next.js site." → Payload collections for Team and Case Studies, roles, revalidation.

## References

- `references/cms-decision-guide.md` — comparison and decision tree with trade-offs. Read at step 2.
- `references/content-model.md` — field-level model for pages/posts/settings, rich-text rules, slug redirects. Read at step 3.
- `references/ops-and-security.md` — revalidation wiring, media storage, backups, WordPress hardening, migration recipe. Read at steps 8–11.
- `references/sources.md` — URLs this skill relies on.
