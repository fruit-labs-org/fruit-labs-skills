# Analytics and experiments

## Tracking plan (keep it in the repo)
| Event | Trigger | Parameters | Notes |
|---|---|---|---|
| `page_view` | Load | `page_variant`, `utm_*` (auto) | Variant ID for tests |
| `cta_click` | Primary CTA click | `location` (hero/benefits/final), `label` | |
| `form_start` | First focus in form | `form_id` | Once per session |
| `form_error` | Validation error shown | `form_id`, `field`, `error_type` | Never send field values |
| `form_submit` | Submit pressed | `form_id` | |
| `generate_lead` / `sign_up` | Server confirms success | `method` | GA4 recommended event names; fire on confirmed success, not click |
| `faq_open` | FAQ item expanded | `question_id` | Shows objections |
| `scroll_depth` | 50%/90% | `percent` | Optional |

Rules:
- Name events `object_action` in snake_case; document every parameter.
- No personal data (emails, names, phone numbers) in events or URLs.
- Consent: where required (e.g. EU/UK), load non-essential analytics only after consent, or use a cookieless, privacy-first tool; get legal review of the banner and policy.
- Verify each event in the tool's debug/real-time view before launch.

## Funnel
Visit → CTA click → form start → form submit → confirmed lead. Find the largest relative drop; that's where to work first.

## When to A/B test
- You need enough conversions. Rough per-variant sample size for 80% power, 5% two-sided significance (Lehr's rule):
  `n ≈ 16 × p × (1 − p) / δ²` where p = baseline conversion rate and δ = absolute difference you want to detect.
  Example: p = 3%, detect +1 point (3% → 4%): n ≈ 16 × 0.03 × 0.97 / 0.0001 ≈ 4,656 visitors per variant.
- Not enough traffic? Use 5-second tests, preference tests, moderated usability tests and sequential before/after with care.

## Test hygiene
- One hypothesis per test: "Because <evidence>, changing <X> for <audience> will increase <metric>."
- Pick the primary metric before starting (confirmed leads, not clicks).
- Fix sample size and duration up front; run whole weeks (weekday/weekend mix), usually ≥ 2 weeks.
- Don't peek-and-stop when it looks significant. If you need early stopping, use a sequential method your tool supports.
- Check sample ratio mismatch (50/50 split that comes out 46/54 = broken assignment).
- Avoid flicker: server-side or edge assignment beats client-side swaps that cause CLS.
- Log every test: hypothesis, dates, n, result, decision. Losing tests are learning too.

## What usually moves conversion (test in roughly this order)
1. Message match and headline clarity.
2. Offer/risk reducers (trial, guarantee, no card).
3. Form length and friction.
4. Proof placement near the CTA.
5. Page speed on mobile.
6. Visual polish (rarely the biggest lever alone).
