# Platform vs custom

## Default: don't build what a platform already does well

A hosted platform gives checkout, tax, shipping rates, fraud screening, order admin, apps and security updates on day one. A custom build gives control at the cost of owning all of that forever.

## Decision guide

| Signal | Choose |
|---|---|
| Standard retail (products, variants, shipping, discounts), owner runs it themselves | **Shopify** (theme) |
| Already on WordPress, content-heavy, wants a shop section, has a WP-capable maintainer | **WooCommerce** |
| Needs Shopify's back office but a fully custom, very fast front end | **Shopify headless** (Hydrogen or Storefront API + Next.js) — only with a dev team to maintain it |
| Few products (digital goods, tickets, services) inside an existing Next.js app | **Custom: Next.js + Stripe Checkout** |
| Unusual pricing/configurators, B2B price lists, marketplace logic, deep integration with own systems | **Custom** (or a commerce engine such as Medusa/Saleor — evaluate separately) |
| Multi-vendor marketplace with payouts | Custom + Stripe Connect; heavy compliance work — expert level only |

## Questions that decide it

1. Who operates the store daily, and how technical are they?
2. What does checkout need that a platform can't do? (If "nothing", use a platform.)
3. Which integrations are mandatory (ERP, POS, marketplaces, accounting)? Platforms often have them as apps.
4. Who maintains it in 2 years? Custom stores rot without a developer.
5. Performance needs: themes on modern platforms can meet CWV with care; headless only if measured need.

## Trade-offs to state to the client

- **Fees vs ownership:** platforms charge subscription/transaction fees (check current plans — no prices here); custom shifts cost to development and hosting.
- **Lock-in:** platform data is exportable (CSV/API), but themes/apps are not portable.
- **Compliance:** platforms handle most PCI scope; custom with Stripe Checkout keeps you at SAQ A only if your site's scripts are controlled.
- **Accessibility:** a theme isn't automatically WCAG 2.2 AA; audit product, cart and checkout entry anyway.
