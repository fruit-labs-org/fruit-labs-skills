#!/usr/bin/env bash
# check_mail_dns.sh - READ-ONLY audit of a domain's web + mail DNS (dig queries, one HTTPS GET).
#
#   check_mail_dns.sh example.com [dkim-selector ...]
#   check_mail_dns.sh example.com google selector1 selector2
#
# Checks: NS, SOA, A/AAAA (apex + www), CAA, MX (+ null MX), SPF (single record, recursive DNS-lookup
# count vs the RFC 7208 limit of 10, ending in -all/~all), DMARC (p=, rua=, pct), DKIM key size for the
# given selectors (or a list of common ones), MTA-STS (TXT + policy file), TLS-RPT, BIMI, and HTTPS
# certificate expiry. Prints PASS / WARN / FAIL / INFO lines. Exit 1 if any FAIL, else 0.
# Optional env: RESOLVER=1.1.1.1 to query a specific public resolver (default: system resolver).

set -u
export LC_ALL=C
D=${1:-}; [ -n "$D" ] || { echo "usage: $0 domain [dkim-selector ...]" >&2; exit 2; }
shift
D=$(printf '%s' "$D" | tr 'A-Z' 'a-z' | sed -e 's#^https\?://##' -e 's#/.*##' -e 's/\.$//')
case "$D" in *[!a-z0-9.-]*|"") echo "invalid domain: $D" >&2; exit 2 ;; esac
command -v dig >/dev/null 2>&1 || { echo "dig not found (bind-utils / dnsutils)" >&2; exit 2; }
AT=""; [ -n "${RESOLVER:-}" ] && AT="@$RESOLVER"
FAILS=0; WARNS=0
pass() { printf 'PASS  %s\n' "$*"; }
warn() { printf 'WARN  %s\n' "$*"; WARNS=$((WARNS+1)); }
fail() { printf 'FAIL  %s\n' "$*"; FAILS=$((FAILS+1)); }
info() { printf 'INFO  %s\n' "$*"; }
q() { dig $AT +short +time=3 +tries=2 "$2" "$1" 2>/dev/null; }          # q name type
txt() { q "$1" TXT | sed -e 's/" "//g' -e 's/^"//' -e 's/"$//'; }   # joins split TXT strings

echo "== $D  ($(date -u +%Y-%m-%dT%H:%MZ))"

# --- Delegation ---------------------------------------------------------------
NS=$(q "$D" NS)
if [ -n "$NS" ]; then pass "NS: $(echo $NS)"; [ "$(echo "$NS" | wc -l)" -ge 2 ] || warn "only one nameserver"
else fail "no NS records (domain not delegated or typo)"; fi
SOA=$(q "$D" SOA); [ -n "$SOA" ] && info "SOA: $SOA"

# --- Web ----------------------------------------------------------------------
for h in "$D" "www.$D"; do
  A=$(q "$h" A | grep -E '^[0-9.]+$'); AAAA=$(q "$h" AAAA | grep ':'); C=$(q "$h" CNAME)
  if [ -n "$A$AAAA" ]; then info "$h A: $(echo $A) AAAA: $(echo ${AAAA:--})${C:+ (via CNAME $C)}"
  else warn "$h has no A/AAAA"; fi
done
CAA=$(q "$D" CAA)
if [ -n "$CAA" ]; then pass "CAA: $(echo "$CAA" | tr '\n' ';')"
  echo "$CAA" | grep -q 'letsencrypt.org' || info "CAA does not list letsencrypt.org: fine only if another CA issues your certs"
else info "no CAA (any CA may issue; add CAA to restrict, RFC 8659)"; fi

# --- MX -----------------------------------------------------------------------
MX=$(q "$D" MX)
if [ "$(echo "$MX" | tr -d ' ')" = "0." ]; then info "null MX (RFC 7505): domain receives no mail"; NULLMX=1
elif [ -n "$MX" ]; then pass "MX: $(echo "$MX" | sort -n | tr '\n' ';')"; NULLMX=0
  for host in $(echo "$MX" | awk '{print $2}'); do
    [ -n "$(q "$host" A)$(q "$host" AAAA)" ] || fail "MX host $host does not resolve"
    [ -n "$(q "$host" CNAME)" ] && fail "MX host $host is a CNAME (RFC 2181 10.3)"
  done
else warn "no MX: mail to @$D will fail (publish MX, or a null MX '0 .' if it never receives mail)"; NULLMX=0; fi

