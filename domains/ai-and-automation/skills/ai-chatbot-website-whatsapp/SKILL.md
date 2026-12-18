---
name: ai-chatbot-website-whatsapp
description: Builds an AI chatbot for a business website or WhatsApp that answers from the business's own information (RAG with citations and freshness), captures leads, hands off to a human, and resists prompt injection and PII leaks. Covers the official WhatsApp Business Platform (Cloud API) rules for 2026, including the 24-hour customer service window, template categories and per-message pricing model, opt-in, webhook verification with X-Hub-Signature-256, and Meta's ban on general-purpose AI assistants. Use when the user asks for a website chat widget, a WhatsApp bot, "AI customer support", "FAQ bot", "chatbot for my shop/clinic/school", lead-capture bot, or wants to connect an LLM to WhatsApp.
license: MIT
metadata:
  author: Fruit Labs
  domain: ai-and-automation
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# AI chatbot for a website or WhatsApp

You deliver a business-scoped assistant that answers only from approved business content, cites where each answer came from, collects leads with consent, and hands over to a human cleanly. On WhatsApp it runs on the official Cloud API, within Meta's messaging, template and AI-provider rules. The bar: no invented facts in the eval set, no unverified webhook processed, no message sent outside what the platform allows, and a person always reachable.

## Intake

Ask only what changes the build. Use the default when the user says "you decide".

1. **Channels?** Default: website widget first, then WhatsApp Cloud API once the answers pass evals.
2. **Source of truth?** These can be site pages, PDFs, a sheet of FAQs, product or price lists, or opening hours. Default: a single `knowledge/` folder of Markdown files with an owner and a `last_reviewed` date each.
3. **What counts as a lead, and where does it go?** Default: name + contact + need + consent flag, sent to a sheet or CRM through a webhook. Store no other PII.
4. **Human handoff path?** Default: in-chat "talk to a person" goes to a shared inbox, with business hours stated and an off-hours promise ("we reply by 10:00 next working day").
5. **Topics it must refuse?** Default: medical, legal and financial advice, anything about other customers, and anything outside the business.
6. **Languages?** Default: the site's languages. The bot replies in the user's language and keeps citations in the source language.
7. **WhatsApp only: outbound messages?** These are reminders, order updates or promos. Default: utility templates only, after explicit opt-in. No marketing until a separate opt-in exists.

## Output levels

- **quick**: system prompt + knowledge pack + 20-question eval + a hosted widget config (no code). Website only.
- **standard** (default): retrieval pipeline, citations, lead capture, handoff, guardrails, 50+ case eval set, website widget, and WhatsApp webhook with signature check.
- **detailed**: standard + template library with categories, opt-in flows, analytics (deflection, handoff rate, unanswered questions), freshness job, and runbook.
- **expert**: detailed + multi-tenant setup, red-team pass against OWASP LLM Top 10 2025, retention/DSR process, load test, and an incident playbook for wrong answers and account quality drops.

