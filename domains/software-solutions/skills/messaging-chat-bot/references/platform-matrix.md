# Platform matrix

| | Telegram Bot API | Discord | WhatsApp Cloud API |
|---|---|---|---|
| Inbound | `setWebhook` or `getUpdates` long polling (not both) | Interactions endpoint (HTTP) and/or Gateway WebSocket | Webhook (Meta app → `messages` field) |
| Verify | `X-Telegram-Bot-Api-Secret-Token` = your `secret_token` | Ed25519 over `timestamp + raw body` with app public key | `X-Hub-Signature-256` = HMAC-SHA256(app secret, raw body) |
| Ack deadline | Return 2xx quickly; failed deliveries are retried | 3 s for initial interaction response; tokens valid 15 min | Return 200 fast; retries on failure, dedupe by message id |
| Send limits (guidance) | ~1 msg/s per chat; ≤20 msg/min per group; ~30 msg/s overall for bulk (higher with paid broadcasts) | Global 50 req/s per bot plus per-route buckets; read `X-RateLimit-*` headers and `retry_after` | Throughput per phone number and messaging limits per business portfolio (tiers); quality rating gates upgrades |
| Rich UI | Inline/reply keyboards, Mini Apps, inline mode | Buttons, selects, modals, embeds, components v2 | Interactive buttons/lists, Flows, catalog, templates with media |
| Payments | Telegram Stars required for digital goods/services; providers for physical goods | Premium Apps / app subscriptions (check eligibility) | Payments in select markets; otherwise link out |
| Group behaviour | Privacy mode on: bot sees commands, replies, mentions only | Needs `GUILD_MESSAGES` + Message Content to read arbitrary text | No group bot API in the standard Cloud API flow (check current Groups API availability) |
| IDs | `chat.id` (int64; negative for groups), `update_id` monotonic | Snowflakes (strings in JSON) | `wa_id` (phone in E.164 without +), message `id` (`wamid…`) |

## Telegram notes
- `setWebhook` params: `url`, `secret_token` (1–256 chars `A-Za-z0-9_-`), `allowed_updates`, `max_connections`, `drop_pending_updates`.
- Ports: 443, 80, 88, 8443. Self-signed certs need the `certificate` upload.
- Check health: `getWebhookInfo` → `pending_update_count`, `last_error_message`.
- 429 responses include `parameters.retry_after` (seconds) — sleep exactly that.
- Bot API is versioned frequently (10.x in late 2026); pin library versions and read the changelog before upgrading.

## Discord notes
- Interaction response types: 1 PONG, 4 CHANNEL_MESSAGE_WITH_SOURCE, 5 DEFERRED_CHANNEL_MESSAGE_WITH_SOURCE, 6 DEFERRED_UPDATE_MESSAGE, 7 UPDATE_MESSAGE, 9 MODAL.
- Privileged intents: `GUILD_MEMBERS`, `GUILD_PRESENCES`, `MESSAGE_CONTENT`. From 10 Jun 2026 review is triggered when the app is visible to >10,000 unique users (was 100 servers); 90 days to apply after notice; granted access is re-reviewed yearly; app keeps growing during review.
- Message Content is not needed for: messages your app sends, DMs to your app, messages that @mention your app.
- Commands: guild commands update instantly (dev); global commands for production. Use `PUT` bulk overwrite on deploy so removed commands disappear.
- Gateway bots: handle `RESUME`, heartbeats, and sharding once guild count grows (libraries do this; don't hand-roll).

## WhatsApp notes
- Send: `POST https://graph.facebook.com/<version>/<PHONE_NUMBER_ID>/messages` with `Authorization: Bearer $WHATSAPP_TOKEN`. Pin the Graph API version and upgrade before it expires.
- Status webhooks: `sent`, `delivered`, `read`, `failed` (with error codes). Billing is per *delivered* message.
- Media: upload → media id, or a public HTTPS link; media URLs from webhooks are short-lived and need the token to download.
- The On-Premises API was retired; use Cloud API (directly or through a Business Solution Provider).
