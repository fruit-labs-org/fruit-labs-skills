# Consent and law: structure for legal review

This is a checklist structure, not legal advice. Laws differ by country and change; have a qualified adviser review the final setup for each market you email.

## Signup flow (works under the strictest common rules)
1. Form states what they'll get, how often, and who sends it.
2. Unticked checkbox (or the form's sole purpose is the newsletter); separate consent for unrelated purposes.
3. Link to the privacy notice next to the button.
4. Confirmation email (double opt-in) with a clear "Confirm subscription" button; unconfirmed contacts never receive marketing and are deleted after a set period.
5. Welcome email: what to expect, how to unsubscribe.
6. Record per contact: source form/URL, timestamp of signup and confirmation, consent wording version. Avoid storing more personal data than needed.

Consent text template:
> "Send me the <brand> newsletter (about <topics>, <frequency>). I can unsubscribe at any time. See our [privacy notice](https://www.example.com/privacy)."

## United States: CAN-SPAM (FTC compliance guide)
- No false or misleading header information (From, To, Reply-To, routing).
- No deceptive subject lines.
- Identify the message as an ad (clear and conspicuous; flexible how).
- Include a valid physical postal address (street, registered PO box or registered private mailbox).
- Explain how to opt out; opt-out must work for at least 30 days after sending, no fee, no extra personal data beyond the email address.
- Honour opt-outs within 10 business days; don't sell or transfer opted-out addresses.
- You stay responsible when a vendor sends for you.
- CAN-SPAM is opt-out based; mailbox-provider rules and other laws can be stricter. State laws may also apply.

## UK: PECR + UK GDPR (ICO guidance)
- Marketing email to individuals generally needs prior consent.
- "Soft opt-in" exception: existing customers, similar products/services, opt-out offered at collection and in every message (check current ICO guidance on who can use it; the rules were amended by the Data (Use and Access) Act 2025 (unverified detail — confirm with the ICO)).
- Corporate subscribers (company addresses) are treated differently under PECR, but sole traders and some partnerships count as individuals.
- Identify the sender and give a valid opt-out address in every message.
- UK GDPR: lawful basis, transparency (privacy notice), data minimisation, retention period, data subject rights.

## EU/EEA: GDPR + national ePrivacy laws
- Consent must be freely given, specific, informed and unambiguous; pre-ticked boxes aren't valid consent (GDPR Art. 4(11), Art. 7; CJEU Planet49).
- Keep proof of consent (Art. 7(1)).
- Withdrawal as easy as giving consent.
- National ePrivacy implementations (Directive 2002/58/EC Art. 13) set the email marketing rules and the existing-customer exception per country.
- Processor agreement (Art. 28) with the ESP; check international transfer mechanisms if the ESP stores data outside the EEA.

## Other markets
Canada (CASL), Australia (Spam Act 2003) and others have their own consent and identification rules. Ask the user's adviser.

## Compliance checklist (hand to the legal reviewer)
- [ ] Markets and legal regimes listed.
- [ ] Lawful basis / consent mechanism per market documented.
- [ ] Signup wording, checkbox state and privacy notice reviewed.
- [ ] Proof of consent stored (fields listed).
- [ ] Existing-customer / soft opt-in use documented and justified, if any.
- [ ] Sender identity and postal address in footer.
- [ ] Unsubscribe: one-click header, body link, processing time ≤ 48 hours, suppression list kept.
- [ ] ESP data processing agreement signed; data location noted.
- [ ] Retention: unconfirmed and unsubscribed data handling defined.
- [ ] Purchased/rented/scraped lists: none.
- [ ] Reviewer name/role and date of sign-off: ________
