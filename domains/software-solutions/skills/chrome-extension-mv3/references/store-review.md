# Chrome Web Store review

## Before upload
- [ ] Developer account registered (one-time fee; check current amount), 2-step verification on, contact email verified.
- [ ] Trader/non-trader declaration completed (EU DSA requirement in the dashboard).
- [ ] Zip with `manifest.json` at root; version higher than the live one.

## Dashboard fields
| Tab | Fill in |
|---|---|
| Store listing | Name, summary (from manifest description), detailed description, category, language, icon 128×128, screenshots 1280×800 or 640×400 (1–5), small promo tile 440×280, optional YouTube video |
| Privacy | Single purpose description; a justification for each permission and host permission; remote code: "No"; data usage checkboxes; certify Limited Use; privacy policy URL |
| Distribution | Visibility (public/unlisted/private), regions, deferred publishing |

## Violation reference IDs and fixes
| ID | Meaning | Fix |
|---|---|---|
| Blue Argon | Remotely hosted code in MV3 | Bundle all JS; remove CDN scripts, `eval` of fetched code |
| Purple Potassium | Excessive/unused permissions | Remove unused; `activeTab`; optional permissions |
| Red Titanium | Obfuscated code | Ship readable (minified OK) code |
| Yellow Magnesium | Doesn't work as described / packaging error | Test the exact zip on a clean profile |
| Yellow Zinc | Missing/poor metadata | Real screenshots, clear description |
| Yellow Argon | Keyword stuffing | Remove keyword lists, competitor names |
| Red Magnesium / Copper / Lithium / Argon | Not single purpose | Split into separate extensions or cut features |
| Purple Lithium | Privacy policy missing/inadequate | Publish a policy covering every data type |
| Purple Nickel | No prominent disclosure/consent | In-product consent before collection |
| Purple Copper | Data sent insecurely | HTTPS only; no data in URLs |
| Purple Magnesium / Silicon / Zinc | Collects data not needed for purpose | Stop collecting it |
| Purple Argon | Privacy declarations don't match code | Align dashboard answers with code |
| Yellow Potassium | Minimum functionality | Add real value; no "link to website" extensions |
| Yellow Lithium | Only redirects to another app/site | Same |
| Blue Nickel / Potassium | Changes New Tab/Omnibox outside Overrides API | Use `chrome_url_overrides` / settings overrides |
| Blue Titanium | Attempts to circumvent review | Never |

## Appeals
Reply via the "One Stop Support" link in the rejection email with the changed version number and what was fixed. Fix every item; reviewers list examples, not necessarily every instance.

## Updates
- Permission increases trigger re-consent and disable the extension until accepted.
- Use staged (percentage) rollout for large user bases when available in the dashboard.
