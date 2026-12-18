---
name: online-course-platform
description: Plans and builds an online course or learning platform (LMS), from a build-vs-buy decision through launch. Covers Moodle, Open edX, WordPress LMS plugins, hosted course platforms and custom builds; course/lesson/quiz data model; video hosting with signed URLs; progress tracking; certificates; payments and subscriptions; SCORM, xAPI, cmi5 and LTI 1.3; WCAG 2.2 AA; and analytics. Use it when the user asks for an "online course website", "LMS", "e-learning platform", "sell my course", "coaching academy", "training portal", "SCORM upload" or "add quizzes and certificates".
license: MIT
metadata:
  author: Fruit Labs
  domain: software-solutions
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Online course and learning platform

You get the right platform for the client's scale and budget, configured or built end to end: courses with lessons, video, quizzes and assignments, progress that never loses a learner's place, verifiable certificates, payments, and accessible pages. The bar: a learner on a phone with a screen reader can enrol, pay, watch, pass, and download a certificate; the owner can see who is stuck.

## Intake

1. **Who learns and how many?** Public buyers, employees, school students? Expected learners in year one? Default: public buyers, under 5,000 learners.
2. **What's sold and how?** One-off course, bundle, subscription, cohort with live sessions, free + certificate fee? Default: one-off purchase per course + coupon codes.
3. **Content types:** video, PDFs, quizzes, assignments with grading, live classes, SCORM packages from authoring tools? Default: video + quizzes + downloadable resources.
4. **Ownership and team:** does the client want to own the code/data and have a developer, or want no maintenance? Default: no-maintenance (hosted or managed) unless they have a developer.
5. **Integrations:** existing website (WordPress?), CRM/email list, a school LMS needing LTI, SSO? Default: email-marketing tool + Stripe/Razorpay-style payment gateway for their country.
6. **Region and compliance:** where learners and the business are (tax on digital services, data protection, minors)? Default: ask; children under 13/16 change consent rules — flag for legal review.

## Output levels

- **quick:** recommendation memo (platform + why), sitemap, one sample course configured on a trial.
- **standard (default):** chosen platform configured end to end: branding, 1 full course, payments live in test mode, certificates, emails, accessibility pass, admin guide.
- **detailed:** standard + migration of existing content, SSO, analytics dashboard (completion funnel), SCORM/xAPI support, backups and staging, load test for launch day.
- **expert:** custom or heavily extended platform: LTI 1.3 tool/platform, xAPI LRS, multi-tenant B2B portals, DRM-protected video, adaptive learning paths, data warehouse.
- **Audience:** `beginner` = plain-language admin guide; `pro` = architecture + runbooks; `client-ready` = proposal with options matrix and roll-out plan.

## Workflow

1. **Decide build vs buy** with the matrix in `references/platform-choice.md`. Rules of thumb:
   - Creator selling a few courses, no developer → **hosted course platform** (fastest; you rent features and pay platform fees).
   - Already on WordPress, wants ownership, modest scale → **WordPress + LMS plugin** (LearnDash, Tutor LMS, LifterLMS, Sensei) on good hosting.
   - Schools, universities, corporate training with grading, cohorts, roles → **Moodle** (5.x; PHP 8.3+ from 5.2) or **Open edX** (MOOC-scale, heavier ops).
   - Unique product (marketplace, adaptive engine, app-first) and a funded team → **custom build**, but use LTI/xAPI so content and tools plug in.
2. **Information architecture:** Course → Module/Section → Lesson (video/text/file) → Quiz/Assignment. Define completion rules per lesson (watched ≥90 %, quiz pass mark, manual). Define prerequisites/drip schedule.
3. **Video:** never serve raw MP4 from the web server. Use a video platform or object storage + CDN with **HLS adaptive streaming**, signed/expiring URLs, domain restriction, and captions (WebVTT). Real DRM (Widevine/FairPlay/PlayReady) only for high-value content; it adds cost and device friction. Note: nothing stops screen recording — set client expectations.
4. **Progress tracking:** save position server-side every ~10–15 s and on pause/unload (`navigator.sendBeacon`); idempotent `progress(learner, lesson, position, completed)` writes; resume across devices.
5. **Assessment:** question banks with randomisation; time limits only if needed (they hurt accessibility — offer extensions); store every attempt; show feedback per item.
6. **Certificates:** generated on completion with unique ID + verification URL (`/verify/<id>`), learner name as entered, course, date, hours. Consider Open Badges 3.0 / verifiable credentials if employers need to verify.
7. **Payments:** gateway with hosted checkout (PCI DSS scope stays minimal — SAQ A), webhooks drive enrolment (never the browser redirect), refunds revoke access, invoices with tax fields for the region, coupons, failed-payment dunning for subscriptions. Digital-services tax/VAT: get an accountant's confirmation.
8. **Standards** (`references/elearning-standards.md`): import SCORM 1.2/2004 packages from authoring tools; prefer **cmi5** (xAPI-based, works outside the browser LMS frame) for new tracked content; **LTI 1.3 / LTI Advantage** to plug tools into school LMSs or embed external tools.
9. **Accessibility:** WCAG 2.2 AA — captions on all video, transcripts, keyboard-operable player, focus visible, target size ≥24×24 CSS px, no drag-only interactions in quizzes, accessible authentication (no cognitive puzzles), error messages tied to fields.
10. **Ops:** staging site, daily backups with a tested restore, uptime monitor, transactional email with SPF/DKIM/DMARC, launch-day load test (target concurrent learners ×3).

