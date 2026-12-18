---
name: website-copywriting
description: Writes and rewrites website copy page by page: message hierarchy, home, service, product, about, contact and landing pages and calls to action, in a defined brand voice and plain language, accessible to screen-reader and low-literacy users, aligned with search intent without keyword stuffing, and careful with legal and advertising claims. Use when the user asks to "write my website copy", "rewrite the homepage", "landing page copy", "about us page", "service page text", "make our site sound better", "UX writing", "microcopy", "headline and CTA", or "copy for a new website".
license: MIT
metadata:
  author: Fruit Labs
  domain: seo-and-content
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Website copywriting

Delivers ready-to-paste copy for every page in scope: a one-page message hierarchy, then per-page copy in the order it appears on screen (title tag, meta description, H1, sections, CTAs, microcopy, alt text). The copy meets plain-language practice (ISO 24495-1 principles: readers find, understand and use what they need), WCAG 2.2 text requirements (descriptive headings, link purpose, page language, error messages), Google's people-first content guidance, and flags every claim that needs evidence or legal review.

## Intake
1. **Audience and their job**: who lands on the site and what are they trying to get done? Default: **infer from the business type; write one primary persona and their top 3 questions, then confirm**.
2. **Offer and proof**: what you sell, the main outcome, and the evidence you can show (numbers, reviews, case studies, certifications). Default: **use only proof the user supplies; mark gaps as `[PROOF NEEDED]`**.
3. **Pages in scope and sitemap**: Default: **Home, one service/product template, About, Contact, plus one landing page**.
4. **Voice**: three adjectives and one "we are not" line, or a site you like. Default: **clear, warm, confident; not salesy or jargon-heavy**.
5. **Primary action per page**: call, book, buy, sign up. Default: **one primary CTA per page, one secondary**.
6. **Search focus**: target topic/query per page if known. Default: **derive one primary topic per page from the offer; confirm with Search Console data if available**.
7. **Regulated sector or market?** (health, finance, legal, children, claims about environment). Default: **assume not; if yes, add the legal review step**.

