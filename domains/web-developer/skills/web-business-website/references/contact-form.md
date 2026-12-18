# Contact form: complete server pattern

## Table (Postgres)

```sql
create table contact_submissions (
  id          bigint generated always as identity primary key,
  created_at  timestamptz not null default now(),
  name        text not null check (length(name) <= 100),
  email       text not null check (length(email) <= 254),
  phone       text check (length(phone) <= 40),
  message     text not null check (length(message) <= 5000),
  ip_hash     text,              -- hash, not the raw IP, to limit personal data
  status      text not null default 'new'
);
create index on contact_submissions (created_at desc);
```

Retention: delete or anonymise after the period stated in the privacy notice (e.g. a scheduled job).

## Next.js 16 Route Handler (`app/api/contact/route.ts`)

```ts
import { z } from "zod";

const Schema = z.object({
  name: z.string().trim().min(1).max(100),
  email: z.string().trim().email().max(254),
  phone: z.string().trim().max(40).optional().or(z.literal("")),
  message: z.string().trim().min(10).max(5000),
  company_website: z.string().max(0).optional(),          // honeypot: must be empty
  "cf-turnstile-response": z.string().min(1).max(2048),
});

async function verifyTurnstile(token: string, ip?: string) {
  const body = new URLSearchParams({ secret: process.env.TURNSTILE_SECRET_KEY!, response: token });
  if (ip) body.set("remoteip", ip);
  const r = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", { method: "POST", body });
  const data = await r.json();
  return data.success === true;
}

export async function POST(req: Request) {
  const form = Object.fromEntries(await req.formData());
  const parsed = Schema.safeParse(form);
  if (!parsed.success) return Response.json({ ok: false, errors: parsed.error.flatten().fieldErrors }, { status: 400 });
  if (parsed.data.company_website) return Response.json({ ok: true });   // bot: pretend success
  const ip = req.headers.get("cf-connecting-ip") ?? req.headers.get("x-forwarded-for")?.split(",")[0]?.trim();
  if (!(await verifyTurnstile(parsed.data["cf-turnstile-response"], ip))) {
    return Response.json({ ok: false, errors: { form: ["Verification failed, please retry."] } }, { status: 400 });
  }
  // await rateLimit(ip)  -> 429 if exceeded (KV/Redis counter, e.g. 5 per 10 min)
  // await db.insert(...) parameterised query only
  // await sendEmail({ from: `Website <forms@${DOMAIN}>`, to: process.env.CONTACT_TO, replyTo: parsed.data.email,
  //                   subject: `New enquiry from ${parsed.data.name}`, text: plainTextBody })  // text, or HTML-escaped
  return Response.json({ ok: true });
}
```

Notes:
- Read the client IP from the header your proxy sets (`cf-connecting-ip` behind Cloudflare). Don't trust `x-forwarded-for` from the open internet if no proxy strips it.
- Strip CR/LF from anything that goes into a header (subject line).
- Prefer a plain-text email body; if HTML, escape all fields.

## Astro 6

Use an Astro Action or an API endpoint (`src/pages/api/contact.ts` with `export const prerender = false`) and a server adapter (`@astrojs/cloudflare`, `@astrojs/node`). Same logic as above.

## Client behaviour

```html
<form method="post" action="/api/contact" novalidate>
  <label for="name">Name</label><input id="name" name="name" autocomplete="name" required>
  …
  <div class="hp" aria-hidden="true"><label>Website<input name="company_website" tabindex="-1" autocomplete="off"></label></div>
  <div class="cf-turnstile" data-sitekey="<PUBLIC_TURNSTILE_SITE_KEY>"></div>
  <button type="submit"><span class="spinner" hidden></span>Send message</button>
  <p role="status" aria-live="polite"></p>
</form>
```

- On submit: disable button, show spinner, `fetch` with `FormData`, then show the result in the status region; focus the first invalid field on error.
- Hide the honeypot with CSS off-screen, not `display:none` only (some bots skip hidden fields; either works, off-screen catches more).
- Field `autocomplete` tokens help WCAG 1.3.5 (Identify Input Purpose) and 3.3.7 (Redundant Entry).

## Email authentication DNS (values come from the provider)

| Record | Example |
|---|---|
| SPF (one TXT at apex) | `v=spf1 include:<mail-host> include:<transactional-provider> ~all` |
| DKIM | `<selector>._domainkey` CNAME/TXT from provider |
| DMARC | `_dmarc` TXT `v=DMARC1; p=none; rua=mailto:<reports-address>` → later `p=quarantine` |

Check: send a test to Gmail, "Show original" → SPF PASS, DKIM PASS, DMARC PASS.
