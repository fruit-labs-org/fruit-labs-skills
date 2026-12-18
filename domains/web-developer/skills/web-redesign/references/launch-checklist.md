# Launch checklist

## T-7 days
- [ ] Content freeze on the old site; final content export
- [ ] Redirect map validated offline and on staging (0 failing)
- [ ] Analytics + conversion events verified on staging
- [ ] User sign-off on staging/localhost demo (written "go")
- [ ] Backups of old site (files + DB) stored off-server

## T-1 to 2 days
- [ ] DNS TTL lowered to 300 s
- [ ] SSL plan ready for every hostname (apex, www, subdomains)
- [ ] Rollback plan written: how to point DNS/host back, who decides, within how long

## Launch
- [ ] Deploy production build (no staging `noindex`, no basic auth)
- [ ] On Cloudflare: `wrangler whoami` shows the right account before deploy
- [ ] DNS switch; certificates valid (`curl -vI https://<host>` for each)
- [ ] `python3 scripts/check_redirects.py redirects.csv --base https://<domain>` → 0 failing
- [ ] `robots.txt` correct; `/sitemap.xml` lists new canonical URLs
- [ ] Search Console: submit new sitemap; URL Inspection on home + 5 key pages
- [ ] Domain change only: Change of Address tool in Search Console (old property → new), both properties verified
- [ ] Forms, checkout, phone links tested on a real phone
- [ ] Deploy report as bullets: what, where (URL), version/commit, what's left

## Days 1–14
- [ ] Daily: Search Console Pages report (Not found 404, Redirect error), server 404 log → add missing redirects
- [ ] Watch clicks/impressions vs baseline; some fluctuation is expected during recrawl
- [ ] Raise DNS TTL back

## Day 30 and 90
- [ ] Before/after report: CWV (field), Lighthouse, axe, organic clicks, conversions, indexed pages
- [ ] Keep all redirects in place (Google: at least 180 days for domain moves; keep indefinitely if cheap)