## Quality bar

- [ ] Platform choice documented with the decision matrix and trade-offs the client signed off.
- [ ] Learner journey works on mobile: sign up → pay → lesson → quiz → certificate, no errors.
- [ ] Enrolment granted only by verified payment webhook; refund revokes access.
- [ ] Progress resumes on another device within one save interval.
- [ ] Videos stream via HLS/CDN with expiring URLs; captions on 100 % of videos.
- [ ] WCAG 2.2 AA: axe/Lighthouse accessibility audit with 0 serious issues on lesson, quiz, checkout pages; manual keyboard + screen reader pass.
- [ ] Core Web Vitals "good" on landing and lesson pages (LCP ≤2.5 s, INP ≤200 ms, CLS ≤0.1).
- [ ] Certificates verifiable at a public URL; IDs not guessable.
- [ ] SCORM/cmi5 package tested (completion + score recorded) if used; LTI 1.3 launch tested if used.
- [ ] Privacy policy, terms, refund policy published; data export/delete process exists.
- [ ] Backups restored once on staging.

## Common mistakes

- **Choosing a custom build for a creator with two courses.** Months of work to rebuild what hosted platforms do. Fix: start hosted, keep content portable (own the videos and email list).
- **Granting access on the "thank you" page redirect.** Users close the tab or forge it. Fix: webhook-driven enrolment with signature verification.
- **Video on shared hosting.** Bandwidth bills, buffering, easy downloads. Fix: video platform/CDN with HLS.
- **No captions.** Excludes deaf learners, fails WCAG 1.2.2, hurts completion in noisy places. Fix: auto-captions + human edit.
- **Progress saved only on "Mark complete".** Learners lose their place and quit. Fix: periodic server-side saves.
- **SCORM in a cross-origin iframe** with content on a CDN — the SCORM API can't be found. Fix: same-origin serving or a SCORM dispatch/proxy, or use cmi5.
- **Time-limited quizzes with no accommodation** — accessibility complaint waiting to happen. Fix: per-learner extensions.
- **Plugin sprawl on WordPress LMS** (10+ add-ons) → slow and fragile updates. Fix: one LMS + few, maintained add-ons; staging for updates.

## Verify before done

1. Run the full learner journey with a test card on desktop and a real phone; record a screen capture.
2. Trigger the payment webhook replay and a refund; show enrolment granted once and revoked.
3. Start a video on device A, continue on device B → same position.
4. Run axe or Lighthouse accessibility on the lesson, quiz and checkout pages; show results; do a keyboard-only run.
5. Lighthouse performance on landing + lesson (mobile); show CWV numbers.
6. Upload a SCORM/cmi5 test package and show the recorded completion/score (if in scope).
7. Restore last night's backup to staging and log in.

## Handover

- Admin guide (create course, add lesson, issue refund, export learners), with screenshots.
- Decision record (platform choice), architecture diagram, credentials list by *name* only (stored in the client's password manager).
- Content style guide: video specs (1080p, captions, chapter markers), quiz conventions.
- Runbook: backups, updates on staging first, incident contacts.
- Test evidence from "Verify before done".

## Examples

1. "I want to sell my photography course online with videos and a certificate." → hosted-vs-WordPress comparison, recommendation, configured course with HLS video, quizzes, verifiable certificates, payments, emails.
2. "Our company needs a training portal for 2,000 staff with SSO and compliance reports." → Moodle (or managed Moodle) with SSO (SAML/OIDC), cohorts, completion reports, SCORM import, backup/restore plan.
3. "Build a custom learning app where tutors run cohorts and students submit assignments." → custom architecture (auth, courses, cohorts, submissions, grading), video pipeline, LTI 1.3 for external tools, xAPI events, accessibility plan.
4. "Our SCORM courses don't save progress in the new LMS." → diagnosis (API discovery, cross-origin, suspend_data limits in SCORM 1.2), fix or cmi5 migration plan.

## References

- `references/platform-choice.md` — build-vs-buy matrix and per-platform notes; read at intake.
- `references/elearning-standards.md` — SCORM, xAPI, cmi5, LTI 1.3, Open Badges; read when content or tools must interoperate.
- `references/sources.md` — URLs for versions and standards.