# --- SPF ----------------------------------------------------------------------
LOOKUPS=0; VOIDS=0
spf_count() { # domain depth
  local dom=$1 depth=$2 rec term tgt
  [ "$depth" -gt 10 ] && return 0
  rec=$(txt "$dom" | grep -i '^v=spf1' | head -n 1)
  [ -z "$rec" ] && { VOIDS=$((VOIDS+1)); return 0; }
  for term in $rec; do
    term=${term#[+~?-]}
    case "$(printf '%s' "$term" | tr 'A-Z' 'a-z')" in
      include:*) LOOKUPS=$((LOOKUPS+1)); tgt=${term#*:}; spf_count "$tgt" $((depth+1)) ;;
      redirect=*) LOOKUPS=$((LOOKUPS+1)); tgt=${term#*=}; spf_count "$tgt" $((depth+1)) ;;
      a|a:*|a/*|mx|mx:*|mx/*|ptr|ptr:*|exists:*) LOOKUPS=$((LOOKUPS+1)) ;;
    esac
  done
}
SPF=$(txt "$D" | grep -i '^v=spf1')
NSPF=$(printf '%s' "$SPF" | grep -c . )
if [ "$NSPF" -eq 0 ]; then
  [ "${NULLMX:-0}" = 1 ] && warn "no SPF: publish 'v=spf1 -all' for a domain that sends no mail" || fail "no SPF record"
elif [ "$NSPF" -gt 1 ]; then fail "$NSPF SPF records (must be exactly one, RFC 7208 3.2 -> permerror)"
else
  pass "SPF: $SPF"
  spf_count "$D" 0
  if [ "$LOOKUPS" -gt 10 ]; then fail "SPF needs $LOOKUPS DNS lookups (limit 10, RFC 7208 4.6.4 -> permerror)"
  elif [ "$LOOKUPS" -ge 8 ]; then warn "SPF uses $LOOKUPS/10 lookups (little headroom)"
  else pass "SPF DNS lookups: $LOOKUPS/10"; fi
  [ "$VOIDS" -gt 2 ] && warn "SPF has $VOIDS includes with no SPF record (void lookup limit is 2)"
  case "$SPF" in *" -all"*|*" ~all"*) pass "SPF ends with an explicit -all/~all" ;;
    *"+all"*) fail "SPF uses +all (anyone may send as $D)" ;;
    *"?all"*) warn "SPF ?all is neutral: protects nothing" ;;
    *redirect=*) info "SPF ends in redirect=" ;;
    *) warn "SPF has no all mechanism" ;; esac
fi

# --- DMARC --------------------------------------------------------------------
DM=$(txt "_dmarc.$D" | grep -i '^v=DMARC1')
if [ -z "$DM" ]; then fail "no DMARC record at _dmarc.$D (bulk senders need at least p=none)"
else
  pass "DMARC: $DM"
  P=$(printf '%s' "$DM" | tr 'A-Z' 'a-z' | tr -d ' ' | tr ';' '\n' | sed -n 's/^p=//p')
  case "$P" in reject) pass "DMARC policy reject (full enforcement)";;
    quarantine) pass "DMARC policy quarantine (enforcing; move to reject when reports are clean)";;
    none) warn "DMARC p=none: monitoring only; plan quarantine -> reject";;
    *) fail "DMARC has no valid p= tag";; esac
  printf '%s' "$DM" | grep -qi 'rua=' && pass "DMARC aggregate reports (rua) configured" || warn "no rua=: you get no reports, so you cannot safely tighten the policy"
  printf '%s' "$DM" | grep -qiE 'pct=([0-9]|[1-9][0-9])(;|$| )' && info "pct below 100 is set (tag removed in RFC 9989; partial enforcement)"
fi

# --- DKIM ---------------------------------------------------------------------
SELS="$*"; [ -n "$SELS" ] || SELS="google selector1 selector2 default k1 k2 s1 s2 dkim mail zmail smtp mandrill"
FOUND=0
if [ -n "$(txt "zz-probe-$$._domainkey.$D")" ]; then
  if [ -z "$*" ]; then info "wildcard *._domainkey record: guessing selectors is meaningless; pass the real selector"; SELS=""; FOUND=1
  else info "wildcard *._domainkey record present: only the selectors you passed are checked"; fi
fi
for s in $SELS; do
  R=$(txt "$s._domainkey.$D"); [ -z "$R" ] && R=$(q "$s._domainkey.$D" CNAME)
  [ -z "$R" ] && continue
  FOUND=1
  KEY=$(printf '%s' "$R" | tr -d ' ' | tr ';' '\n' | sed -n 's/^p=//p' | head -n 1)
  if [ -z "$KEY" ] && printf '%s' "$R" | grep -q '\.$'; then info "DKIM $s: CNAME to provider ($R)"; continue; fi
  [ -z "$KEY" ] && { warn "DKIM $s: empty p= (revoked key)"; continue; }
  BITS=""
  if command -v openssl >/dev/null 2>&1; then
    BITS=$(printf -- '-----BEGIN PUBLIC KEY-----\n%s\n-----END PUBLIC KEY-----\n' "$(printf '%s' "$KEY" | fold -w 64)" \
      | openssl pkey -pubin -noout -text 2>/dev/null | sed -n 's/.*(\([0-9]*\) bit).*/\1/p' | head -n 1)
  fi
  printf '%s' "$R" | grep -qi 'k=ed25519' && { pass "DKIM $s: ed25519 key"; continue; }
  if [ -z "$BITS" ]; then info "DKIM $s: key found (size not decoded)"
  elif [ "$BITS" -ge 2048 ]; then pass "DKIM $s: RSA $BITS-bit"
  elif [ "$BITS" -ge 1024 ]; then warn "DKIM $s: RSA $BITS-bit (works; rotate to 2048)"
  else fail "DKIM $s: RSA $BITS-bit (below 1024, RFC 8301)"; fi
done
[ "$FOUND" = 1 ] || warn "no DKIM key found for selectors: $SELS (pass your provider's selector as an argument)"

# --- Transport security and brand ------------------------------------------------
STS=$(txt "_mta-sts.$D" | grep -i '^v=STSv1')
if [ -n "$STS" ]; then pass "MTA-STS TXT: $STS"
  if command -v curl >/dev/null 2>&1; then
    POL=$(curl -fsS --max-time 10 "https://mta-sts.$D/.well-known/mta-sts.txt" 2>/dev/null)
    if [ -n "$POL" ]; then pass "MTA-STS policy: $(echo $POL)"
      echo "$POL" | grep -q 'mode: *enforce' || info "MTA-STS mode is not enforce yet"
    else fail "MTA-STS TXT exists but https://mta-sts.$D/.well-known/mta-sts.txt is not reachable"; fi
  fi
else info "no MTA-STS (optional, RFC 8461)"; fi
TR=$(txt "_smtp._tls.$D" | grep -i '^v=TLSRPTv1')
[ -n "$TR" ] && pass "TLS-RPT: $TR" || info "no TLS-RPT (optional, RFC 8460)"
BIMI=$(txt "default._bimi.$D" | grep -i '^v=BIMI1')
[ -n "$BIMI" ] && info "BIMI: $BIMI" || info "no BIMI (optional; needs DMARC quarantine/reject at 100%)"

# --- HTTPS certificate -----------------------------------------------------------
if command -v curl >/dev/null 2>&1; then
  EXP=$(curl -svI --max-time 10 "https://$D" 2>&1 | sed -n 's/.*expire date: *//p' | head -n 1)
  CODE=$(curl -sI -o /dev/null -w '%{http_code}' --max-time 10 "https://$D" 2>/dev/null)
  if [ -n "$EXP" ]; then
    EPOCH=$( (date -j -f '%b %e %H:%M:%S %Y %Z' "$EXP" +%s || date -d "$EXP" +%s) 2>/dev/null )
    if [ -n "$EPOCH" ]; then DAYS=$(( (EPOCH - $(date +%s)) / 86400 ))
      if [ "$DAYS" -lt 7 ]; then fail "TLS certificate expires in $DAYS days ($EXP)"
      elif [ "$DAYS" -lt 20 ]; then warn "TLS certificate expires in $DAYS days ($EXP): check auto-renew"
      else pass "TLS certificate valid for $DAYS more days (HTTP $CODE)"; fi
    else info "TLS certificate expiry: $EXP (HTTP $CODE)"; fi
  else warn "could not read a TLS certificate from https://$D (HTTP ${CODE:-none})"; fi
  HSTS=$(curl -sI --max-time 10 "https://$D" 2>/dev/null | grep -i '^strict-transport-security' | tr -d '\r')
  [ -n "$HSTS" ] && info "$HSTS" || info "no HSTS header (add after HTTPS works everywhere; start with a short max-age)"
fi

echo "== Result: $FAILS fail, $WARNS warn"
[ "$FAILS" -eq 0 ]
