---
name: web-ecommerce-store
description: Plans and builds an online store with product catalogue, cart, secure checkout and payments, order management, tax and shipping, deciding first between a hosted platform (Shopify, WooCommerce) and a custom Next.js + Stripe build. Use when the user asks for an e-commerce site, online shop, web store, "sell products online", cart and checkout, Stripe payments, Shopify store or headless Shopify, order emails, inventory, or to add payments to a site. Covers PCI DSS v4.0.1 SAQ A scope, Stripe Checkout, signed idempotent webhooks, order states, refunds, tax, consumer-law pages, accessibility (EAA/WCAG 2.2 AA), Core Web Vitals and launch tests.
license: MIT
metadata:
  author: Fruit Labs
  domain: web-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# E-commerce store (catalogue, cart, payments, orders)

You get a store where customers find products, add them to a cart, pay through a PCI-compliant hosted payment page, and receive a confirmed order exactly once, while the owner manages products, stock, orders and refunds. Card data never touches your servers (PCI DSS v4.0.1 SAQ A scope), webhooks are signature-verified and idempotent, product and checkout pages meet WCAG 2.2 AA (required in the EU under the European Accessibility Act for most consumer shops) and Core Web Vitals "good".

## Intake

1. **Platform or custom?** Default: hosted platform (Shopify) unless the decision guide in `references/platform-decision.md` says custom. Most stores under a few hundred SKUs with standard flows should not be custom-built.
2. **Catalogue shape:** number of products, variants (size/colour), digital or physical, subscriptions? Default: physical, ≤ 200 products, variants yes, no subscriptions.
3. **Markets and currencies:** where do you sell and ship? Default: one country, one currency, prices tax-inclusive or exclusive per local norm.
4. **Payments:** Default: Stripe Checkout (hosted) with cards + wallets + the local methods Stripe enables per country.
5. **Tax and shipping:** Default: Stripe Tax (or platform tax) for calculation, flat-rate + free-over-threshold shipping. The owner's accountant confirms tax registration and rules.
6. **Order handling:** who fulfils, how are they notified, returns policy? Default: email to the owner + admin order list, statuses below, manual fulfilment.
7. **Existing systems:** ERP, inventory, accounting, marketplaces? Default: none; CSV export of orders.

## Output levels

| Level | Produces |
|---|---|
| `quick` | Hosted platform store set up: theme, products import, payments, shipping, tax, legal pages, test order |
| `standard` (default) | Platform or custom per decision guide; custom = Next.js 16 catalogue + cart + Stripe Checkout + webhook-driven orders + admin order list + emails |
| `detailed` | Standard + inventory reservations, discounts, refunds/returns flow, order export, analytics e-commerce events with consent |
| `expert` | Detailed + multi-currency/market, subscriptions, ERP/accounting sync, load test, fraud rules, runbooks |

Audience switch: `beginner`, `pro`, `client-ready` (owner manual for orders/refunds, launch report).

## Workflow

