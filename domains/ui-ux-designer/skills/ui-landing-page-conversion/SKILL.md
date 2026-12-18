---
name: ui-landing-page-conversion
description: Designs and builds high-converting landing pages - above-the-fold hero with a clear value proposition, social proof, one primary call to action, short accessible forms, fast loading that passes Core Web Vitals (LCP, INP, CLS), analytics events and A/B tests. Use when the user asks to "design a landing page", "improve conversions", "our landing page doesn't convert", "write a hero section", "add a signup form", "make the page faster", "set up A/B testing", "track CTA clicks", or needs a launch, waitlist, lead-gen or product page.
license: MIT
metadata:
  author: Fruit Labs
  domain: ui-ux-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Landing page design for conversion

You get a landing page built around one audience, one promise and one action: a hero that says what it is and why it matters in under 5 seconds, proof that earns trust, a form with as few fields as the business can live with, Core Web Vitals in the "good" band (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at the 75th percentile), analytics that measure the funnel, and a test plan to improve it. Previews use real fonts and real copy from the first draft and are approved on localhost before anything goes live.

## Intake

1. **Who exactly lands here, from where?** (ad, search, email, social). Default: **one primary audience from one traffic source**; different sources with different intent get different pages.
2. **The one conversion?** Default: **one primary CTA** (sign up / book a demo / buy / join waitlist); secondary action at most "see how it works".
3. **Value proposition and proof available?** Customer logos, numbers, testimonials with permission, reviews, press. Default: **use only real, permitted proof**; if none, use specifics (what's included, guarantee, how it works) instead of fake social proof.
4. **Brand assets?** Fonts, colours, product screenshots. Default: **load the real brand font and real copy in the first preview**; no lorem ipsum.
5. **Stack and analytics?** Default: **static HTML/CSS (or the existing framework), privacy-friendly analytics with consent where required**, events defined in a tracking plan.
6. **Traffic volume?** Decides whether A/B testing is realistic. Default: **if < ~1,000 conversions/month, do sequential improvements + qualitative tests instead of A/B splits**.

## Output levels

- `quick`: hero copy (3 headline options), section outline, CTA and form spec.
- `standard` (default): full page design + build, responsive, accessible, CWV-checked, tracking plan, localhost preview with screenshots.
- `detailed`: standard + 2 hero variants, A/B test plan with sample size, consent-aware analytics, SEO basics (title, meta, OG image, structured data).
- `expert`: detailed + message-match variants per traffic source, experiment roadmap, dashboard spec, post-launch review at 2 and 6 weeks.
- Audience: `beginner` explains each section's job; `pro` ships code and numbers; `client-ready` adds annotated screenshots and the rationale per section.

## Workflow

1. **Message first** (`references/page-anatomy.md`): write the value proposition as headline (outcome, ≤ 10 words) + subhead (who it's for + how, 1–2 lines) + CTA label (verb + outcome: "Start free trial", not "Submit"). Write 3 options; pick with the client.
2. **Section outline** (typical order; drop what you can't fill honestly): hero → proof strip → problem/outcome → how it works (3 steps) → benefits with product visuals → testimonials/case numbers → objections/FAQ → pricing or what's included → final CTA → footer (legal, contact).
3. **Wireframe the hero at 390 px and 1440 px.** Above the fold on mobile: headline, subhead, primary CTA, and a visual or proof. One idea per frame: simple, calm, generous whitespace; thin display type can be right-aligned when the visual weight sits left.
4. **Form.** Fewest fields that the next step needs (email only for waitlists; name+email+company for demos). Labels above fields, correct `type` and `autocomplete`, inline errors, no CAPTCHA puzzles without an accessible alternative (WCAG 3.3.8), clear privacy line. Success state says what happens next.
5. **Build for speed** (`references/performance-cwv.md`): hero image as `<img>` with `fetchpriority="high"`, width/height set, modern format (AVIF/WebP), no lazy-loading on the LCP image; preload the one or two critical font files with `font-display: swap`; reserve space for embeds and banners (CLS); defer non-critical JS; keep third-party tags minimal.
6. **Accessibility:** contrast 4.5:1 text / 3:1 UI, focus visible and not hidden by a sticky header or cookie bar (2.4.11), targets ≥ 24 px (house 44 px for CTAs), motion respects `prefers-reduced-motion`, video has captions.
7. **Tracking plan** (`references/experiments-and-analytics.md`): events `page_view`, `cta_click` (with `location`: hero/final), `form_start`, `form_submit`, `generate_lead` or `sign_up`, `form_error` (field name only, never values). Consent first where the law requires it.
8. **Preview locally and get approval.** Run on localhost, screenshot mobile + desktop, run Lighthouse, send screenshots with the numbers. No deploy before approval.
9. **Launch, then measure.** Field CWV from real users (CrUX / web-vitals library) after ~28 days of traffic; funnel from analytics. Pick the biggest drop-off and test one change at a time.

## Quality bar

- [ ] A stranger can say what it is, who it's for and what to do next after 5 seconds on the hero (5-second test with 5 people).
- [ ] Exactly one primary CTA style; CTA label is a verb + outcome; repeated at the end.
- [ ] Message match: headline echoes the ad/email promise that brought the visitor.
- [ ] All social proof is real and permitted; numbers have a source; no fake scarcity timers.
- [ ] Form: labelled fields, correct `autocomplete`, inline specific errors, paste allowed, success state.
- [ ] Core Web Vitals: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 (lab check now, field p75 after launch).
- [ ] WCAG 2.2 AA quick checks pass (contrast, focus, target size, alt text, captions, headings in order).
- [ ] Real fonts and real copy in every preview; `grep -ri lorem` returns nothing.
- [ ] Tracking plan implemented; events verified in the analytics debug view; no personal data in event parameters.
- [ ] Consent banner (where required) doesn't cover focused elements or the CTA on mobile.

## Common mistakes

- **Clever headline, unclear offer.** "Reimagine your workflow" says nothing. Say the outcome and the category: "Book phone repairs in 2 minutes."
- **Too many CTAs.** Nav links, three buttons and a chat bubble compete. One primary action; remove or demote the rest (consider hiding main nav on paid-traffic pages).
- **Hero carousels.** Many visitors never get past slide one, and carousels add weight and motion. Pick the strongest message.
- **Lazy-loading the hero image** or putting it in a CSS background loaded late: LCP fails. Load it eagerly with `fetchpriority="high"`.
- **Web fonts swapping late** shift the layout and make clients judge the wrong typeface. Preload the critical files, use `font-display: swap`, match fallback metrics, and show the real font from the first preview.
- **Cookie banners and late-injected promos** pushing content down (CLS) or covering the CTA. Reserve space or overlay without shifting; never hide focus.
- **A/B tests on tiny traffic** declared "winning" after 3 days. Calculate sample size first, run full weeks, don't peek and stop.
- **Tracking form values** (emails, names) in analytics events. Send field names and error types only.
- **Deploying straight from the editor.** Always localhost preview and approval first.

## Verify before done

- Screenshots at 390×844 and 1440×900 (light/dark if supported).
- Lighthouse (Chrome DevTools or `npx lighthouse <url> --view` where allowed) on mobile: report LCP, CLS, TBT and the Accessibility score; note that INP needs field data or interaction testing.
- Keyboard pass: Tab from top to the form, submit with Enter, error announced, focus never hidden.
- Analytics debug view shows each event once with correct parameters.
- `grep -ri lorem` empty; all proof items have a source note.

## Handover

- Page source and assets; copy deck (headline options, final copy).
- Screenshots + Lighthouse report; CWV targets and how to monitor field data.
- Tracking plan (events, parameters, triggers) and consent notes.
- A/B test plan with hypothesis, metric, sample size, duration; experiment log template.

## Examples

1. "Design a waitlist landing page for our budgeting app launch." → hero options, outline, email-only form, built page on localhost with screenshots, CWV numbers, tracking plan.
2. "Our demo-request page converts at 1.2%. Fix it." → audit against the quality bar, funnel analysis, top 3 hypotheses ranked, redesigned hero + shorter form, A/B plan with sample size.
3. "Make this landing page faster; LCP is 4.8 s on mobile." → LCP element identified, image/font/JS fixes, before/after Lighthouse, field monitoring plan.
4. "Set up analytics events for our pricing page CTAs." → event taxonomy, parameters, consent handling, debug verification steps.

## References

- `references/page-anatomy.md`: section-by-section guide, headline formulas, proof types, CTA and form rules, hero visual guidance. Read at steps 1–4.
- `references/performance-cwv.md`: CWV thresholds, LCP/INP/CLS fixes, font loading. Read at step 5.
- `references/experiments-and-analytics.md`: tracking plan, consent, A/B sample size, test hygiene. Read at steps 7–9.
- `references/sources.md`: sources.
