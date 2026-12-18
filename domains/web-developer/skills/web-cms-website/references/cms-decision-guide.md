# CMS decision guide (state at 2026-12)

Versions seen at time of writing (check before starting): Payload 3.9x stable (4.0 in beta), Strapi 5.x, Directus 12.x (third-party reports; confirm on GitHub), WordPress 7.0 (released 2026-05-20), Sanity Studio current major.

## Comparison

| | Payload 3 | Sanity | Strapi 5 | Directus | WordPress 7 | Git-based (Keystatic/Decap) |
|---|---|---|---|---|---|---|
| Hosting | Self-host, inside Next.js app | Hosted content lake (SaaS); Studio self- or hosted | Self-host Node service (or vendor cloud) | Self-host over your SQL DB (or vendor cloud) | Any PHP host / managed WP | None: content in repo |
| DB | Postgres, SQLite, MongoDB | Vendor-managed | Postgres, MySQL, SQLite | Postgres, MySQL, SQLite, others | MySQL/MariaDB | Files |
| Config | TypeScript code | Schema in code (TS) | Admin UI + code | Admin UI over DB schema | Admin UI + PHP | Code |
| Best when | Next.js team, typed, one deploy | Collaborative editing, no ops | Multiple front ends via API | Existing database, internal tools | Editors know WP, plugin needs, cheap hosting | Developer-only editors |
| Watch out | Tied to Next.js versions it supports; plan upgrades together | Usage-based plan limits; data lives with vendor | Separate service to run and upgrade | Licence terms for larger orgs (check current licence) | Plugin security, PHP updates, performance tuning | Non-developers struggle with Git workflows |

## Decision tree

1. Are developers the only editors? → **Git-based**. Stop.
2. Does the client already run WordPress, need WP plugins (memberships, LMS, WooCommerce) or a WP-only hosting partner? → **WordPress** (consider headless only if performance/front-end control is a hard requirement and they accept losing many plugin front-ends).
3. Is there an existing SQL database to expose/edit? → **Directus**.
4. Must the team avoid running servers/databases, or need real-time multi-editor collaboration? → **Sanity**.
5. Is the front end Next.js and the team TypeScript-first? → **Payload 3** (single deploy, Local API, no HTTP hop).
6. Several front ends (web, mobile, kiosk) consume one content API and the CMS should be its own service? → **Strapi 5** (or Payload deployed standalone).

## Trade-offs that bite later

- **Single deploy vs separate service:** Payload-in-Next is simple to run but CMS upgrades and Next upgrades are coupled. Strapi/Directus as separate services decouple them at the cost of one more thing to host, monitor and back up.
- **Hosted vs self-hosted:** hosted removes ops and backups from you but adds plan limits (API requests, documents, seats) and data-residency questions.
- **Page builders:** visual builders please clients but create layout debt and accessibility regressions. Prefer a fixed set of well-built blocks (Hero, Text, Image+Text, CTA, FAQ, Gallery) with constrained options.
- **Rich text format:** Payload (Lexical), Sanity (Portable Text), WordPress (Gutenberg blocks) all store structured rich text; migrations between them need a converter. Budget time for it.

Verify vendor pricing and licence terms on their sites at decision time; they change. No prices here by policy.
