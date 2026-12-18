# Landing page anatomy

## Hero (above the fold)
Must answer in ~5 seconds: what is it, who is it for, why care, what to do.
- **Headline** (≤ 10 words): outcome + category. Formulas:
  - "<Outcome> without <pain>": "Payroll without the spreadsheets"
  - "<Do X> in <time>": "Book a phone repair in 2 minutes"
  - "The <category> for <audience>": "The CRM for solo consultants"
- **Subhead** (1–2 lines): who it's for and how it works, concrete.
- **Primary CTA**: verb + outcome ("Get my free quote"). Add a risk reducer under it: "No card needed · Cancel anytime".
- **Visual**: the product doing the job (real screenshot or short muted looping video with poster), not abstract stock.
- **Proof near the CTA**: logo strip, rating with source, or one metric.

Visual direction that reviews well: simple, elegant, calm. One idea per frame. Generous whitespace, thin/light display weights, few colours. A right-aligned thin title balances a left-weighted visual; body copy stays left-aligned.

## Sections after the hero
| Section | Job | Rule |
|---|---|---|
| Proof strip | Borrow trust fast | Only logos/quotes you have permission to use |
| Problem → outcome | Show you understand | Use customer words from research/reviews |
| How it works | Reduce perceived effort | 3 steps, each with a visual |
| Benefits | Answer "what's in it for me" | Benefit headline + feature detail + screenshot |
| Testimonials / case numbers | Specific proof | Name, role, company (with permission), specific result |
| Objections / FAQ | Remove blockers | Price, time, data/security, cancellation, support |
| Pricing / what's included | Set expectations | Clear, no surprises at checkout |
| Final CTA | Catch the convinced | Same CTA as hero, restate the promise |

## Social proof hierarchy (strongest first)
1. Specific results from named customers ("Cut reporting from 6 h to 40 min").
2. Ratings with count and source ("4.8 from 1,240 reviews on <platform>").
3. Recognisable customer logos (permission required).
4. Usage numbers ("12,000 teams"), only if true and current.
5. Press mentions.
Never invent testimonials, counts or "X people viewing now". Fake urgency and fake proof violate consumer-protection rules in many jurisdictions and destroy trust when spotted.

## CTA rules
- One primary style per page; secondary is a text link or outline.
- Contrast: button background vs page ≥ 3:1, label vs button ≥ 4.5:1.
- Size: ≥ 44 px tall on touch; full-width on mobile is fine.
- Repeat at natural decision points (after benefits, end), not every section.
- Sticky mobile CTA only if it never covers focused content or the consent banner.

## Form rules
- Every field costs conversions; ask only what the next step needs. Enrich later.
- Single column; labels above fields (not placeholder-as-label).
- `type="email"`, `autocomplete="email"`, `autocomplete="organization"`, `inputmode` for numbers.
- Validate on blur/submit, not on every keystroke; message says how to fix it.
- Don't block paste; no cognitive puzzles (WCAG 3.3.8). Use invisible/behavioural bot protection with an accessible fallback.
- Privacy line under the button linking the privacy policy; explicit opt-in for marketing where the law requires it.
- Success state: confirm, set expectation ("We'll email you within 1 business day"), offer next step.

## Message match
Ad says "Free 30-day trial" → headline says "Free 30-day trial". Build one page per major intent instead of one page for everyone.

## Previews
- Real copy and real brand font from the first client preview; clients can't judge a layout with placeholder text, and real headlines change line breaks.
- Preview on localhost with screenshots at mobile and desktop widths; deploy only after approval.
