# UX audit: <product> · <flows reviewed>

Date: <YYYY-MM-DD> · Build/version: <x> · Evaluators: <n> (<roles>) · Devices: iPhone-size 390 px WebKit, desktop 1440 px Chromium

## Executive summary
- Overall: <one sentence: biggest risk to the business goal>
- Findings: <n> total · <n> severity 4 · <n> severity 3 · <n> severity 2 · <n> severity 1
- Top 3 fixes: 1) <F##: fix> 2) <F##: fix> 3) <F##: fix>
- Quick wins (severity ≥ 2, effort S): <n>, listed in the fix plan
- Accessibility: <n> WCAG 2.2 A/AA quick-check failures; axe: <n> violations across <n> rules
- Needs user testing to confirm: <F##, F##>

## Scope and method
- Tasks: 1) <task> 2) <task> 3) <task>
- Method: heuristic evaluation (Nielsen's 10), severity 0–4 (frequency, impact, persistence), WCAG 2.2 AA quick checks, axe-core <version> via <tool>
- Not in scope: <e.g. full WCAG conformance audit, back-office, native apps>
- Limits: expert review predicts likely problems; it doesn't measure real user behaviour.

## What works (keep it)
- <positive 1 with screenshot>
- <positive 2>
- <positive 3>

## Findings
| ID | Screen | Finding (observed) | Heuristic / SC | Sev | Effort | Fix | Evidence |
|---|---|---|---|---|---|---|---|
| F01 | Checkout · payment | Error "Invalid input" appears at top of page; field not marked; typed card number cleared | H9, H5 · SC 3.3.1 | 3 | S | Inline message next to field: "Card number needs 16 digits"; keep input; `aria-describedby` | screenshots/F01-payment-error.png |
| F02 | All pages | Cookie bar covers focused "Continue" button on mobile | SC 2.4.11 | 3 | S | Reserve space or `scroll-padding-bottom`; make banner dismissible first | screenshots/F02-cookie-focus.png |
| F03 | Product list | Filter icons 18×18 px, 4 px apart | SC 2.5.8 · H4 | 2 | S | 40 px hit area; group in a toolbar | screenshots/F03-filters.png |

### F01 · <title> (detail block for severity 3–4)
- **Where:** <screen, state, steps to reproduce>
- **What happens:** <observed behaviour>
- **Why it matters:** <user impact; frequency; business impact>
- **Principle:** <heuristic / SC>
- **Recommendation:** <specific change, before/after sketch if useful>
- **Screenshot:** `screenshots/F01-payment-error.png` (annotated box 1)

## Accessibility quick checks
| # | Check | Result | Finding |
|---|---|---|---|
| 1 | Keyboard only | Fail | F05 |
| 3 | Focus not obscured (2.4.11) | Fail | F02 |
| 7 | Target size (2.5.8) | Fail | F03 |

axe summary: | Rule ID | Impact | Nodes | Pages |

## Fix plan
| Priority | IDs | Theme / root cause | Effort | Owner |
|---|---|---|---|---|
| Now (this sprint) | F01, F02 | Error handling; sticky overlays | S | <role> |
| Next | F03, F07 | Inconsistent components (adopt design system tokens) | M | <role> |
| Later | F10 | Information architecture of settings | L | <role> |

## Appendix
- Heuristic coverage matrix (flows × 10)
- Screenshot index
- findings.csv columns: id,title,screen,heuristic_or_sc,severity,effort,fix,evidence
