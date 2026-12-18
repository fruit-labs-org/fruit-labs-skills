# Build vs buy

| Factor | Hosted course platform | WordPress + LMS plugin | Moodle | Open edX | Custom |
|---|---|---|---|---|---|
| Time to launch | Days | 1–3 weeks | 2–6 weeks | 1–3 months | 3+ months |
| Needs a developer | No | Occasionally | Admin + occasional dev | Yes (DevOps) | Yes, ongoing |
| Ownership of code/data | Low (export varies) | High | High (GPL) | High (AGPL) | Full |
| Selling/marketing tools | Strong built-in | Via plugins (WooCommerce etc.) | Weak (enrolment plugins) | Via ecommerce add-ons | Build it |
| Grading, cohorts, roles | Basic | Moderate | Very strong | Strong (MOOC) | Build it |
| Scale | Vendor-managed | Depends on hosting/caching | Large with tuning | Very large | Your design |
| SCORM/xAPI/LTI | Varies by plan | Via add-ons | Built in (SCORM, LTI) | LTI, SCORM via XBlock | Use libraries/services |
| Fees model | Subscription and/or transaction fees | Plugin licences + hosting | Hosting (or managed partner) | Hosting + ops | Team + hosting |

## Choose when
- **Hosted:** solo creator/coach, speed matters, marketing funnels and community needed, no ops appetite. Risk: platform lock-in, fee changes. Mitigate: own the domain, email list and master video files.
- **WordPress LMS:** existing WordPress site, blog-led marketing, wants ownership. Risk: plugin conflicts, performance. Mitigate: managed WP hosting, object cache, staging.
- **Moodle:** institutions, compliance training, complex grading/gradebooks, many roles, multi-language. Current line: 5.x (5.3 LTS in 2026; PHP 8.3–8.4 from 5.2). Use a managed host or partner if no admin.
- **Open edX:** MOOC-style, very large audiences, XBlocks; deploy with Tutor (Docker). Needs real ops skills.
- **Custom:** the learning experience *is* the product. Still don't hand-roll video streaming, payments, or auth — use services.

## Questions that flip the decision
- Need to sell inside the app stores? In-app purchase rules apply to digital content — check Apple/Google policy.
- Live classes? Integrate a video-meeting tool via API/LTI rather than building.
- B2B (sell seats to companies)? Needs groups/organisations, seat management, invoicing — Moodle, some hosted platforms, or custom.
- Offline/mobile learning in low-bandwidth regions? Moodle app supports offline; plan downloadable content.
