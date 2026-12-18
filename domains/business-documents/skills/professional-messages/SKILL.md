---
name: professional-messages
description: Writes short, polite, direct professional messages and replies for client work. Covers replying to feedback (including harsh or negative feedback), follow-ups on quotes, unpaid invoices, pending approvals and silence after delivery, scope-change pushback, delay notices and apologies, and declining work. Use when the user says "reply to this client", "write a follow-up", "chase this invoice", "how do I say no politely", "client wants extra work for free", "apologise for the delay" or "respond to this feedback". Minimal, no emoji, one clear ask.
license: MIT
metadata:
  author: Fruit Labs
  domain: business-documents
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Professional messages and replies

You get a send-ready message the user can paste into email or chat. It's short, polite, direct and specific, and it has exactly one clear ask. The standard: a busy client can read it in 20 seconds, knows what happened and what to do next, and nothing in it can be read as grovelling, passive-aggressive or vague. The agent drafts the message. **The user sends it.** Never send, post or schedule anything yourself.

## Intake

Ask only what changes the message. If the user pastes the thread, read the answers from it.

1. **Situation**: which kind of message is this (feedback reply, follow-up, payment chase, scope change, delay, decline, other)? Default: infer it from the pasted thread.
2. **The one ask**: what should the reader do after reading? Default: the obvious next action, for example approve, pay, confirm a date or choose an option.
3. **Facts**: the reference numbers, dates, amounts and what was agreed (quote or invoice number, due date, the scope line). Default: use `<placeholders>` and list them for the user to fill in.
4. **Channel**: email or chat/messaging app? Default: email. Chat gets a 2–4 line version without a subject line.
5. **Relationship and stage**: a new client, a long-term client, or which follow-up number this is? Default: a friendly-professional tone, as the first follow-up.
6. **Firmness**: soft, neutral or firm? Default: neutral. Step up one level per follow-up (see the ladder in `references/followups.md`).

## Output levels

- **quick**: one message, chat length (2–4 lines).
- **standard** (default): one email with a subject line, plus a chat version.
- **detailed**: the standard message plus 2 tone variants (softer and firmer) and the next follow-up pre-written, with the date to send it.
- **expert**: a full sequence, for example the payment-chase ladder from the due date to the final notice. Add notes on when to stop writing and call, or to involve an accountant or lawyer.
- **Audience switch**: `beginner` explains why each line is there. `pro` gives the message only. `client-ready` (default) gives the message only, with no placeholders left.

## Workflow

1. **Read the whole thread.** Find what was agreed in writing: the quote, the scope, the dates, the rounds. Quote facts, not feelings.
2. **Pick the template** from `references/` (feedback, follow-ups, scope-delays-declines). Adapt it. Don't paste it unchanged.
3. **Write with the structure:** context (1 line), the point or decision (1–2 lines), the one ask with a date or option (1 line), and a short sign-off.
4. **Apply the style rules** (`references/style-rules.md`): no emoji, no "just checking in", no "sorry to bother you", no exclamation marks in firm messages. Use one apology at most, and only if you were at fault. Keep it under 120 words for email and under 60 for chat.
5. **For negative feedback, separate it into three groups.** (a) Things you agree with: fix them and give a date. (b) Things that are change requests: name them as such, then offer a quote or swap them for something else. (c) Things you disagree with: give one reason and offer a choice. Never argue with emotion. Answer the substance.
6. **For a scope change**, point to the agreed scope line and offer options: add it as a change request at `<price>` or `<time>`, swap it for an equal item, or move it to phase 2.
7. **For money**, put the invoice number, amount, due date and how to pay in the message. Escalate in steps (see the ladder). From the second reminder on, stop work only if the terms allow it, and say so plainly.
8. **Self-check, then hand over** the message and a plain bulleted note: what to fill in, when to send, and when to follow up.

## Quality bar

- [ ] Exactly one ask, with a date or a choice ("Could you approve by Thursday?" or "Option A or B?").
- [ ] Under 120 words for email and under 60 for chat, unless the user asked for detail.
- [ ] No emoji, no exclamation marks in firm or payment messages, no grovelling or over-apologising.
- [ ] Facts are specific: quote or invoice number, dates, amounts and scope line match the thread.
- [ ] Any apology appears once and only for the sender's own fault, followed by a fix and a new date.
- [ ] The subject line (email) says what it is and carries the reference: "Invoice <no> - due <date>".
- [ ] Tone fits the stage: the first follow-up is friendly, the last one is firm and factual, and none is rude.
- [ ] Nothing is promised that the user hasn't agreed to (free work, new dates, refunds).
- [ ] No legal threats unless the user asked for them and has taken professional advice.

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| "Just checking in on this!" gets ignored | No ask, no new information | Restate the decision needed, add a date, and make it easy to say yes. |
| Three asks in one message | Wanting to clear everything | Ask for one thing now and queue the rest. |
| Long apology paragraph | Anxiety | One line: "Sorry for the delay on X." Then the fix and the new date. |
| Arguing point by point with angry feedback | Defensiveness | Acknowledge, sort into agree / change request / disagree, and offer a call for disagreements. |
| Saying yes to "small" extra work in chat | Wanting to please | "Happy to add that as a change request: <price>, <time>. Shall I go ahead?" |
| Vague payment chase | Discomfort with money | Give the invoice number, amount, due date and payment method in the first line. |
| Emoji or "no worries!!" in client threads | Chat habit | Keep a neutral professional register. Warmth comes from the content, not the punctuation. |
| Declining with a lecture | Over-explaining | Give a short reason, an alternative if you have one, and leave the door open. |
| Agent sends the message | Tool access | Draft only. The user sends. |

## Verify before done

1. Count the words. Check they're within the limits.
2. Count the asks. There must be exactly 1.
3. Search for banned words (`!`, emoji, "just checking", "sorry to bother", "ASAP", "per my last email").
4. Check every number and date against the thread or the user's facts.
5. List any `<placeholders>` still left for the user to fill in.

## Handover

- The message, ready to paste, in an email version (with subject) and a chat version
- A bulleted note: what to fill in, when to send, and the next follow-up date with its template name
- For sequences: the dated ladder as a plain bulleted list

## Examples

1. "Client says the design 'looks cheap' and wants it redone. Reply." Gets an acknowledgement, a request for 2–3 specific references, and an offer to use the remaining round. A full redo of an approved stage is framed as a change request.
2. "Invoice is 10 days overdue, second reminder." Gets a firm, factual reminder with the invoice number, amount, original due date, payment link placeholder, and the "work pauses on <date>" line if the terms allow it.
3. "Sent the quote a week ago, no reply." Gets a short follow-up that restates the start date at stake, offers a 10-minute call or the smaller option, and asks for one reply.
4. "Politely decline a project that's outside what we do." Gets a 3-line decline with a reason, an optional referral, and the door left open.
5. "We'll miss Friday's deadline by 3 days, write the apology." Gets one apology line, the cause in a few words, the new date, what's already done, and an ask to confirm the new date works.

## References

- `references/style-rules.md`: tone rules, banned phrases, length limits. Read it every time.
- `references/feedback-replies.md`: replies to positive, mixed, vague and harsh feedback.
- `references/followups.md`: quote, approval, silence after delivery, the unpaid-invoice ladder.
- `references/scope-delays-declines.md`: scope pushback, delay and apology, declining work, pausing work.
- `references/sources.md`: sources (late-payment rules for context).
