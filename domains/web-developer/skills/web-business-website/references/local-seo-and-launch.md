# Local SEO and launch

## LocalBusiness JSON-LD template

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "<Business Name>",
  "url": "https://<domain>/",
  "logo": "https://<domain>/logo.png",
  "image": "https://<domain>/og.jpg",
  "telephone": "<+country-number>",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "<street>", "addressLocality": "<city>",
    "postalCode": "<code>", "addressCountry": "<ISO-2>"
  },
  "openingHoursSpecification": [{
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"],
    "opens": "09:00", "closes": "18:00"
  }],
  "sameAs": ["<profile-url-1>", "<profile-url-2>"]
}
</script>
```

Use the most specific `@type` (e.g. `Dentist`, `LegalService`, `AutoRepair`). Only mark up what is visible on the page.

## On-page per page

- Title: `<Service> in <City> | <Brand>` (≤ 60 chars). Description ≤ 160 chars with a reason to click.
- H1 matches intent; one H1.
- Internal links between services and contact.
- Google Business Profile: same NAP, website URL = canonical home URL.

## Security headers (set at host/CDN or framework config)

```
Content-Security-Policy: default-src 'self'; script-src 'self' https://challenges.cloudflare.com; frame-src https://challenges.cloudflare.com; img-src 'self' data:; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'; base-uri 'self'; form-action 'self'
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=()
Strict-Transport-Security: max-age=31536000; includeSubDomains   # only after HTTPS works on every subdomain
```

Adjust CSP for analytics domains you actually use. Test in report-only mode first (`Content-Security-Policy-Report-Only`).

## DNS / SSL launch checklist

1. Export the current DNS zone (keep a copy in the project, not in the public repo if it reveals internal hosts).
2. Lower TTL on records you will change to 300 s a day before.
3. Change only web records (A/AAAA/CNAME for apex and `www`). Leave MX, SPF, DKIM, DMARC, verification TXT records as they are.
4. Cloudflare: `npx wrangler whoami` first; confirm the zone is on the intended account.
5. Coolify/VPS: DNS points at the server, domain set with `https://` so a Let's Encrypt cert is issued; database is a standalone resource.
6. Verify cert (`curl -vI https://<domain> 2>&1 | grep -i 'expire\|subject'`), redirects, and `dig MX <domain> +short` unchanged.
7. Submit sitemap to Search Console; request indexing of home.
8. Bulleted deploy report.
