# Deploy

## Rule zero

Show the built site on localhost (plus phone-width screenshots) and wait for an explicit "go". Then deploy.

## Host decision guide

| Situation | Host |
|---|---|
| Static page, global audience, free SSL, easy domains | Cloudflare (Pages, or Workers with static assets) |
| Page needs server routes (form endpoint) in the same project | Cloudflare Workers / Pages Functions, or Vercel/Netlify functions |
| Client already runs a self-hosted PaaS (e.g. Coolify on a VPS) | Deploy there as a static site or Node app; databases as separate standalone resources, not inside a docker-compose app |

## Cloudflare

```bash
npx wrangler whoami                 # confirm the account BEFORE every deploy; record it in AGENTS.md
npm run build
npx wrangler pages deploy dist --project-name <project> --branch main
# custom domain: Dashboard → project → Custom domains (apex + www)
```

- SSL/TLS mode **Full (strict)** when proxying to an origin; for Pages it's automatic.
- Add a redirect so `www` ↔ apex is single-canonical.
- Turn on "Always Use HTTPS". Add HSTS only after HTTPS works everywhere (max-age starts small, e.g. one day, then raise).
- Secrets: `npx wrangler pages secret put TURNSTILE_SECRET_KEY` (or dashboard). Never commit.

## Coolify (self-hosted)

- Static: "Static" build pack, publish dir `dist`/`out`. Node: Nixpacks or Dockerfile.
- Set the domain with `https://` in the resource's domain field so the proxy issues a Let's Encrypt certificate; DNS A/AAAA must point at the server first.
- Databases (Postgres/Redis) are created as their own standalone resources and connected via internal URL env vars.

## Post-deploy checks

```bash
curl -sI https://<domain> | head -n 20      # 200, strict-transport-security (when enabled)
curl -sI http://<domain>  | head -n 5       # 301/308 to https
curl -s  https://<domain>/sitemap.xml | head
```

Submit the sitemap in Google Search Console and Bing Webmaster Tools.

## Deploy report template (bullets, never a table)

- **What:** <project> landing page, <short change summary>
- **Where:** production, https://<domain> (also https://<preview-url>)
- **Version:** commit `<sha>` / tag `<vX.Y.Z>`
- **Checks:** Lighthouse mobile P/A/BP/SEO = <n>/<n>/<n>/<n>; form test passed; SSL valid until <date>
- **Still to do:** <DNS propagation, analytics goal, HSTS raise, legal page text from client>
