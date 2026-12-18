# Requirements and MoSCoW

## User stories

Format: **As a <role>, I want <capability>, so that <benefit>.**

Good stories are small enough to finish in a few days, testable, and valuable to a named role. The INVEST checklist (Independent, Negotiable, Valuable, Estimable, Small, Testable) is a useful screen.

Acceptance criteria: 2–5 per story. Use Given/When/Then for flows that carry risk:

```
Story: As a patient, I want to book a slot online, so that I don't have to phone.
AC1 Given a free slot, when I pick it and confirm, then I get an on-screen confirmation and an email within 1 minute.
AC2 Given a slot was just taken, when I confirm, then I see "slot no longer available" and three nearby slots.
AC3 Given I use a screen reader, when I book, then every step is announced and operable by keyboard (WCAG 2.2 AA).
```

## Non-functional checklist (ask every time)

| Area | Default to propose |
|---|---|
| Accessibility | WCAG 2.2 AA for web; platform accessibility guidelines for apps |
| Performance | Pages usable in under ~2–3 s on mid-range mobile on 4G; define the key screens |
| Security | Auth method, roles, password/OTP policy, OWASP-style review of inputs |
| Privacy | What personal data, where it's stored, retention period, consent, data protection law (e.g. GDPR or local equivalent): legal review |
| Hosting | Region, who owns the accounts (client owns them), backups, uptime expectation |
| Devices | Browsers/OS versions to support; test matrix |
| Content | Who writes and loads content, and by when (a common hidden blocker) |
| Languages | Single or multi-language; right-to-left? |
| Analytics | What to measure; cookie consent |
| Handover | Docs, training, support period |

## MoSCoW rules (DSDM / Agile Business Consortium)

- **Must Have**: the minimum usable subset. Without it, the solution isn't viable. Test: "Would you cancel or delay the launch without it?" If no, it isn't a Must.
- **Should Have**: important but not vital. It's painful to leave out, but a workaround exists.
- **Could Have**: desirable, with less impact if left out. This is the main contingency pool; drop these first if the date is at risk.
- **Won't Have (this time)**: agreed as out of scope for this release. Recording them stops them from quietly coming back.
- **Effort split:** Must ≤ about 60 % of effort; Could about 20 %. More Must effort is riskier, unless the estimates, team and environment are well understood.

## Running the prioritisation (facilitation)

1. Write each story on a card or row. Everyone sees the same list.
2. Agree the timebox first (date or effort). MoSCoW only works against a fixed box.
3. First pass: the client sorts quickly. Expect 80 % Musts.
4. Challenge round: for each Must, ask the cancel test. Downgrade with consent.
5. Show the effort split from the estimate (or a rough T-shirt size if there is no estimate yet: S = 1–2 days, M = 3–5 days, L = 1–2 weeks; split anything bigger).
6. Record the Won'ts with the reason and "revisit in release 2".
7. Read the final list back and get a verbal OK. Written sign-off comes with the plan.

## Requirement record (requirements.md)

```markdown
| ID | Story | Acceptance criteria | MoSCoW | Size | Notes / dependency |
|---|---|---|---|---|---|
| R01 | As a … | AC1 … AC2 … | M | M | needs payment account |
```
