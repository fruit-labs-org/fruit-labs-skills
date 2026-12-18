# Sources (checked 2026-12-18)

## Verified by reading the page on 2026-12-18
- Core Web Vitals and thresholds (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at p75, mobile and desktop separately): https://web.dev/articles/vitals
- Let's Encrypt certificate lifetime reduction (renewal must be automated; 45/64-day timeline): https://letsencrypt.org/2025/12/02/from-90-to-45/

## Official docs and standards (stable references)
- TTFB guidance ("good" ≤ 0.8 s, used by `site_health_check.sh` as a warning threshold): https://web.dev/articles/ttfb
- PageSpeed Insights (field + lab data): https://pagespeed.web.dev/
- Chrome UX Report (field data): https://developer.chrome.com/docs/crux
- OWASP Top 10 (A06 Vulnerable and Outdated Components in the 2021 list; check the current edition's numbering): https://owasp.org/www-project-top-ten/
- OWASP Secure Headers Project: https://owasp.org/www-project-secure-headers/
- MDN HTTP security headers (HSTS, CSP, X-Content-Type-Options, Referrer-Policy): https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- axe-core CLI: https://github.com/dequelabs/axe-core-npm/tree/develop/packages/cli
- linkinator (link checker): https://github.com/JustinBeckwith/linkinator
- npm audit: https://docs.npmjs.com/cli/commands/npm-audit
- Composer audit: https://getcomposer.org/doc/03-cli.md#audit
- pip-audit: https://pypi.org/project/pip-audit/
- Node.js release/support schedule: https://nodejs.org/en/about/previous-releases
- PHP supported versions: https://www.php.net/supported-versions.php
- 3-2-1 backup rule (3 copies, 2 media, 1 off-site): an industry convention, not a formal standard; no single canonical URL cited.

## Not verified this session (web search quota ran out)
- Current OWASP Top 10 edition numbering (a 2025 edition was in progress; the category name "Vulnerable and Outdated Components" may have been renamed/renumbered).
- The tier numbers (hours, response times) are a practitioner template, not a standard: tune them to the team's staffing.
- Exact linkinator flags: check `npx linkinator --help` for the installed version.
