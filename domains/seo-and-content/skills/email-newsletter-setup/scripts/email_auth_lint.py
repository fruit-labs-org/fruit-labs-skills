#!/usr/bin/env python3
"""Offline linter for SPF, DKIM and DMARC TXT record values. Standard library only.

It never queries DNS and never sends mail. Paste the record values you got from
`dig` (or from your DNS host / ESP setup screen), or put them in a file.

Usage:
  python3 email_auth_lint.py --domain example.com --print-commands [--selector s1]
  python3 email_auth_lint.py --spf "v=spf1 include:_spf.example.net -all" \
      --dmarc "v=DMARC1; p=none; rua=mailto:dmarc@example.com" \
      --dkim "v=DKIM1; k=rsa; p=MIIBIjANBg..."
  python3 email_auth_lint.py --file records.txt
      (lines: `spf: <value>`, `dmarc: <value>`, `dkim: <value>`; repeat `spf:` to
       simulate several SPF records on one name; `#` starts a comment)

Exit: 0 no errors, 1 errors found, 2 usage error.
Limits: counts SPF DNS-lookup terms in THIS record only; nested includes must be
checked by resolving them (the 10-lookup limit in RFC 7208 counts the whole tree).
"""
import argparse
import base64
import binascii
import re
import sys

LOOKUP_TERMS = ("include:", "a", "a:", "a/", "mx", "mx:", "mx/", "ptr", "ptr:", "exists:", "redirect=")


def lint_spf(records):
    out = []
    if not records:
        return out
    if len(records) > 1:
        out.append(("ERROR", "SPF", f"{len(records)} SPF records on one name: receivers return permerror; merge into one"))
    for rec in records:
        r = rec.strip().strip('"')
        terms = r.split()
        if not terms or terms[0].lower() != "v=spf1":
            out.append(("ERROR", "SPF", "must start with 'v=spf1'"))
            continue
        lookups = 0
        for t in terms[1:]:
            q = t.lstrip("+-~?").lower()
            if q in ("a", "mx", "ptr") or q.startswith(LOOKUP_TERMS):
                lookups += 1
            if q.startswith("ptr"):
                out.append(("WARN", "SPF", "'ptr' is discouraged by RFC 7208 (slow, unreliable)"))
        level = "ERROR" if lookups > 10 else ("WARN" if lookups > 8 else "OK")
        out.append((level, "SPF", f"{lookups} DNS-lookup terms in this record (limit 10 for the whole tree, incl. nested includes)"))
        alls = [t for t in terms if t.lstrip("+-~?").lower() == "all"]
        has_redirect = any(t.lower().startswith("redirect=") for t in terms)
        if not alls and not has_redirect:
            out.append(("WARN", "SPF", "no 'all' mechanism: unlisted senders get neutral; end with '~all' or '-all'"))
        for t in alls:
            if t in ("all", "+all"):
                out.append(("ERROR", "SPF", "'+all' authorises the whole internet to send as you"))
            elif t == "?all":
                out.append(("WARN", "SPF", "'?all' is neutral; use '~all' while testing, '-all' when complete"))
            else:
                out.append(("OK", "SPF", f"ends with {t}"))
        if len(r) > 255:
            out.append(("WARN", "SPF", f"{len(r)} chars: publish as multiple quoted strings of <=255 chars in one TXT record"))
    return out


def parse_tags(rec):
    tags = {}
    for part in rec.strip().strip('"').split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            tags[k.strip().lower()] = v.strip()
    return tags


def lint_dmarc(rec):
    out = []
    if rec is None:
        return out
    r = rec.strip().strip('"')
    if not r.startswith("v=DMARC1"):
        out.append(("ERROR", "DMARC", "must start with 'v=DMARC1' (case-sensitive)"))
    t = parse_tags(r)
    p = t.get("p", "").lower()
    if p not in ("none", "quarantine", "reject"):
        out.append(("ERROR", "DMARC", f"p= missing or invalid ({p!r}); bulk senders need at least p=none"))
    else:
        note = {"none": "monitoring only: meets Gmail/Yahoo/Outlook bulk-sender minimum; plan to move to quarantine/reject",
                "quarantine": "enforcement (BIMI-eligible if pct is 100 / absent)",
                "reject": "full enforcement (BIMI-eligible if pct is 100 / absent)"}[p]
        out.append(("OK", "DMARC", f"p={p}: {note}"))
    if "rua" not in t:
        out.append(("WARN", "DMARC", "no rua= aggregate report address: you'll be blind to failures"))
    else:
        bad = [u for u in t["rua"].split(",") if not u.strip().lower().startswith("mailto:")]
        if bad:
            out.append(("ERROR", "DMARC", f"rua entries must be mailto: URIs: {bad}"))
        else:
            out.append(("OK", "DMARC", "rua set (external report domains need an authorisation record at <domain>._report._dmarc.<their-domain>)"))
    if "pct" in t:
        out.append(("WARN", "DMARC", "pct= was removed in RFC 9989 (DMARCbis, 2026); receivers may ignore it. Use t=y for testing instead"))
        if t["pct"] != "100" and p in ("quarantine", "reject"):
            out.append(("WARN", "DMARC", "pct<100 is not accepted for BIMI"))
    for k in ("adkim", "aspf"):
        if k in t and t[k] not in ("r", "s"):
            out.append(("ERROR", "DMARC", f"{k}= must be r or s"))
    for k in ("sp", "np"):
        if k in t and t[k].lower() not in ("none", "quarantine", "reject"):
            out.append(("ERROR", "DMARC", f"{k}= must be none|quarantine|reject"))
    return out


