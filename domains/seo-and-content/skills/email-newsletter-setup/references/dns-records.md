# DNS records for email authentication (example.com)

All values are examples. Use the exact include/selector values your ESP gives you.

## SPF (TXT at the domain in Return-Path / MAIL FROM, and at the From domain)
```
example.com.        TXT  "v=spf1 include:_spf.google.com include:_spf.esp.example.net ~all"
news.example.com.   TXT  "v=spf1 include:_spf.esp.example.net -all"
```
- One record per name. Mechanisms that cost a DNS lookup: `include`, `a`, `mx`, `ptr`, `exists`, `redirect`. Max 10 for the whole evaluation (RFC 7208 §4.6.4); nested includes count.
- `ip4:`/`ip6:` cost nothing; prefer them for your own fixed servers.
- `~all` (softfail) during rollout; `-all` once every sender is listed. Under DMARC, the DMARC policy decides the outcome anyway.
- Domains that never send mail: `v=spf1 -all` plus DMARC `p=reject`.

## DKIM (TXT or CNAME at `<selector>._domainkey.<domain>`)
```
s1._domainkey.news.example.com.  CNAME  s1.dkim.esp.example.net.
google._domainkey.example.com.   TXT    "v=DKIM1; k=rsa; p=MIIBIjANBgkqh...IDAQAB"
```
- Long keys: split into several quoted strings ≤ 255 chars inside one TXT record; the DNS host joins them.
- Rotate keys by publishing a new selector, switching signing, then removing the old selector after mail in flight has been delivered.
- Revoke a selector with `p=` empty.

## DMARC (TXT at `_dmarc.<domain>`)
Rollout path:
```
# Week 0: monitor
_dmarc.example.com.  TXT  "v=DMARC1; p=none; rua=mailto:dmarc-reports@example.com"
# After sources are fixed (typically 2-6 weeks of clean reports)
_dmarc.example.com.  TXT  "v=DMARC1; p=quarantine; rua=mailto:dmarc-reports@example.com"
# Final
_dmarc.example.com.  TXT  "v=DMARC1; p=reject; rua=mailto:dmarc-reports@example.com"
```
Tags (RFC 9989): `p` policy; `sp` subdomain policy; `np` policy for non-existent subdomains; `adkim`/`aspf` alignment `r` (relaxed, organisational domain match) or `s` (strict, exact match); `rua` aggregate reports (mailto:); `ruf` failure reports (often unsupported, privacy-sensitive); `t=y` test mode. `pct` was removed in RFC 9989.
- Reports to another domain need that domain to publish `example.com._report._dmarc.reports.example.net TXT "v=DMARC1"` (most DMARC report services do this for you).
- Aggregate reports are XML; use a DMARC report service or parser rather than reading raw XML.
- Subdomain inherits the organisational domain's policy unless it has its own record or `sp=` is set.

## Alignment in one picture
```
From: news@news.example.com            <- the domain DMARC protects
DKIM-Signature: d=news.example.com     <- aligned (strict and relaxed)
DKIM-Signature: d=esp.example.net      <- NOT aligned
Return-Path: bounce@bnc.news.example.com <- SPF aligned under relaxed (same org domain)
Return-Path: bounce@esp.example.net    <- SPF not aligned
```
DMARC passes if at least one of SPF or DKIM passes AND is aligned.

## BIMI (optional, TXT at `default._bimi.<domain>`)
```
default._bimi.example.com.  TXT  "v=BIMI1; l=https://www.example.com/bimi/logo.svg; a=https://www.example.com/bimi/vmc.pem"
```
Requires DMARC `p=quarantine` or `p=reject` on the organisational domain and subdomains, not reduced by pct; SVG Tiny PS logo; VMC (trademarked logo) or CMC certificate for broad mailbox support; self-asserted records have limited support.

## Reading headers (Gmail: ⋮ > Show original)
```
Authentication-Results: mx.google.com;
  dkim=pass header.i=@news.example.com header.s=s1;
  spf=pass smtp.mailfrom=bnc.news.example.com;
  dmarc=pass (p=QUARANTINE sp=QUARANTINE dis=NONE) header.from=news.example.com
List-Unsubscribe: <https://news.example.com/u/abc123>, <mailto:unsub@news.example.com?subject=abc123>
List-Unsubscribe-Post: List-Unsubscribe=One-Click
```
Check: `header.i`/`header.d` matches the From domain; DMARC pass; both List-Unsubscribe headers are listed in the DKIM signature's `h=` tag.

## One-click unsubscribe (RFC 8058) essentials
- `List-Unsubscribe` must contain one HTTPS URI (a mailto may be added).
- `List-Unsubscribe-Post: List-Unsubscribe=One-Click` exactly.
- The receiver sends an HTTPS POST with body `List-Unsubscribe=One-Click`; the endpoint must unsubscribe without further user interaction, cookies or redirects to a login.
- The URI should identify the recipient and list (opaque token), not expose the email address.
- Both headers must be covered by a valid DKIM signature.
