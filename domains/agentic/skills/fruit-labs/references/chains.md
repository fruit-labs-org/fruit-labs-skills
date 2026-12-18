# Workflow chains

Each chain lists steps as `domain → kind of skill → output`. Resolve the exact skill name
with `scripts/skill_catalog.py --find "<keywords>"` (keywords given in brackets). A step
with no matching skill becomes a manual step in the plan; say so.

Gates marked **G** need the user's yes before the next step. Gates marked **G!** guard an
outward action (spend, deploy, publish, send) and are never skipped, even at `quick`.

---

## 1. Product film (3D or motion)

Goal: a 30–120 s product film, 4K master plus social cuts.

1. `business-analyst` or manual → product brief; scrape the official product page and verify every claim [`brief`]. **G** claims and message approved.
2. `agentic` → `agentic-planner`: contract files (dimensions, names, shot list with global frame ranges, shared materials module). 
3. `motion-and-audio` → music pick and beat grid [`music`]. Agents can't listen: the user checks audio by ear.
4. `3d-artist` → storyboard contact sheet [`blender film`]. **G** storyboard.
5. `agentic` → `multi-agent-orchestration`: one agent per model/scene; proof stills reviewed by each agent.
6. `3d-artist` → real 3D stills; `motion-and-audio` → titles rendered over the stills. **G** stills with titles on.
7. `agentic` → `multi-machine-compute`: farm render across machines. **G!** before committing render hours.
8. `video-editor` → edit, grade, mix, master; captions [`edit`, `captions`].
9. `social-media-manager` → cut-downs, thumbnails, post copy [`captions`]. **G!** before posting.
10. `support-and-ops` → archive with checksum verify, then clean up [`cleanup`].

## 2. Business website launch

Goal: a live, fast, findable site on the client's own domain with working email.

1. `business-analyst` or `trainer` (project planning) → sitemap, pages, goals [`project planning`]. **G** scope.
2. `graphic-designer` → logo and brand basics if missing [`logo`, `brand`].
3. `seo-and-content` → page copy, titles, meta descriptions, keyword map [`seo`, `content`].
4. `ui-ux-designer` → wireframes / design tokens (skip at `quick`) [`wireframe`].
5. `web-developer` → build [`landing page`, `business site`]. **G** local preview with screenshots.
6. `support-and-ops` → domain, DNS, SSL, business email with SPF/DKIM/DMARC [`dns email`].
7. `tester-qa` → cross-browser, forms, accessibility, Core Web Vitals [`test`].
8. **G!** go-live. Deploy; report as a bulleted list.
9. `support-and-ops` → maintenance retainer offer [`maintenance`].

## 3. App to the stores

Goal: an app approved and live on the App Store and Google Play.

1. `mobile-developer` → release build, versioning, signing [`android`, `ios`, `flutter`].
2. `tester-qa` → test plan and device pass [`test plan`].
3. `graphic-designer` / `ui-ux-designer` → icon, screenshots, feature graphic at current store sizes.
4. `seo-and-content` → store listing copy and keywords.
5. `business-documents` → privacy policy and terms (with professional review).
6. `support-and-ops` → store accounts, privacy labels / Data safety, account deletion, testing tracks [`app store`]. **G** listing review.
7. **G!** submit for review. Never work around review rules.
8. `support-and-ops` → staged rollout and post-launch monitoring.

## 4. Monthly social pack

Goal: a month of posts, ready to schedule.

1. `social-media-manager` → content calendar with pillars and dates [`content calendar`]. **G** calendar.
2. `seo-and-content` → hooks and long captions where needed.
3. `graphic-designer` → post graphics and carousels in brand style; `batch-design-variants` for options.
4. `video-editor` / `motion-and-audio` → reels and short videos.
5. `social-media-manager` → captions and hashtags [`captions hashtags`]. **G** full pack preview.
6. **G!** schedule or post.

## 5. Brand kit

Goal: a usable identity system.

1. `business-analyst` or `trainer` (consultation) → positioning, audience, tone [`consultation`].
2. `graphic-designer` → logo directions via `batch-design-variants` → contact sheet. **G** pick.
3. `graphic-designer` → final logo set (SVG/PNG, light/dark, mono, favicon), colours, type.
4. `ui-ux-designer` → design tokens for web/app [`design system`].
5. `business-documents` → letterhead, invoice, proposal templates.
6. `social-media-manager` → profile and cover images, post templates.
7. Handover: brand guide PDF plus source files.

## 6. E-commerce launch

Goal: a store that takes real orders.

1. `business-analyst` → catalogue, shipping, tax and payment requirements. **G** scope.
2. `data-and-cms` → product data model and import [`cms`, `import`].
3. `web-developer` → storefront [`e-commerce`, `store`]. **G** local preview.
4. `ai-and-automation` → order notifications, inventory sync (optional).
5. `support-and-ops` → domain, SSL, email authentication (transactional mail must pass DMARC).
6. `business-documents` → refund, shipping, privacy, terms (with professional review).
7. `tester-qa` → checkout test with a sandbox payment; never real cards in tests.
8. `seo-and-content` → product SEO, structured data.
9. **G!** switch payments to live and launch.
10. `social-media-manager` → launch campaign (chain 4).

---

## Composing a new chain

- Inputs before outputs: brief → brand → content → build → test → publish → promote → maintain.
- Put the cheapest proof first (sketch, contact sheet, local preview) and the expensive step after a gate.
- One owner skill per deliverable; supporting skills feed it files, not opinions.