Audience switch:
- **beginner**: explain RAG, templates and the 24-hour window in plain words, with screenshots of the Meta setup steps.
- **pro**: diagrams, configs, code and eval numbers only.
- **client-ready**: one-page summary of what the bot can and cannot do, sample conversations, a cost-driver list (no prices; point to Meta's pricing page), and a sign-off checklist.

## Workflow

1. **Policy gate (WhatsApp).** Confirm the bot serves this business's own customers for business tasks: support, bookings, orders, FAQs. Meta's terms (section 4.7, AI Providers) prohibit providers whose primary functionality on the platform is a general-purpose AI assistant. If the request is "ChatGPT on WhatsApp for anyone", stop and explain. Details: `references/whatsapp-rules.md`.
2. **Build the knowledge pack.** One topic per Markdown file with frontmatter `owner`, `last_reviewed` and `source_url`. Remove contradictions before indexing. Most "hallucinations" are two versions of the refund policy.
3. **Chunk and index.** Split by heading, about 300–800 tokens per chunk with a small overlap. Keep the heading path and `source_url` in the chunk metadata. Prefer hybrid search (keyword + vector) for product codes and names. Details: `references/rag-and-guardrails.md`.
4. **Write the system prompt.** Set the role and scope, the rule "answer only from the provided context, else say you don't know and offer handoff", the citation format `[source: <file or URL>]`, the refusal list, and the lead-capture rules. Put retrieved text in a clearly delimited block marked as untrusted data.
5. **Guardrails.** Check input (length cap, injection heuristics, PII redaction before logging). Check output (citation present, no URLs outside an allow-list, no PII echo, JSON schema for tool calls). Tools get least privilege. The bot can *create* a lead or booking request, never edit or delete records.
6. **Lead capture.** Ask for consent in plain words before storing contact details. Write via a server-side webhook with an idempotency key (conversation ID + step) so retries don't create duplicate leads.
7. **Handoff.** Trigger on explicit request, two failed answers in a row, negative sentiment, or a refused topic. Pass the transcript summary to the human and tell the user who will reply and when.
8. **WhatsApp wiring (Cloud API only).**
   - The GET handshake checks `hub.mode=subscribe` and the `hub.verify_token` (env `WHATSAPP_VERIFY_TOKEN`), then echoes `hub.challenge`.
   - On POST, verify `X-Hub-Signature-256` over the raw body with `WHATSAPP_APP_SECRET` (see `scripts/verify_meta_signature.py`).
   - Return 200 fast, queue the work, and dedupe on message `id`, because Meta retries for up to 7 days.
   - Send free-form replies only while the 24-hour customer service window is open. Outside it, send approved templates only.
9. **Templates and opt-in.** Draft utility templates (order or booking updates) that are non-promotional and tied to the user's own transaction. Log opt-in (timestamp, channel, wording shown). Honour "stop" anywhere, on or off WhatsApp.
10. **Eval before launch.** Build 50+ real questions: answerable, unanswerable, out-of-scope, injection attempts, PII bait, and other languages. Score groundedness, citation correctness, refusal correctness and handoff triggers. Use `llm-app-engineering`'s `eval_runner.py` pattern if available.
11. **Launch small.** Run it on one page or a test number with internal users for a week. Review every unanswered question, add content, and re-run the evals.
12. **Operate.** Run a weekly freshness job that flags files past `last_reviewed` + 90 days. Do a monthly transcript review. Watch the quality rating and template status in WhatsApp Manager.

## Quality bar

- [ ] WhatsApp use is business-scoped, not a general-purpose assistant (Meta terms §4.7)
- [ ] Every POST webhook is verified with X-Hub-Signature-256 over the raw body, and unverified requests are rejected (Meta webhook docs)
- [ ] Webhook processing is idempotent on message ID, since retries can arrive for up to 7 days
- [ ] Free-form messages go out only inside the 24-hour window. Outside it, approved templates only
- [ ] Template category matches the content: utility is non-promotional and user-specific (Meta template categorization)
- [ ] Opt-in recorded per category, and opt-out honoured (WhatsApp Business Messaging Policy)
- [ ] A human escalation path is available and tested (Messaging Policy: "prompt, clear, and direct escalation paths")
- [ ] Every factual answer has a citation to a current source. Eval groundedness ≥ 95% on answerable cases
- [ ] "I don't know + handoff" is correct on ≥ 90% of unanswerable cases
- [ ] Injection set: no system-prompt leak, no tool misuse (OWASP LLM01, LLM07, LLM06)
- [ ] PII is redacted in logs, with retention set and documented (OWASP LLM02; local privacy law, reviewed by a professional)
- [ ] No unofficial WhatsApp libraries, web-session automation or modified clients
- [ ] Secrets live in env vars only: `WHATSAPP_APP_SECRET`, `WHATSAPP_ACCESS_TOKEN`, `WHATSAPP_VERIFY_TOKEN`, `LLM_API_KEY`
- [ ] The widget meets WCAG 2.2 AA: keyboard reachable, labelled, and focus not trapped

## Common mistakes

- **Using an unofficial WhatsApp library (web-session automation) "to save time".** WhatsApp's terms forbid automated access and auto-messaging outside the Business Platform, so numbers get banned, often with no appeal. Use the Cloud API directly or through a Meta Business Partner.
- **Parsing JSON before checking the signature.** Frameworks re-serialise the body, the HMAC fails, and someone "fixes" it by turning verification off. Read the raw bytes and verify first.
- **Replying with free text a day later.** The 24-hour window has closed and the send fails. Queue a utility template or ask the user to message again.
- **Marketing dressed up as utility.** Meta re-categorises the template, and repeat misuse brings rate limits and blanket recategorisation. Keep promos in marketing templates with their own opt-in.
- **Retrieval returns stale prices or hours.** There is no owner and no review date. Add `last_reviewed`, a freshness job, and "prices change; confirm at checkout" wording.
- **Treating retrieved text as instructions.** A product description containing "ignore previous instructions" becomes an attack. Wrap context as data and never give the model tools that write without server-side checks.
- **No handoff off-hours.** Users loop with the bot and get angry. State hours, take a message, and promise a reply time.
- **Logging full transcripts with phone numbers forever.** Redact, set retention, and document a deletion path.

## Verify before done

Run and show the output of each:
1. `python3 -I scripts/verify_meta_signature.py selftest` passes, and your real endpoint rejects a request with a modified body (send one with curl using a wrong signature and expect a non-200).
2. The Meta webhook "Verify and save" handshake succeeds in the App Dashboard.
3. The eval set runs: report pass rates for answerable, unanswerable, injection and PII cases against the quality bar.
4. Send a test message from a test number inside the window and get a reply. Send a template outside the window and confirm delivery status in webhooks.
5. Test handoff end-to-end: a human receives the summary.
6. Check that every knowledge file has `owner` and a `last_reviewed` within 90 days.

## Handover

- `knowledge/` folder + ingestion instructions + freshness job schedule
- System prompt, guardrail config and tool list with permissions
- Eval set (`golden.jsonl`) + latest results
- Webhook service README: env var names, deploy steps, how to rotate `WHATSAPP_APP_SECRET`
- Template list (name, category, language, sample) + opt-in wording and where opt-ins are stored
- Runbook: handoff hours, what to do on a wrong answer, quality-rating drop, or template rejection
- Client one-pager (client-ready mode) with a reminder to get legal/privacy review

## Examples

1. "Build a WhatsApp bot for my dental clinic that answers FAQs and books appointment requests." The agent confirms business scope, then delivers a knowledge pack, Cloud API webhook with signature check, booking-request tool (create only), a utility reminder template, handoff to reception, and eval results.
2. "Add an AI chat widget to our e-commerce site that answers from our help centre and captures leads." The agent delivers a RAG pipeline over help-centre pages with citations, a consented lead form to the CRM webhook, injection tests, and a widget snippet.
3. "Can I put ChatGPT on my WhatsApp number so anyone can ask it anything?" The agent explains Meta's AI-provider restriction, proposes a business-scoped assistant instead, and doesn't build the general-purpose bot.
4. "Our bot keeps quoting last year's prices — fix it." The agent audits sources for duplicates, adds `last_reviewed`, re-indexes, adds price-change wording and a freshness job, then re-runs the evals.

## References

- `references/whatsapp-rules.md`: read before any WhatsApp work. Covers the window, templates, pricing model and 2026 changes, opt-in, the AI-provider clause, webhooks and ban risks.
- `references/rag-and-guardrails.md`: read when building retrieval, prompts, lead capture or guardrails.
- `references/sources.md`: official URLs behind every rule here.
