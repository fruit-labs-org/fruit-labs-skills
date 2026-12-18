# PCI DSS v4.0.1 scope: picking the smallest SAQ

This is structure, not compliance advice. The acquirer (or the payment brands) decides which SAQ applies. Confirm with them, and with a QSA for anything non-standard.

## Decision guide (e-commerce, card-not-present)

| Integration | Who serves the card fields | Typical SAQ | Notes |
|---|---|---|---|
| Redirect to the gateway's hosted page (Stripe Checkout redirect, Razorpay hosted, PayPal, ToyyibPay bill page) | Gateway | **SAQ A** | The SAQ A script criterion does **not** apply to pure redirects (PCI SSC FAQ 1588) |
| Payment link sent by email/chat, fully outsourced | Gateway | **SAQ A** | Script criterion does not apply |
| Gateway iframe or embedded form on your page (e.g. hosted fields in iframes) | Gateway (inside iframe) | **SAQ A**, *if* you meet the script criterion | You must confirm the site "is not susceptible to attacks from scripts that could affect the merchant's e-commerce system(s)" |
| Your page builds or controls the card form (direct post, JS-generated card fields you host) | You | **SAQ A-EP** | Many more requirements, including 6.4.3 and 11.6.1 |
| Card data passes through or is stored on your servers or APIs | You | **SAQ D** | Avoid. Hundreds of controls |

## The 2025 SAQ A change (in force since 2025-04-01)
- SAQ A for v4.0.1 replaced the 6.4.3 / 11.6.1 requirements with an eligibility criterion: the merchant confirms the site is not susceptible to script attacks that could affect its e-commerce systems.
- For embedded (iframe) payment forms, there are two ways to meet it:
  1. Use techniques such as those in Requirements **6.4.3** (inventory, authorise and integrity-check every script on the payment page) and **11.6.1** (detect unauthorised changes to payment-page HTTP headers and content). You or a third party can deploy them.
  2. Get written confirmation from a PCI DSS-compliant TPSP or processor that its embedded solution, when implemented as instructed, protects the page from script attacks.
- **Practical evidence folder:**
  - script inventory of the checkout page with business justification
  - CSP header (restrictive `script-src`, `frame-src` limited to the gateway's documented origins)
  - Subresource Integrity where the vendor supports it
  - change-detection alerts
  - the TPSP's attestation (AOC) and its implementation guide version

## Never store
- Full PAN, CVV/CVC, track data or PIN, in any DB, log, analytics tool, error tracker, chat transcript or support ticket.
- Safe to store (as returned by gateways): card brand, last 4, expiry, and gateway tokens and IDs.

## Other baseline controls regardless of SAQ
- TLS 1.2+ on all pages and APIs.
- MFA on gateway dashboards. Least-privilege restricted API keys where the gateway supports them.
- Rotate keys and webhook secrets on staff changes or suspected leaks.
- Keep keys in env vars or a secret manager, never in the frontend or repo.

## Regional notes
- India (RBI) card-on-file tokenisation and recurring-mandate rules, and Malaysia (BNM) rules, affect stored cards and subscriptions. They were **not verified for this skill**, so check the gateway's current docs and get professional review before building saved-card or recurring flows.
