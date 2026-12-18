# Monthly SEO health checklist

Run in week 1, after the month closes. Record Pass/Fail and a link to the evidence.

## Search Console
- [ ] Manual actions: none.
- [ ] Security issues: none.
- [ ] Page indexing: indexed count vs last month; any new reason > 5% of URLs or touching key templates.
- [ ] Sitemaps: last read date recent, no fetch errors, submitted vs indexed gap stable.
- [ ] Core Web Vitals: mobile and desktop "Good" URL share; new poor groups.
- [ ] Enhancements (Breadcrumbs, Products, Videos, etc.): new errors.
- [ ] Performance: clicks, impressions, CTR, position (total / brand / non-brand); top gaining and losing pages and queries.
- [ ] AI features: note what Search Console shows for AI Overviews / AI Mode (query groups, impression share) if available for the property.
- [ ] Crawl stats (Settings): response time and 5xx share spikes.

## Site
- [ ] robots.txt unchanged (diff against last month's copy).
- [ ] Key templates: no `noindex`, canonical correct (`onpage_check.py` from `web-seo-audit` on saved HTML).
- [ ] 404s with external links or traffic redirected.
- [ ] Redirects from past migrations still in place.
- [ ] HTTPS certificate and domain expiry dates > 30 days away.
- [ ] New pages published this month: indexed? (URL Inspection sample)

## GA4
- [ ] Organic Search sessions, engaged sessions, key events, by landing page.
- [ ] Tracking sanity: key events still fire; no sudden "(not set)" or self-referral spikes; consent changes noted.
- [ ] AI assistant referrals (see `llms-txt-ai-search-visibility` for the channel definition).

## External
- [ ] Google Search Status Dashboard: ranking updates and incidents in the month, with start and end dates.
- [ ] Search Central updates log / blog: changes to features the site uses (structured data, reports).
- [ ] Competitor or SERP changes on the tracked set (new features, AI Overviews appearing).

## Change log
- [ ] All shipped changes logged with review dates; due reviews completed.
