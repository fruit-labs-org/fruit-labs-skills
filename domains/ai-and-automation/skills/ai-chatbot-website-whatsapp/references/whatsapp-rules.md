# WhatsApp Business Platform rules (checked 2026-12-18)

Meta changes these often. Re-read the official pages in `sources.md` before each project, and record the check date in the handover.

## 1. Who may use it: the AI-provider clause
- The source is the **Meta Terms for WhatsApp Business Platform, section 4.7 "AI Providers"** (page last modified 2026-09-23). Providers and developers of AI/ML technologies "are strictly prohibited from accessing or using the WhatsApp Business Platform, whether directly or indirectly" when such technologies are the primary functionality offered.
- The exception covers an AI provider acting as a business's Solution Provider. In that case platform data must not be used to develop or improve AI models, except to fine-tune a model for that business's exclusive use.
- **Timeline (secondary reporting, not on Meta's page):** it applied to new Business API users from 2025-10-15 and to all users from 2026-01-15. General-purpose assistants (open-ended "ask me anything" bots) were withdrawn from WhatsApp around then.
- **What this means in practice:**
  - A bot that answers *this business's* customers about *this business* (support, orders, bookings, FAQs, sales) is the intended use.
  - A number whose product *is* an AI assistant is not.
  - If in doubt, escalate to the client's legal reviewer and the Meta Business Partner.

## 2. Messaging windows
- **Customer service window (CSW):** 24 hours from the user's last message or call, and each user message resets it. Non-template ("free-form") messages can be sent **only** while it is open. Outside it, send approved templates only.
- **Free entry point (FEP) window:** opens when a user messages from a Click to WhatsApp ad (Android or iOS) and the business replies within the CSW. It can stay open up to 7 days, and messages in it are not charged, except Meta Business Agent messages.

## 3. Message categories and pricing model (no rates here)
- **Billing:** per message, charged only on delivery, since 2025-07-01. Conversation-based pricing is deprecated. Rates vary by category and recipient country code, and volume tiers apply to utility and authentication.
- **Template categories:**
  - **Marketing:** anything promotional, mixed or unclear.
  - **Utility:** non-promotional, tied to the user's own transaction or account, or essential safety.
  - **Authentication:** one-time passcodes only, from a library template with an OTP button.
- **Non-template categories:** Service (free-form replies in the CSW) and Meta Business Agent (messages powered by Meta's own agent platform, which became its own category on 2026-07-01).
- **2026 changes (Meta pricing pages):**
  - 2026-08-01: Meta Business Agent messages charged per token.
  - 2026-10-01: service messages charged per message beyond a free tier of 1,000 per phone number per month. Utility messages sent inside an open CSW became charged too (they were free from 2025-07-01).
  - A payment method was required by 2026-09-30, or service messages stop being delivered.
  - Eligible government and non-profit service messages stay free through 2027-12-31.
  - Regional billing currency migrations: India must move to INR by 2026-12-31, and Brazil to BRL by 2027-06-30. Check whether your account is affected.
  - Meta changes prices only on 1 Jan, 1 Apr, 1 Jul and 1 Oct.
- **Design implication:** every outbound message now has a cost driver. Keep replies concise, merge multi-message answers into one, and don't send "Anything else?" pings.

## 4. Template categorisation and enforcement
- At creation, a wrong category is rejected (`INCORRECT_CATEGORY`). Since 2025-04-09, a utility template judged to be marketing is approved *as marketing*.
- Approved utility templates that look like marketing get moved to marketing, usually with one day's notice. Repeat misuse brings escalating penalties: warning, then rate limiting of utility sends (error `131064`), then all utility templates moved to marketing, lasting 7–30+ days. Penalties can apply across the whole business portfolio.
- Category reviews can be requested within 60 days, through WhatsApp Manager.
- **Utility checklist:**
  - [ ] no offer, discount or upsell
  - [ ] references the user's specific order, booking or account
  - [ ] would make sense even if the user never buys again

## 5. Opt-in, opt-out and escalation (Business Messaging Policy)
- Only message people who gave you their number **and** opted in to receive messages from you. Best practice is a separate opt-in per category (e.g. order updates vs offers).
- Respect all requests, on or off WhatsApp, to block, stop or opt out.
- Automated service is allowed, but you "must also have available prompt, clear, and direct escalation paths". Examples: human transfer in chat, phone, email, web form or store visit.
- Some goods and services are banned and some verticals are restricted by country (policy sections 4–6). Check the client's vertical first.
- **Opt-in record to store:**
  - user ID
  - timestamp
  - channel (web form, in chat, in store)
  - exact wording shown
  - categories consented to
  - withdrawal timestamp

## 6. Webhooks
- **Verification (GET):** Meta sends `hub.mode=subscribe`, `hub.challenge` and `hub.verify_token`. If the token matches your stored value, respond `200` with the `hub.challenge` value. Otherwise respond 4xx.
- **Payload signature (POST):** the `X-Hub-Signature-256: sha256=<hex>` header is an HMAC-SHA256 of the POST body with your **app secret** as the key. Compare in constant time against the raw bytes. Any re-serialisation breaks it.
- **Delivery:**
  - Non-200 responses are retried with decreasing frequency for up to 7 days, so duplicates happen. Dedupe on the message `id` (`wamid...`) and on status IDs.
  - Batches can hold up to 1,000 updates, but batching isn't guaranteed.
- **Transport:**
  - You need a valid TLS certificate; self-signed certificates are not supported.
  - mTLS is available. Meta prefers it over IP allow-listing because its IPs change.
- **Pattern:** verify → persist raw event → 200 → worker processes it idempotently → send reply via Graph API.

## 7. Ban and quality risks
- WhatsApp's consumer Terms forbid accessing the service "through automated or other means" outside what's permitted, bulk messaging and auto-messaging, and reverse engineering or modifying the service. Unofficial libraries that drive WhatsApp Web or modified clients fall here, and numbers using them get banned.
- Quality rating drops when users block or report you. The usual causes are unexpected marketing, too many messages, and irrelevant templates.
- Use one number per business purpose, and keep test numbers separate from production.

## 8. Website widget notes (no platform rules, your rules)
- Show a short notice that this is an automated assistant, what it can do, how to reach a person, and a privacy notice link.
- Rate-limit per IP/session. Set a token budget per conversation (OWASP LLM10 Unbounded Consumption).
