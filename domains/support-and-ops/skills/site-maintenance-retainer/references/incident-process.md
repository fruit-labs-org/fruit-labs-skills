# Incident process

## Severity
| Level | Meaning | Examples |
|---|---|---|
| P1 | Site or checkout down, data loss or breach suspected | 5xx on homepage, expired cert, defaced site, payment failures |
| P2 | Key feature broken, workaround exists | contact form not delivering, search broken, admin login failing |
| P3 | Minor defect | layout bug on one template, slow page |
| P4 | Request / question | content change, how-to |

## Runbook (P1/P2)
1. **Acknowledge** within the tier target: "We're on it, next update by HH:MM."
2. **Triage in this order** (fast, cheapest first):
   - DNS: `dig +short <domain>`, `dig +short NS <domain>`; registrar expiry.
   - TLS: `curl -svI https://<domain> 2>&1 | grep -E 'expire|error'`.
   - Host/CDN status page; resource limits (disk full, memory, DB connections).
   - App: error logs, last deploy or update (most incidents follow a change).
3. **Mitigate before you diagnose deeply:** roll back the last change, restore the pre-change backup to staging then production, enable maintenance page, disable the faulty plugin/feature flag.
4. **Security incident** (defacement, injected spam, unknown admin users): take a forensic copy first, rotate all credentials and keys, restore from a known-clean backup, patch the entry point, tell the client about data-protection notification duties and advise them to get legal advice (don't give legal advice).
5. **Communicate** every 30 min (P1) / 2 h (P2), even if nothing changed.
6. **Close** when the user-facing symptom is gone and monitoring is green for 30 min.
7. **Post-incident note** within 2 working days.

## Status update template
```
[P1] <site> - <symptom>. Started ~HH:MM <tz>. Impact: <who/what>.
Now: <what we're doing>. Next update: HH:MM.
```

## Post-incident note template
```
Summary (2 lines) | Timeline (detected, acknowledged, mitigated, resolved)
Root cause | What went well | What we change (owner, date)
Customer impact (duration, users/orders affected) | Hours used
```
Blameless: describe systems and decisions, not people.