1. **Project memory.** `AGENTS.md` (stack, payment provider, webhook endpoint, env var names, host/account), `MEMORY.md` (state, decisions with reasons), `CLAUDE.md` = `@AGENTS.md`.
2. **Decide platform vs custom** (`references/platform-decision.md`). Record why in `MEMORY.md`. If Shopify: theme customisation or headless (Hydrogen / Storefront API) only when the theme route can't meet a real requirement.
3. **Data model (custom).** `products`, `variants` (SKU, price in minor units as integer, currency, stock), `carts`/`cart_items` (or client cart + server re-pricing), `orders` (status, totals, Stripe IDs), `order_items` (snapshot of name/price at purchase), `processed_events` (Stripe event IDs, unique). Postgres as a standalone database resource (Coolify) or managed Postgres. See `references/payments-and-orders.md`.
4. **Catalogue.** Server-rendered/cached product listing and detail pages; filters as URL params; `Product` JSON-LD with `offers` (price, currency, availability); image gallery with real dimensions; mobile-first (most traffic is mobile).
5. **Cart.** Never trust client prices: on checkout, rebuild line items on the server from variant IDs and DB prices. Validate stock. Show a spinner on "Add to cart" and "Checkout" while requests run; announce cart updates via `aria-live`.
6. **Checkout (Stripe Checkout, hosted).** Server creates a Checkout Session (`mode: 'payment'`, `line_items` from DB, `automatic_tax: {enabled: true}` if using Stripe Tax, `shipping_address_collection`, `shipping_options`, `client_reference_id`/`metadata.order_id`), using an `Idempotency-Key` header derived from the pending order ID. Redirect to `session.url`. Keep scripts on your site minimal so you can attest the SAQ A script criterion.
7. **Webhooks = source of truth.** Endpoint verifies `Stripe-Signature` with the raw body (`stripe.webhooks.constructEvent(rawBody, sig, STRIPE_WEBHOOK_SECRET)`), then inserts `event.id` into `processed_events` (unique); on conflict → return 200 and stop. Handle `checkout.session.completed` (fulfil if `payment_status === 'paid'`), `checkout.session.async_payment_succeeded` / `_failed` for delayed methods, `charge.refunded`. Return 2xx quickly; do slow work (emails, ERP) in a job. Never fulfil from the success-page redirect alone.
8. **Orders and admin.** States: `pending → paid → fulfilled → (partially_)refunded / cancelled`. Admin list with filters, order detail, mark fulfilled + tracking number, refund through Stripe API (idempotent). Admin behind auth with roles (OWASP A01).
9. **Emails.** Order confirmation to customer (itemised, tax, shipping, address, returns info), new-order notice to owner, shipping notification. Authenticated sending domain (SPF, DKIM, DMARC).
10. **Legal and policy pages** (structure only; the owner's lawyer approves text): terms of sale, privacy, returns/refunds and withdrawal rights where applicable, shipping, imprint/company details, cookie/consent. Show total price incl. taxes and shipping before payment.
11. **Analytics.** E-commerce events (`view_item`, `add_to_cart`, `begin_checkout`, `purchase`) — `purchase` fired from the server-confirmed order page or server-side, de-duplicated by order ID; respect consent (Consent Mode v2 for Google in EEA/UK).
12. **Test in Stripe test mode** with the Stripe CLI: `stripe listen --forward-to localhost:3000/api/stripe/webhook`, then `stripe trigger checkout.session.completed`, plus test cards (success, decline, 3DS required). Replay the same event twice → one order.
13. **Localhost demo** of browse → cart → pay (test mode) → order in admin → emails. **Deploy only after approval.** Switch to live keys only after a live low-value test purchase plan is agreed. Cloudflare: `npx wrangler whoami` first. SSL on every domain; register the live webhook endpoint (HTTPS) and set the live signing secret.
14. **Report** as bullets: what, where (store URL, admin URL, environment, payment mode live/test), version/commit, what's left. Update `MEMORY.md`.

## Quality bar

- [ ] No card data touches our servers or our page DOM (Stripe-hosted Checkout or Stripe Elements iframes); SAQ A eligibility reviewed with the merchant, including the "site not susceptible to script attacks" criterion (CSP, minimal third-party scripts, SRI where possible)
- [ ] Prices computed server-side from the DB; tampered client prices have no effect (tested)
- [ ] Webhook signature verified on raw body; invalid signature → 400 (tested)
- [ ] Duplicate webhook delivery creates exactly one order and one email (tested by replay)
- [ ] Checkout Session creation and refunds use idempotency keys
- [ ] Order totals = Stripe amounts (minor units, integers; no floats)
- [ ] Stock cannot go negative under two concurrent purchases of the last item (row lock or conditional update)
- [ ] Total price incl. tax and shipping visible before payment; confirmation email itemised
- [ ] WCAG 2.2 AA on listing, product, cart, checkout entry and account pages: labels, errors, focus, target size ≥ 24 px, no drag-only interactions (2.5.7), no cognitive-test login (3.3.8)
- [ ] CWV good on product and listing pages (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at p75)
- [ ] `Product` JSON-LD valid in Rich Results Test
- [ ] Admin: auth + roles, rate-limited login, HTTPS; secrets only in env vars (`STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`)
- [ ] HTTPS on store, admin and webhook domains

## Common mistakes

| Failure | Why | Fix |
|---|---|---|
| Orders created twice, customers emailed twice | Stripe retries / duplicate deliveries; check-then-insert race | Unique `processed_events.event_id` insert inside the same transaction as order update |
| Order marked paid by visiting `/success?session_id=…` | Success page used as fulfilment trigger | Fulfil only from verified webhook; success page just reads status |
| Webhook signature always fails | Body parsed as JSON before verification | Use the raw body (`await req.text()` in a Route Handler) |
| Price tampering | Line items from client payload | Rebuild from variant IDs + DB prices on the server |
| Rounding errors in totals | Floats for money | Integer minor units end to end |
| Overselling the last item | No locking | `UPDATE variants SET stock = stock - $1 WHERE id = $2 AND stock >= $1` and check affected rows |
| Custom-built store the owner can't run | Custom chosen for a standard shop | Use the decision guide; Shopify for standard retail |
| Lost SAQ A eligibility | Payment form embedded via own JS, or uncontrolled third-party scripts on site | Hosted Checkout/Elements; CSP and script inventory |
| Test keys left in production / live keys in dev | Shared `.env` | Separate env per environment, check key prefix (`sk_live_` vs `sk_test_`) at boot |

## Verify before done

Show output/screenshots for each:
1. Stripe CLI test: `stripe trigger checkout.session.completed` → one order row; run the same event via `stripe events resend <evt_id>` → still one order.
2. `curl -X POST <webhook-url> -d '{}'` without signature → 400.
3. Tampered cart request (price changed in devtools) → Checkout shows the DB price.
4. Test cards: success, decline, 3DS → correct order states and UI messages.
5. Concurrency: two parallel checkouts for the last unit → one succeeds, the other gets "out of stock" or is refunded/cancelled per policy.
6. Lighthouse mobile + `npx @axe-core/cli` on listing, product, cart → scores and 0 violations; keyboard-only purchase to the Stripe redirect.
7. Rich Results Test for one product URL.
8. Emails received with SPF/DKIM/DMARC pass.
9. Post-deploy: live webhook endpoint shows successful deliveries in the Stripe Dashboard; HTTPS valid on all domains.

## Handover

- Repo with `AGENTS.md`, `MEMORY.md`, `CLAUDE.md`, `README.md`; `docs/orders-runbook.md` (fulfil, refund, failed payment, webhook backlog)
- Owner manual: add product, manage stock, process order, refund, export orders
- Env var names: `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`, `NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY`, `DATABASE_URL`, `EMAIL_API_KEY`
- Stripe account owned by the merchant (we are invited as developer, removed at handover if agreed)
- Policy-page drafts flagged "needs legal review"; PCI SAQ is completed by the merchant
- Deploy report bullets: what, where, version, payment mode, what's left

## Examples

1. "Set up an online shop for my handmade candles, about 40 products, ship nationally." → Quick level on Shopify per decision guide: products, variants, shipping zones, tax settings, policies, test order, launch checklist.
2. "Add Stripe checkout to our Next.js site for 3 digital products." → Custom: Checkout Session, webhook-driven fulfilment with download links, idempotency, test-mode proof.
3. "Build a custom store with a configurator and B2B price lists." → Custom Next.js + Postgres + Stripe; server-side pricing per customer group, admin orders, runbook.
4. "Our store sends duplicate order emails sometimes, fix it." → Diagnose webhook handling; add processed-events table, raw-body verification, async email job; replay test.

## References

- `references/platform-decision.md` — Shopify vs WooCommerce vs custom, with criteria. Read at step 2.
- `references/payments-and-orders.md` — schema, Checkout Session and webhook code, order state machine, refunds, stock locking. Read at steps 3–8.
- `references/compliance-checklist.md` — PCI DSS SAQ A, EAA/WCAG, consumer-law page structure, tax/shipping notes. Read at steps 6, 10 and before launch.
- `references/sources.md` — URLs this skill relies on.