def der_len(b, i):
    n = b[i]
    i += 1
    if n < 0x80:
        return n, i
    k = n & 0x7F
    return int.from_bytes(b[i:i + k], "big"), i + k


def rsa_bits_from_spki(der):
    """Return RSA modulus size in bits from a SubjectPublicKeyInfo or PKCS#1 key, or None."""
    try:
        def seq_body(b, i):
            assert b[i] == 0x30
            ln, j = der_len(b, i + 1)
            return j, j + ln
        start, end = seq_body(der, 0)
        if der[start] == 0x02:  # PKCS#1 RSAPublicKey: SEQUENCE { INTEGER n, INTEGER e }
            ln, j = der_len(der, start + 1)
            mod = der[j:j + ln].lstrip(b"\x00")
            return len(mod) * 8
        a_start, a_end = seq_body(der, start)  # AlgorithmIdentifier
        i = a_end
        assert der[i] == 0x03  # BIT STRING
        ln, j = der_len(der, i + 1)
        inner = der[j + 1:j + ln]  # skip unused-bits byte
        s, _ = seq_body(inner, 0)
        assert inner[s] == 0x02
        ln, j = der_len(inner, s + 1)
        mod = inner[j:j + ln].lstrip(b"\x00")
        return len(mod) * 8
    except (AssertionError, IndexError):
        return None


def lint_dkim(rec):
    out = []
    if rec is None:
        return out
    t = parse_tags(rec)
    if t.get("v", "DKIM1") != "DKIM1":
        out.append(("ERROR", "DKIM", "v= must be DKIM1 if present"))
    k = t.get("k", "rsa").lower()
    p = re.sub(r"\s+", "", t.get("p", ""))
    if not p:
        out.append(("ERROR", "DKIM", "p= empty: this selector's key is revoked"))
        return out
    try:
        der = base64.b64decode(p, validate=True)
    except (binascii.Error, ValueError):
        out.append(("ERROR", "DKIM", "p= is not valid base64 (check for quotes split mid-key)"))
        return out
    if k == "rsa":
        bits = rsa_bits_from_spki(der)
        if bits is None:
            out.append(("WARN", "DKIM", "could not parse RSA key structure"))
        elif bits < 1024:
            out.append(("ERROR", "DKIM", f"RSA {bits}-bit: below the 1024-bit minimum (Gmail, Yahoo)"))
        elif bits < 2048:
            out.append(("WARN", "DKIM", f"RSA {bits}-bit: meets minimum; Google recommends 2048 if your provider supports it"))
        else:
            out.append(("OK", "DKIM", f"RSA {bits}-bit key"))
    elif k == "ed25519":
        out.append(("WARN", "DKIM", "ed25519 key: also publish an RSA selector, receiver support varies"))
    if t.get("t", "") and "y" in t["t"].split(":"):
        out.append(("WARN", "DKIM", "t=y testing flag set: remove when live"))
    return out


def print_commands(domain, selectors):
    print("# Read-only DNS lookups to run yourself (dig ships with macOS/Linux; or use your DNS host's UI):")
    print(f"dig +short TXT {domain}                      # SPF lives here (v=spf1 ...)")
    print(f"dig +short TXT _dmarc.{domain}               # DMARC policy")
    for s in selectors or ["<selector>"]:
        print(f"dig +short TXT {s}._domainkey.{domain}       # DKIM key for selector '{s}' (ask your ESP for the selector)")
    print(f"dig +short TXT default._bimi.{domain}        # BIMI (optional)")
    print(f"dig +short MX {domain}                       # inbound mail hosts")
    print("# For a sending IP, reverse DNS must resolve to a hostname that resolves back to the same IP:")
    print("dig +short -x <sending-ip>  ;  dig +short A <hostname-from-ptr>")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--domain")
    ap.add_argument("--selector", action="append")
    ap.add_argument("--print-commands", action="store_true")
    ap.add_argument("--spf", action="append")
    ap.add_argument("--dmarc")
    ap.add_argument("--dkim")
    ap.add_argument("--file")
    a = ap.parse_args()

    spf, dmarc, dkim = list(a.spf or []), a.dmarc, a.dkim
    if a.file:
        try:
            with open(a.file, encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if not line or line.startswith("#") or ":" not in line:
                        continue
                    key, val = line.split(":", 1)
                    key, val = key.strip().lower(), val.strip()
                    if key == "spf":
                        spf.append(val)
                    elif key == "dmarc":
                        dmarc = val
                    elif key == "dkim":
                        dkim = val
        except OSError as e:
            print(f"ERROR: {e}", file=sys.stderr)
            return 2

    if a.print_commands:
        if not a.domain:
            print("--print-commands needs --domain", file=sys.stderr)
            return 2
        print_commands(a.domain, a.selector)
        if not (spf or dmarc or dkim):
            return 0
    if not (spf or dmarc or dkim):
        ap.print_help()
        return 2

    results = lint_spf(spf) + lint_dmarc(dmarc) + lint_dkim(dkim)
    for level, area, msg in results:
        print(f"[{level:5}] {area}: {msg}")
    return 1 if any(r[0] == "ERROR" for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
