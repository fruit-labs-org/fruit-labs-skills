# Sources (checked 2026-12-18)

- web.dev, how the Core Web Vitals thresholds were defined (LCP 2.5/4 s, INP 200/500 ms, CLS 0.1/0.25, p75): https://web.dev/articles/defining-core-web-vitals-thresholds
- web.dev, Optimize LCP: https://web.dev/articles/optimize-lcp
- web.dev, Optimize INP: https://web.dev/articles/optimize-inp
- web.dev, Optimize CLS: https://web.dev/articles/optimize-cls
- Chrome UX Report (CrUX) docs: https://developer.chrome.com/docs/crux
- OWASP HTTP Headers Cheat Sheet (recommended values, X-XSS-Protection guidance, headers to remove): https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html
- OWASP Secure Headers Project: https://owasp.org/www-project-secure-headers/
- MDN Strict-Transport-Security: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security
- HSTS preload list requirements and removal: https://hstspreload.org/ and https://hstspreload.org/removal/
- RFC 6797 (HSTS): https://datatracker.ietf.org/doc/html/rfc6797
- Let's Encrypt, from 90 to 45 days: https://letsencrypt.org/2025/12/02/from-90-to-45.html
- Let's Encrypt, certificate lifetime plans: https://letsencrypt.org/docs/cert-lifetimes/
- Let's Encrypt, CAA: https://letsencrypt.org/docs/caa/
- RFC 8659 (CAA): https://datatracker.ietf.org/doc/html/rfc8659
- web.dev, request a review for a hacked site: https://web.dev/articles/request-a-review
- Google Search Console Security issues report: https://support.google.com/webmasters/answer/9044101
- Cloudflare Workers static assets: https://developers.cloudflare.com/workers/static-assets/

## Not independently verified
- The TTFB target of about 0.8 s is web.dev guidance used as a rule of thumb, not a Core Web Vital.
- The exact `_headers` file support on Workers static assets: check the current Cloudflare docs for your setup.
- The WP-CLI checksum commands are standard WP-CLI. Confirm that the plugin checksum coverage applies to plugins from the WordPress.org directory only.
