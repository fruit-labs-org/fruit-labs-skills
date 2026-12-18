# Ops and security

## Revalidation (Next.js 16)

```ts
// app/api/revalidate/route.ts  — called by the CMS afterChange hook
import { revalidateTag, revalidatePath } from "next/cache";
export async function POST(req: Request) {
  if (req.headers.get("x-revalidate-secret") !== process.env.REVALIDATE_SECRET) return new Response(null, { status: 401 });
  const { tag, path } = await req.json();
  if (tag) revalidateTag(tag, "max");   // Next 16: second arg (cacheLife profile) required for SWR
  if (path) revalidatePath(path);
  return Response.json({ ok: true });
}
```

With Payload inside the same Next app you can call `revalidateTag` directly in the hook. Tag fetches/cached functions as `posts`, `post:<slug>`.
Inside Server Actions where the editor must see their own change immediately, use `updateTag()`.

## Media storage

- Payload: official storage adapters (S3-compatible covers Cloudflare R2). Strapi: upload provider for S3. WordPress: offload plugin or host-level object storage.
- Serve via CDN; set long cache headers on hashed/immutable files.
- Validate MIME type and size server-side. Don't accept SVG from untrusted users (script injection) unless sanitised.

## Backups

- Postgres: nightly `pg_dump -Fc` to off-server storage, keep 7 daily + 4 weekly (agree retention with client). Coolify standalone Postgres resources have scheduled backup settings to S3-compatible storage — enable and test.
- Media bucket: enable versioning or a lifecycle copy.
- Restore test before launch: `pg_restore -d <scratch_db> <dump>` then count rows.

## WordPress hardening checklist

- Keep core, themes, plugins updated (auto-updates for minor/security). Remove unused plugins/themes.
- `define('DISALLOW_FILE_EDIT', true);` in `wp-config.php`. Unique salts. DB user with least privilege.
- Login protection: rate limit, 2FA plugin, no `admin` username. Consider limiting `/wp-admin` by WAF rules.
- Disable XML-RPC if unused. Hide user enumeration (`/?author=1`, REST `/wp/v2/users` for anonymous).
- Caching: page cache + object cache; image optimisation; CDN.

## Migration recipe (any → any)

1. Export source (WP: WXR or REST API; others: API/DB dump). Inventory: count posts, pages, media, authors, categories.
2. Write an idempotent import script (upsert by source ID) that maps fields and converts rich text to the target format; re-host images and rewrite URLs in bodies.
3. Dry run into a local DB; compare counts and spot-check 10 random posts visually.
4. Build the 301 map old URL → new URL (keep slugs identical where possible).
5. Freeze content on the old CMS, final import, switch DNS, monitor 404s in logs/Search Console for 2 weeks.

## Admin security (OWASP Top 10 2025 lens)

- A01 Broken Access Control: deny by default; test as anonymous, Author, Editor.
- A02 Security Misconfiguration: no default credentials, debug off in production, admin not indexed, CORS restricted to known origins.
- A03 Software Supply Chain Failures: lockfile committed, Renovate/Dependabot, review new plugins/packages.
- A07 Authentication Failures: rate limit, MFA where supported, secure cookie flags.
