# WhatsApp Business Platform: rules that shape the design

Policy changes often. Re-read the Business Messaging Policy, Business Solution Terms and the pricing page before launch. This is a checklist, not legal advice.

## Conversation rules
- **Customer service window (CSW):** 24 h, opened and renewed by every user message (or call). Inside it you may send non-template messages.
- **Outside the window:** only approved message templates.
- **Free entry point (FEP) window:** when a user messages from a Click-to-WhatsApp ad on the Android/iOS app and the business replies within the CSW, a window of up to 7 days opens from that reply; marketing, utility, authentication and service messages in it are free (Meta Business Agent messages are still charged).

## Template categories
| Category | Use | Notes |
|---|---|---|
| Marketing | Promotions, offers, re-engagement, newsletters | Always charged per delivered message; users can mute/stop; frequency caps may apply per user |
| Utility | Updates about a transaction the user started (order, booking, account) | Must be non-promotional and tied to a user action |
| Authentication | One-time passcodes | Fixed formats; copy-code/one-tap buttons; OTP expiry |
Meta reviews categories and can recategorise; misclassifying harms the account.

## Pricing model (no rates here)
- Per **delivered** message since 1 Jul 2025 (conversation-based billing ended). Rate depends on category and the recipient's country code.
- Volume tiers lower utility and authentication rates as monthly volume grows.
- **2026 changes:** Meta Business Agent category (billed per token) added 1 Jul 2026; from **1 Oct 2026**, service messages and utility templates sent inside an open CSW became billable again, with **1,000 free service messages per phone number per month**. Businesses without a payment method may have service messages stop after the free tier.
- Prices change only on the first day of a quarter, with notice. Keep a cost model per category.

## Opt-in
- Get opt-in before business-initiated messages: state the business name and that messages come on WhatsApp; record timestamp, source (form, checkout checkbox, keyword), and the scope.
- Honour opt-out ("STOP"/button) immediately and across systems.
- Don't message people who only gave a phone number for another purpose.

## Quality and limits
- Quality rating (green/yellow/red) from user blocks/reports and feedback. Low quality pauses templates and blocks limit upgrades.
- Messaging limits cap business-initiated unique users per 24 h and grow with good quality and verification (check the current tier table).

## AI providers (in force for all users from 15 Jan 2026)
- Providers of LLMs, generative-AI platforms or general-purpose AI assistants may not use the Business Solution as the primary product channel when that AI is the main functionality offered.
- Allowed: AI used in service of the business's own customer support, sales, bookings, notifications.
- Design checks: the bot's scope is the business's products/services; off-topic requests get a polite refusal; there is a human path.
- Meta has discretion over what counts as general-purpose; when in doubt, narrow the scope and document it.

## Banned approaches
- Unofficial clients (WhatsApp Web automation, reverse-engineered libraries) — violate the WhatsApp Terms; numbers are banned.
- Bulk sending from personal numbers; bought lists; contact scraping.
