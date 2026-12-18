# Compliance checklist (structure, not legal advice)

The merchant must confirm obligations with qualified legal, tax and PCI professionals. This list helps prepare.

## PCI DSS v4.0.1 — SAQ A (card-not-present, fully outsourced payment page)

- Use Stripe Checkout (redirect) or Stripe-hosted iframes (Elements / Embedded Checkout): card data never enters our DOM or servers.
- In January 2025 the PCI SSC revised SAQ A: requirements 6.4.3 and 11.6.1 (payment-page script management and tamper detection) were removed from SAQ A and replaced by an eligibility criterion that the merchant confirms their site is not susceptible to attacks from scripts that could affect their e-commerce systems. Those requirements still apply to SAQ A-EP, SAQ D and service providers.
- Practical controls to support that confirmation:
  - Inventory every third-party script on the site; remove what isn't needed.
  - Content-Security-Policy restricting `script-src` to self + named providers; Subresource Integrity on CDN scripts where versions are pinned.
  - Dependencies updated; lockfile committed; no admin/test scripts in production.
- The merchant completes and signs the SAQ; the developer supplies the architecture description.

## Accessibility

- EU: the European Accessibility Act has applied since 28 June 2025 to e-commerce services offered to consumers in the EU (including non-EU sellers). Microenterprises (< 10 staff and ≤ €2 m turnover/balance sheet) providing services are exempt, but advisers recommend not relying on it. The harmonised standard EN 301 549 maps to WCAG (2.1 AA in v3.2.1; newer editions move to 2.2) — build to WCAG 2.2 AA.
- Key flows to audit: search/filter, product variant selection, add to cart, cart quantity changes, checkout entry, account login/registration, order history.
- Publish an accessibility statement where required.

## Consumer-law pages and UI (check per market)

- Company identity and contact details; terms of sale; privacy notice; returns and refunds; right of withdrawal and model withdrawal form where applicable (EU distance selling); shipping times and costs; warranty info.
- Total price including taxes and delivery shown before the customer commits to pay; clear "order with obligation to pay"-style button labels where required (EU).
- No pre-ticked add-ons; no fake urgency or fake reviews.

## Tax

- Stripe Tax (or platform tax) calculates; the merchant must register where required and configure registrations in Stripe. Tax-inclusive vs exclusive display depends on market norms.
- Store tax amounts per order for accounting exports.

## Shipping

- Zones, rates (flat, weight-based, free threshold), delivery estimates, restricted items. Stripe shipping rates work in Checkout `payment` mode.

## Privacy

- Consent for analytics/ads (Consent Mode v2 for Google in EEA/UK); data minimisation in orders; retention period; data subject requests (export/delete customer data, keeping what tax law requires).
