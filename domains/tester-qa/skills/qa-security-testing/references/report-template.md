# Security test report template (private)

## Header
- Target(s) and environment, scope, out of scope
- Authorisation: who approved, date, window (reference to written approval)
- Tools and versions (ZAP image tag, npm/pip-audit, gitleaks), dates
- Limitations: "QA-level testing, not a penetration test"

## Severity
CVSS v4.0 qualitative bands (FIRST): None 0.0, Low 0.1–3.9, Medium 4.0–6.9, High 7.0–8.9, Critical 9.0–10.0. Give the vector (`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`) when you scored it; label it CVSS-B (base only) unless threat/environmental metrics were set. For dependency CVEs, use the advisory's score and note whether the vulnerable code is reachable.

## Finding format
- ID: SEC-007 · Category: A01:2025 Broken Access Control
- Severity: High (CVSS-B 7.1) · Status: open
- Where: `GET /api/orders/{id}`
- What: a normal user can read other users' orders by changing the ID
- Evidence: request/response pair (tokens and personal data redacted), screenshot
- Impact: exposure of names/addresses of all customers
- Fix: enforce ownership check server-side; add automated test for cross-user access
- Retest: date, result

## Summary (paste-ready bulleted list, no exploit details)
- Scope: <env/URL>, <dates>, authorised by <role>
- Findings: Critical n, High n, Medium n, Low n
- Must fix before release: <IDs + one-line titles>
- Accepted risks: <IDs, who accepted>
- Retest: <date>
