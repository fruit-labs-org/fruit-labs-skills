# Mail provider record patterns

Always copy the exact values from the provider's admin console for this tenant. The patterns below help you recognise right and wrong records; they are not a substitute for the console.

## Google Workspace
- MX: current setups use a single MX `1 smtp.google.com.` (older tenants have the five `aspmx.l.google.com` family records, which still work). Verify in Admin console → Domains.
- Verification: TXT `google-site-verification=...` at `@` (can be removed after verification only if the console says so; keeping it is harmless).
- SPF: `include:_spf.google.com`.
- DKIM: Admin console → Apps → Google Workspace → Gmail → Authenticate email → generate 2048-bit key, selector default `google` → publish TXT `google._domainkey` → **Start authentication**.
- Gmail sender guidelines and DMARC help: see sources.md.

## Microsoft 365 (Exchange Online)
- MX: `0 <domain-with-dashes>.mail.protection.outlook.com.` shown in Admin center → Settings → Domains. Microsoft has been introducing DNSSEC-capable MX targets under a new hostname for some tenants; use whatever the Domains page shows (not verified in detail here).
- Autodiscover: CNAME `autodiscover` → `autodiscover.outlook.com.`
- SPF: `include:spf.protection.outlook.com`.
- DKIM: two CNAMEs `selector1._domainkey` and `selector2._domainkey` → targets shown in Defender portal → Email authentication settings → DKIM; then **Enable**. Microsoft rotates between the two selectors.

## Zoho Mail
- MX: region-specific (`mx.zoho.com`, `mx.zoho.eu`, `mx.zoho.in`, ...) usually priorities 10/20/50. Use the region your account lives in.
- SPF: `include:zoho.com` (or the regional equivalent the console shows).
- DKIM: Mail Admin → Domains → Email configuration → DKIM → add selector, publish TXT, verify.

## Common third-party senders (pattern)
| Sender type | SPF | DKIM | Alignment trick |
|---|---|---|---|
| Newsletter / marketing | vendor `include:` (often not needed if DKIM aligned) | vendor CNAMEs `<s>._domainkey` | Custom Return-Path / bounce domain (CNAME) so SPF aligns too |
| CRM / helpdesk | vendor include | vendor CNAME or TXT | Enable "send as my domain" / domain authentication |
| Website contact form | the host's SMTP relay or transactional API | API provider DKIM | Never send as the visitor's address; send from `forms@<domain>` with Reply-To = visitor |
| Invoicing / accounting | often sends from its own domain | if it supports DKIM for your domain, enable it | Otherwise let it send as its own domain with your name |

## Microsoft 365 + Google Workspace side by side
Only one can own the MX. The other can still **send** if both are in SPF and both DKIM-sign. Count SPF lookups: two big includes leave little room for more vendors.