## Output levels
- **quick**: message hierarchy + home page hero (H1, subhead, CTA) + 3 alternatives for each.
- **standard** (default): message hierarchy + full copy for pages in scope, with title tags and meta descriptions, microcopy for forms and errors.
- **detailed**: standard plus voice guide (do/don't table, word list), FAQ blocks from real customer questions, alt text, and a claims register.
- **expert**: detailed plus content model per template (fields, character limits), copy for states (empty, error, success, loading), A/B test variants with hypotheses, and localisation notes.
- Audience: **beginner** gets copy plus a short "why this works" per section; **pro** gets copy and rationale only where non-obvious; **client-ready** gets a clean copy deck (page, section, copy, notes) with tracked open questions.

## Workflow
1. **Research (30–60 min of evidence, not vibes).** Read the current site, competitors' pages for the same queries, customer reviews, support emails or sales call notes if given. Pull the exact words customers use; they beat invented phrasing. If Search Console is available, list the queries each page already gets.
2. **Message hierarchy** (`references/message-hierarchy.md`): one-line value proposition, 3 supporting pillars with proof each, objections and answers, CTA. Get this approved before page copy; it prevents rewrites.
3. **Page plans**: for each page, the reader's question on arrival, the one action, the section order. Use the structures in `references/page-structures.md`.
4. **Write the first draft fast, in reading order**: H1 says what it is and for whom; subhead says the outcome; sections answer questions in the order a buyer asks them (what, for me?, how, proof, cost/effort, risk, next step).
5. **Plain-language pass** (`references/voice-and-plain-language.md`): short sentences (average 15–20 words), active voice, everyday words, one idea per paragraph, front-load the key word in headings and links, define unavoidable terms.
6. **Accessibility pass**: headings describe their section (WCAG 2.4.6); link text makes sense out of context (2.4.4) — no "click here"; buttons say the action ("Book a call", not "Submit"); form labels and error messages say what went wrong and how to fix it (3.3.1, 3.3.3); alt text describes purpose, empty alt for decoration; no meaning carried only by colour or emoji.
7. **SEO alignment without stuffing**: one primary topic per page; put it naturally in the title tag, H1 or first heading, and early copy; cover the related sub-questions searchers have; unique title (~50–60 chars heuristic) and meta description per page; descriptive internal links. Never repeat keywords for density, hide text, or create near-duplicate city pages — those are spam-policy violations.
8. **Claims pass**: list every factual, comparative, superlative, health, environmental, price-related or testimonial claim in a claims register with its evidence. Anything without evidence is rewritten or flagged. Regulated sectors: route to legal/compliance review before publishing.
9. **Edit by reading aloud and cutting 20%.** Remove throat-clearing ("Welcome to our website"), "we" openings, stacked adjectives, and duplicate sentences across pages.
10. **Deliver the copy deck** (`copy-deck.md` or table): page → section → copy → notes/character limits → open questions.

## Quality bar
- [ ] Message hierarchy approved before page copy; every page maps to it.
- [ ] Each page has exactly one primary CTA and a clear H1 stating what and for whom.
- [ ] Plain language: average sentence ≤ 20 words; jargon defined or removed; active voice dominant (ISO 24495-1 principles; Federal Plain Language Guidelines).
- [ ] Headings and link text are descriptive out of context (WCAG 2.2 SC 2.4.6, 2.4.4).
- [ ] Button labels name the action; form errors say what failed and how to fix it (WCAG 2.2 SC 3.3.1, 3.3.3).
- [ ] Alt text written for informative images; decorative images marked empty (WCAG 2.2 SC 1.1.1).
- [ ] Unique title tag and meta description per page; primary topic in title and H1; no keyword stuffing (Google spam policies).
- [ ] Claims register complete: every claim has evidence or is flagged; testimonials are real and attributable with permission; no fake reviews (FTC/ASA-type rules).
- [ ] Regulated-sector copy marked for professional legal/compliance review.
- [ ] Copy consistent across pages: same names for the same things, one spelling convention.

## Common mistakes
- **Starting with "We are a leading provider of…".** Readers care about their problem, not your self-description. Fix: H1 = outcome or offer for a named audience.
- **Writing page copy before the message is agreed.** Every stakeholder rewrites the hero. Fix: hierarchy sign-off first.
- **Clever headlines that don't say what it is.** Puns fail scanning readers, screen-reader heading lists and search snippets. Fix: clear first, clever second (in the subhead if at all).
- **Superlatives without proof** ("best", "No. 1", "guaranteed", "clinically proven"). Fix: replace with specific, provable facts or flag for legal review.
- **Keyword-shaped sentences** ("Our plumber London services for plumbing in London"). Fix: write for the reader; cover the topic's sub-questions instead.
- **Same copy across location or service pages with one word swapped.** Thin, doorway-like pages. Fix: fewer, genuinely different pages with local proof.
- **Vague CTAs** ("Learn more", "Submit"). Fix: verb + object + benefit if space ("Get my quote").
- **Ignoring microcopy.** Forms, errors and empty states drive conversions and support tickets. Fix: write them as part of scope.
- **Hard-coded character fits in English only.** Translations expand. Fix: note limits and leave room (see `translation-localisation-workflow`).

## Verify before done
1. Read every page aloud; fix anything you stumble on.
2. Run a readability check (any tool: Hemingway-style or a script counting average sentence length) and show the average sentence length per page.
3. List all headings and all link/button texts per page on their own; each must make sense out of context.
4. Show the claims register with evidence status; zero unflagged unsupported claims.
5. Check title/meta lengths and uniqueness (`scripts/onpage_check.py` from `web-seo-audit` once the copy is in HTML).
6. Proofread against intake: audience, voice adjectives, pages in scope, CTA per page.

## Handover
- `message-hierarchy.md` (approved).
- `copy-deck.md`: page, section, copy, notes, limits, open questions.
- `voice-guide.md` (detailed and above).
- `claims-register.csv`: claim, page, evidence, status (ok / needs proof / legal review).
- Note to the client: publish only after legal review where flagged; who owns updating proof and testimonials.

## Examples
1. "Rewrite the homepage for our accounting firm; it's full of jargon." → Message hierarchy, new hero options, section-by-section copy in plain language, title/meta, claims flagged for professional review.
2. "Write copy for a landing page for our new booking app, target small salons." → Persona and questions, landing structure (hero, problem, how it works, proof, objections, CTA), microcopy for sign-up form and errors.
3. "We're launching a 6-page website for a physiotherapy clinic. Write it all." → Full copy deck with health-claim caution, accessibility pass, voice guide, claims register marked for review.
4. "Give me 5 headline and CTA options for our services page." → Options with the angle each takes and when to test it.

## References
- `references/message-hierarchy.md`: template and worked structure; read at step 2.
- `references/page-structures.md`: section order for home, service, product, about, contact, landing, FAQ; read at step 3.
- `references/voice-and-plain-language.md`: voice guide template, plain-language rules, accessibility of copy, claims caution; read at steps 5–8.
- `references/sources.md`: standards and guidance with URLs.
