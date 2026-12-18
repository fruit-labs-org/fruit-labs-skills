# Records, TTLs, registrar and transfers

## Record cheat table

| Type | Name | Example value | Notes |
|---|---|---|---|
| A | `@` | `203.0.113.10` | IPv4 of the web host. RFC 5737 example IP shown. |
| AAAA | `@` | `2001:db8::10` | IPv6. Publish only if the host really serves IPv6. |
| CNAME | `www` | `<site>.host-provider.example.` | Never at the apex; never next to other records with the same name (RFC 1034 §3.6.2). |
| ALIAS/ANAME/flattened CNAME | `@` | provider target | Provider feature, not a standard type. |
| MX | `@` | `1 smtp.google.com.` | Lower number = higher priority. Target must be an A/AAAA name, not a CNAME (RFC 2181 §10.3). |
| MX (null) | `@` | `0 .` | Domain accepts no mail (RFC 7505). Pair with `v=spf1 -all`. |
| TXT (SPF) | `@` | `v=spf1 include:_spf.google.com -all` | One record only. |
| TXT (DKIM) | `<selector>._domainkey` | `v=DKIM1; k=rsa; p=MIIB...` | Values > 255 chars are split into quoted strings in one record. |
| TXT (DMARC) | `_dmarc` | `v=DMARC1; p=none; rua=mailto:dmarc@<domain>` | |
| TXT (MTA-STS) | `_mta-sts` | `v=STSv1; id=202612180900` | Plus HTTPS policy file on `mta-sts.<domain>`. |
| TXT (TLS-RPT) | `_smtp._tls` | `v=TLSRPTv1; rua=mailto:tls-reports@<domain>` | |
| CAA | `@` | `0 issue "letsencrypt.org"` | Add `issuewild` if wildcards; `iodef` for reports (RFC 8659). |
| TXT (BIMI) | `default._bimi` | `v=BIMI1; l=https://<domain>/logo.svg; a=https://<domain>/vmc.pem` | Optional. |

## TTL strategy
- Normal: 3600 s for most records; 300 s for records you are about to change.
- Lower TTLs **one old-TTL period before** a change (if the old TTL was 86400, lower it a day ahead).
- After the change is verified from outside resolvers, raise back to 3600+.
- Negative caching (NXDOMAIN) uses the SOA minimum field; a record added after a failed lookup can take that long to appear.

## Registrar hygiene checklist
- [ ] Registrar account has 2FA and a recovery email **on a different domain**
- [ ] Transfer lock (clientTransferProhibited) on
- [ ] Auto-renew on; payment method valid; renewal date in the shared calendar
- [ ] Registrant contact correct (legal owner = the business, not an employee or agency)
- [ ] WHOIS/RDAP privacy on where allowed
- [ ] DNSSEC on if the DNS host supports automatic signing; DS record at the registrar matches (`dig +dnssec <domain> SOA`, `delv <domain>`)

## Transfer runbook (registrar change)
1. Confirm the domain is > 60 days since registration or last transfer (common registry rule; verify with the registrar).
2. Export the zone from the current DNS host. If DNS hosting stays the same, nothing in DNS changes.
3. If the DNS host also changes: recreate every record at the new host; compare record by record with `dig @<new-ns> <name> <type> +short` vs `dig @<old-ns> ...`.
4. DNSSEC: either remove DS at the registrar and wait for the DS TTL before moving, or do a coordinated key roll to the new host. Never leave a DS record that the new host can't satisfy (domain goes dark for validating resolvers).
5. Unlock, request the auth/EPP code, start the transfer at the gaining registrar, approve the email.
6. Registrant (owner) changes can trigger a 60-day transfer lock under ICANN's Transfer Policy unless the opt-out was accepted. Verify current policy with the registrar before promising dates.
7. After completion: re-enable lock, auto-renew, 2FA; re-run `check_mail_dns.sh`.

## Diagnostic commands
```sh
dig +short NS <domain>
dig +trace <domain>                      # delegation path, catches wrong NS at the registry
dig @<ns> <domain> SOA +short            # serial: has the change reached this nameserver?
dig +short TXT <domain> | grep spf1
dig +short TXT _dmarc.<domain>
dig +short TXT <selector>._domainkey.<domain>
dig +short MX <domain>
dig +short CAA <domain>
nslookup -type=TXT _dmarc.<domain> 1.1.1.1   # Windows/no-dig fallback
curl -svI https://<domain> 2>&1 | grep -E 'expire date|subject:|issuer:'
```
