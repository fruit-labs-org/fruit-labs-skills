# Risk-based testing

Product risk = likelihood of a defect × impact if it reaches users. Score each feature area, then spend test effort in proportion.

## Scales
Likelihood (1–3): 1 = stable, unchanged code, well covered by unit tests; 2 = changed or moderately complex; 3 = new, complex, many integrations, new team or technology, history of defects.
Impact (1–3): 1 = cosmetic, workaround exists; 2 = feature unusable for some users, support load; 3 = money, data loss/leak, legal/accessibility obligation, safety, all users blocked.

| Score | Depth |
|---|---|
| 6–9 | Specification-based techniques (BVA, decision tables, state transition), automated regression, exploratory sessions, non-functional tests, review of unit-test coverage |
| 3–4 | Main flows plus key negatives, automated smoke, one exploratory pass |
| 1–2 | Smoke only; accepted residual risk written down |

## Likelihood signals (use data, not feelings)
- Code churn in the area (git log), number of integrations, past defect density, production incidents, new third-party dependency, time pressure.
## Impact signals
- Revenue path, personal data, legal (accessibility law, privacy), brand-visible pages, number of users touching the path (analytics).

## Product risk catalogue (prompt list)
- Payments, refunds, taxes, currency rounding
- Authentication, sessions, password reset, roles/permissions
- Data migration, imports, exports, backups
- Integrations: payment gateway, email/SMS, webhooks, third-party APIs (timeouts, retries, idempotency)
- Concurrency: double submit, race conditions, inventory
- Time: time zones, DST, end of month, leap years, expiry dates
- Localisation: long strings, RTL, date/number formats
- Accessibility (WCAG 2.2 AA), performance under load, security (OWASP Top 10:2025)
- Upgrade paths: old app versions against a new API, cached assets, service workers

## Residual risk
At release, list risks not fully covered and who accepted them. This one list prevents most post-release blame.
