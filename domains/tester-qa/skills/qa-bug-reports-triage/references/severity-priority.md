# Severity vs priority

- **Severity** = how bad the impact is on the system/user (the tester proposes it by rules). It rarely changes.
- **Priority** = how soon it must be fixed (the product owner decides from business context). It changes with deadlines, customers and releases.
(ISTQB glossary defines severity as the degree of impact a defect has on the system, and priority as the level of business importance assigned to an item.)

## Severity scale
| Level | Rule | Examples |
|---|---|---|
| S1 Critical | Data loss/corruption, security breach, money wrong, core flow blocked for all/most users, no workaround | Payments charged twice; can't sign in; personal data exposed |
| S2 Major | Major feature broken or blocked for a segment; workaround is hard | Checkout fails in Safari; export missing rows |
| S3 Minor | Feature works with an easy workaround; incorrect but non-blocking behaviour | Sort order wrong; validation message unclear |
| S4 Trivial | Cosmetic, no functional impact | Misaligned icon, typo in footer |

Accessibility blockers (keyboard trap, unlabeled checkout button) are at least S2: they block a user group completely.

## Priority scale
| Level | Meaning |
|---|---|
| P1 | Fix now / hotfix; blocks release |
| P2 | Fix in this release/sprint |
| P3 | Fix when capacity allows (next releases) |
| P4 | Backlog; may be closed if not scheduled within an agreed time |

## Matrix: the four quadrants
| | High priority | Low priority |
|---|---|---|
| **High severity** | Checkout crashes for all users (S1/P1) | Crash in a report used once a year, next run in 6 months (S1/P3) |
| **Low severity** | Brand name misspelled on the home page before launch (S4/P1) | Tooltip typo on an admin settings page (S4/P4) |

## Default mapping (start point; PO may override with a reason)
- S1 → P1 unless the affected feature is unused/disabled
- S2 → P2; P1 if in the money path or the release's headline feature
- S3 → P3; P2 if many users or a key customer is affected
- S4 → P4; P1–P2 if highly visible (home page, brand, legal text)
- Regression → one priority level higher than the default
