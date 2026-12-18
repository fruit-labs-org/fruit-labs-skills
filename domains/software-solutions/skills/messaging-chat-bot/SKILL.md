---
name: messaging-chat-bot
description: Builds chat bots on Telegram, Discord and WhatsApp using only the official APIs (Telegram Bot API, Discord interactions and gateway, WhatsApp Business Platform Cloud API). Covers webhooks and signature checks, slash commands, privileged intents, WhatsApp templates, the 24-hour customer service window, opt-in, per-message pricing categories, Meta's AI-provider policy, rate limits, hosting and handover to a human. Use it when the user asks for a "Telegram bot", "Discord bot", "WhatsApp bot", "WhatsApp Business API", "customer support bot", "order notifications on WhatsApp", or an AI assistant inside a chat app.
license: MIT
metadata:
  author: Fruit Labs
  domain: software-solutions
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Messaging chat bots (Telegram, Discord, WhatsApp)

You get a production bot on the official platform API: verified webhooks, idempotent handlers, rate-limit-aware sending, persistent conversation state, a human hand-off, and the platform's policy boxes ticked (opt-in, templates, intents, data disclosure). The bar: it survives restarts, retries and spikes without double-sending, and nothing in it can get the number, token or app banned.

**Hard rule: official APIs only.** Never use unofficial WhatsApp libraries or WhatsApp Web automation (they violate WhatsApp's terms and get numbers banned), self-bots on Discord user accounts, or scraped Telegram user sessions for bot work.

## Intake

1. **Platforms:** which of Telegram / Discord / WhatsApp, and is one the priority? Default: build the core as a platform-neutral service with one adapter per platform; ship the priority one first.
2. **Job of the bot:** support FAQ, notifications, orders/bookings, community moderation, internal tool, AI assistant? Default: support + notifications. *WhatsApp:* if the request is a general-purpose AI assistant as the product itself, stop — that use is barred on the Business API since 15 Jan 2026; a business-specific support/sales bot that uses AI is allowed.
3. **Who starts conversations?** Users only, or the business too (broadcasts, reminders)? Default: users only. Business-initiated on WhatsApp means approved templates + recorded opt-in.
4. **Data and systems:** CRM, shop, database, ticketing? Default: Postgres for state + one REST integration.
5. **Hosting:** serverless (Cloudflare Workers, Lambda) or a small always-on box? Default: webhook-based on serverless/container; Discord bots needing gateway events (member joins, message reads) need an always-on process.
6. **Languages and hours:** Default: English, 24/7 bot with hand-off to humans in business hours.

## Output levels

- **quick:** one platform, webhook handler, 3–5 commands/intents, in-memory state, local tunnel demo.
- **standard (default):** adapter architecture, DB-backed state, idempotency keys, signature verification, retries with backoff, admin commands, logging, deploy script, policy checklist done.
- **detailed:** standard + multiple platforms, human hand-off inbox, analytics events, message templates/localisation, automated tests with recorded webhook payloads, load test of the send queue.
- **expert:** detailed + LLM layer with retrieval over business docs and guardrails, WhatsApp Flows / Telegram Mini App / Discord components UI, multi-tenant, observability dashboards, cost tracking per message category.
- **Audience:** `beginner` = step-by-step platform setup screenshots list; `pro` = code + config only; `client-ready` = runbook, opt-in wording, template submission pack.

## Workflow

1. **Register the app (official consoles):**
   - Telegram: create the bot with @BotFather → token in `TELEGRAM_BOT_TOKEN`; set commands, description, privacy mode (on by default in groups).
   - Discord: Developer Portal → application → bot token `DISCORD_BOT_TOKEN`, public key `DISCORD_PUBLIC_KEY`; enable only the intents you need; install link with minimal scopes (`applications.commands`, `bot`) and permissions.
   - WhatsApp: Meta Business portfolio → app with WhatsApp product → add and verify a phone number → system-user permanent token `WHATSAPP_TOKEN`, `WHATSAPP_PHONE_NUMBER_ID`, `META_APP_SECRET`. Complete business verification before scaling.
2. **Core design** (platform-neutral): `inbound(event) → normalise → dedupe (event id) → load session → route intent → actions → outbound queue`. Store sessions in DB/Redis keyed by `(platform, chat_id)`. Every outbound message goes through a queue with per-platform rate limits (see `references/platform-matrix.md`).
3. **Webhooks and verification** — respond fast, work async:
   - Telegram: `setWebhook` with `secret_token`; reject requests whose `X-Telegram-Bot-Api-Secret-Token` header differs. Ports 443/80/88/8443. Return 200 quickly; Telegram retries on errors.
   - Discord interactions: verify `X-Signature-Ed25519` + `X-Signature-Timestamp` against the public key (portal rejects the endpoint otherwise); answer PING with PONG; reply within **3 s** or send a deferred response (type 5) then edit/follow up with the interaction token (valid 15 min).
   - WhatsApp: GET verification (`hub.mode`, `hub.verify_token`, echo `hub.challenge`); verify `X-Hub-Signature-256` HMAC-SHA256 of the raw body with the app secret; return 200 within a few seconds; dedupe by message `id` (Meta retries).
4. **Conversation rules per platform:**
   - Telegram: commands `/start`, `/help`, `/settings` expected; inline keyboards for choices; payments for digital goods use Telegram Stars.
   - Discord: prefer slash commands, buttons, select menus and modals; they need **no privileged intent**. Register guild commands for dev (instant), global commands for prod.
   - WhatsApp: free-form replies only inside the **24-hour customer service window** (opened/renewed by each user message). Outside it, only approved **templates** (marketing / utility / authentication). Keep an opt-in record (what, when, how) before any business-initiated message.
5. **AI layer (optional):** ground answers in the business's own content, refuse off-topic requests, log prompts/answers, add a "talk to a human" path, and never send model output that wasn't filtered for PII leakage. On WhatsApp, keep the bot's scope business-specific (see `references/whatsapp-policy.md`).
6. **Human hand-off:** a `handoff` flag in the session pauses automation; agents reply from an inbox (Chatwoot-style or your own); auto-resume after N hours idle.
7. **Test:** unit tests on the router with recorded payloads; signature tests (good/bad/missing); replay the same update twice → one reply; kill the process mid-conversation → resumes.
8. **Deploy:** HTTPS endpoint with a valid certificate; secrets in env vars; health check; structured logs without message bodies at INFO level; alert on webhook 5xx rate and send-queue backlog.

## Quality bar

- [ ] Official API only; tokens in env vars, never in code or logs.
- [ ] Every webhook verified (Telegram secret header, Discord Ed25519, WhatsApp HMAC); unverified → 401.
- [ ] Idempotent: duplicate update/message id produces no duplicate side effect.
- [ ] Sends respect platform rate limits; 429 handled with `retry_after`/backoff.
- [ ] Discord: only needed intents enabled; Message Content not requested if slash commands suffice; 3 s interaction deadline met (or deferred).
- [ ] WhatsApp: opt-in recorded before business-initiated messages; templates approved and categorised honestly; no free-form outside the 24 h window; opt-out keyword honoured; quality rating monitored.
- [ ] WhatsApp: bot is business-specific, not a general-purpose AI assistant (Business Solution Terms, AI providers).
- [ ] Privacy notice reachable from the bot (`/privacy` or menu); data retention defined; GDPR/PDPA/DPDP basics if users are in those regions (get legal review).
- [ ] Human hand-off works and is announced to the user.
- [ ] Accessible text: no information only in images/emoji; buttons have clear labels.

## Common mistakes

- **Doing slow work before returning 200.** Platforms retry, you double-send. Fix: ack immediately, process from a queue, dedupe by id.
- **Discord: asking for Message Content to read commands.** Slash commands don't need it, and apps over the review threshold (now counted in users) must justify every privileged intent. Fix: interactions.
- **Discord: interaction "failed" for users** because the handler took >3 s (LLM call). Fix: defer, then edit the original response.
- **WhatsApp: sending marketing as "utility"** to save cost. Meta reclassifies or rejects, and quality drops. Fix: honest categories.
- **WhatsApp: broadcasting to a bought or scraped list.** Blocks and reports drop the quality rating, then limits, then the number. Fix: explicit opt-in only.
- **WhatsApp: building on an unofficial library** because the Business API "needs approval". Numbers get banned and data leaks. Fix: Cloud API, always.
- **Telegram: bot silent in groups.** Privacy mode means it only sees commands and replies. Fix: use commands/mentions, or disable privacy mode deliberately via @BotFather.
- **Long polling and a webhook at the same time.** `getUpdates` fails while a webhook is set. Fix: pick one; `deleteWebhook` for local polling.
- **Logging full message bodies** into third-party log tools. Fix: log ids and intents; redact.

## Verify before done

Show, with real output:
1. Webhook signature tests: valid → 200, tampered body → 401, missing header → 401.
2. Replay test: the same update sent twice → one reply, one DB write.
3. Restart test: stop the process mid-flow; restart; the next message continues the flow.
4. Rate-limit test: burst 200 outbound messages to a test chat/channel in staging → no 429 storms, queue drains.
5. Platform-specific: Telegram `getWebhookInfo` shows no `last_error_message`; Discord command works in a test guild after a deferred reply; WhatsApp test number receives an approved template and a free-form reply inside the window.
6. Policy checklist (Quality bar) ticked with evidence (screenshots of intents page, template approvals, opt-in record).

## Handover

- Source repo, `.env.example` (names only), deploy script, `README.md` with setup per platform.
- Runbook: rotating tokens, re-registering webhooks, template submission, what to do on a quality-rating drop or 429 spike.
- Opt-in wording and privacy notice text; template list with categories.
- Test payloads and test results.

## Examples

1. "Build a WhatsApp bot that sends order confirmations and answers 'where is my order?'" → Cloud API webhook, utility templates for confirmations (opt-in at checkout), order lookup inside the window, hand-off to staff, template pack ready to submit.
2. "Make a Discord bot for our community: /ticket, /faq, role buttons." → interactions endpoint on Workers, no privileged intents, guild-command dev loop, ticket threads, rate-limit-aware.
3. "Telegram bot that lets customers book appointments and pay." → webhook with secret token, inline keyboards for slots, calendar integration, payment via a provider (or Stars for digital goods), reminders.
4. "Put our AI support assistant on WhatsApp and Telegram." → shared core, retrieval over the business's help docs, scope guard to business topics, hand-off, policy notes for Meta's AI-provider terms.

## References

- `references/platform-matrix.md` — limits, webhook details, IDs, message types per platform; read while coding.
- `references/whatsapp-policy.md` — window, templates, pricing categories and 2026 changes, opt-in, AI-provider terms; read before any WhatsApp work.
- `references/sources.md` — URLs for every number and rule.
