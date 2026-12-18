# DNS: records, cut-over, email, hardening

## Record cheat sheet
| Record | Use | Notes |
|---|---|---|
| A / AAAA | name → IPv4 / IPv6 | Add AAAA only if the host really serves IPv6. |
| CNAME | name → another name | Not allowed at the zone apex under standard DNS. Use the provider's apex flattening/ALIAS. |
| MX | mail servers | Never touch these during a web move unless you are moving email. |
| TXT | SPF, DMARC, domain verifications | **One** SPF record per name (`v=spf1 … -all` or `~all`). SPF allows at most 10 DNS lookups. |
| CNAME/TXT `selector._domainkey` | DKIM | Comes from the mail provider. |
| TXT `_dmarc` | DMARC | Start with `p=none; rua=mailto:<reports-address>`, then move to quarantine or reject. |
| CAA | which CAs may issue | `0 issue "<ca-domain>"`; add `issuewild` if needed. |
| NS | delegation | Changed at the **registrar**. Propagation follows the parent zone's TTL, often up to 48 h. |

## Zero-downtime cut-over plan
1. **Export the current zone** to a file. Use the provider's export, or `dig` each name, including `MX`, `TXT`, `_dmarc`, `*._domainkey` and `www`.
2. **Lower the TTL** of the records that will change to 300 s, and wait for **the old TTL** to pass.
3. **Prepare the target:** add the custom domain on the new platform and make sure the certificate is issued (or will be issued through an HTTP/DNS challenge that works after the switch).
4. **Switch:**
   - Change the A/AAAA/CNAME records.
   - If you're moving nameservers: recreate **all** records at the new DNS host first, compare them against the export, then change the NS at the registrar.
5. **Verify:**
   - `dig +short <name> @1.1.1.1`, `@8.8.8.8`, and the new authoritative server (`dig +short <name> @<ns>`)
   - `curl -sI https://<name>`
   - send a test email in and out
6. **Keep the old host serving** for 24–48 h, then raise the TTL back (3600 s or more).
7. **Rollback:** point the records back. A low TTL keeps the rollback fast.

## DNSSEC
- Turn it on at the DNS host, then add the **DS record at the registrar**.
- When moving DNS providers, **remove the DS at the registrar first** and wait for its TTL to expire. Then move, then re-enable it. A stale DS record makes the domain fail to resolve on validating resolvers.

## Common traps
- **Proxied (orange-cloud) records** hide the origin IP and terminate TLS at the edge. The origin still needs a valid certificate. Use "Full (strict)" mode, never "Flexible".
- **Wildcards** don't cover the apex, and a wildcard certificate doesn't cover deeper levels (`*.a.com` doesn't match `x.y.a.com`).
- **Stale verification TXT records** pile up. Keep the ones still in use, and note what each one is for.
- **Registrar lock and 2FA:** turn on registrar lock and 2FA. Domain hijack bypasses every other control.
