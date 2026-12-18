#!/usr/bin/env bash
# site_health_check.sh - READ-ONLY monthly spot check of a public website (a few HTTP GET/HEAD requests).
#
#   site_health_check.sh https://example.com [more URLs ...]
#
# Per site: HTTP status and timing, http->https redirect, TLS certificate days left, security headers,
# robots.txt and sitemap.xml presence. Output is Markdown-friendly so it pastes into the monthly report.
# Exit 1 if any check FAILs. Never sends forms, never logs in, never crawls.

set -u
export LC_ALL=C
[ $# -ge 1 ] || { echo "usage: $0 https://site [https://site2 ...]" >&2; exit 2; }
command -v curl >/dev/null 2>&1 || { echo "curl not found" >&2; exit 2; }
FAILS=0
ok()   { printf -- '- PASS %s\n' "$*"; }
warn() { printf -- '- WARN %s\n' "$*"; }
bad()  { printf -- '- FAIL %s\n' "$*"; FAILS=$((FAILS+1)); }
UA="site-health-check/1.0"

for URL in "$@"; do
  case "$URL" in http://*|https://*) ;; *) URL="https://$URL" ;; esac
  HOST=$(printf '%s' "$URL" | sed -e 's#^[a-z]*://##' -e 's#/.*##')
  echo "### $HOST  ($(date -u +%Y-%m-%d))"

  OUT=$(curl -sS -o /dev/null -A "$UA" --max-time 20 -w '%{http_code} %{time_starttransfer} %{time_total} %{num_redirects} %{url_effective}' -L "https://$HOST/" 2>&1)
  set -- $OUT
  CODE=${1:-000}; TTFB=${2:-0}; TOTAL=${3:-0}; REDIRS=${4:-0}; FINAL=${5:-}
  case "$CODE" in 2??) ok "HTTPS $CODE in ${TOTAL}s (TTFB ${TTFB}s, $REDIRS redirect(s)) -> $FINAL" ;;
    *) bad "HTTPS returned $CODE ($OUT)" ;; esac
  awk -v t="$TTFB" 'BEGIN{exit !(t>0.8)}' && warn "TTFB ${TTFB}s is above 0.8 s (web.dev 'good' TTFB guidance)"

  LOC=$(curl -sS -o /dev/null -A "$UA" --max-time 15 -w '%{http_code} %{redirect_url}' "http://$HOST/" 2>/dev/null)
  case "$LOC" in 30[1278]\ https://*) ok "http:// redirects to HTTPS ($LOC)" ;;
    *) bad "http:// does not redirect to https:// ($LOC)" ;; esac

  EXP=$(curl -svI -A "$UA" --max-time 15 "https://$HOST/" 2>&1 | sed -n 's/.*expire date: *//p' | head -n 1)
  if [ -n "$EXP" ]; then
    EPOCH=$( (date -j -f '%b %e %H:%M:%S %Y %Z' "$EXP" +%s || date -d "$EXP" +%s) 2>/dev/null )
    if [ -n "$EPOCH" ]; then DAYS=$(( (EPOCH - $(date +%s)) / 86400 ))
      if [ "$DAYS" -lt 7 ]; then bad "certificate expires in $DAYS days"
      elif [ "$DAYS" -lt 20 ]; then warn "certificate expires in $DAYS days: confirm auto-renew ran"
      else ok "certificate valid $DAYS more days"; fi
    fi
  else warn "certificate expiry not readable"; fi

  H=$(curl -sSI -A "$UA" --max-time 15 -L "https://$HOST/" 2>/dev/null | tr -d '\r' | tr 'A-Z' 'a-z')
  for hdr in strict-transport-security content-security-policy x-content-type-options referrer-policy; do
    printf '%s' "$H" | grep -q "^$hdr:" && ok "header $hdr" || warn "missing header $hdr"
  done
  printf '%s' "$H" | grep -qE '^(content-security-policy:.*frame-ancestors|x-frame-options:)' && ok "clickjacking protection (frame-ancestors / x-frame-options)" || warn "no frame-ancestors / x-frame-options"
  SV=$(printf '%s' "$H" | sed -n 's/^\(server\|x-powered-by\): *//p' | grep -E '[0-9]+\.[0-9]+' | head -n 1)
  [ -n "$SV" ] && warn "version disclosed in headers: $SV"

  for f in robots.txt sitemap.xml; do
    C=$(curl -sS -o /dev/null -A "$UA" --max-time 15 -L -w '%{http_code}' "https://$HOST/$f" 2>/dev/null)
    [ "$C" = 200 ] && ok "/$f present" || warn "/$f returned $C"
  done
  echo
done
echo "Result: $FAILS fail(s). Run Lighthouse/PageSpeed and a link checker separately (see SKILL.md)."
[ "$FAILS" -eq 0 ]
