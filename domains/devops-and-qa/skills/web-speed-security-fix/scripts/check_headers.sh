#!/usr/bin/env bash
# check_headers.sh - pass/fail check of HTTPS security headers.
# Usage:
#   check_headers.sh https://example.com          # fetch headers with curl (HEAD, follows no redirects)
#   check_headers.sh --file saved-headers.txt     # check a saved header dump (offline / testing)
# Read-only: it only sends one HEAD request (or reads a file). Exit code = number of FAILs.
set -euo pipefail

usage() { echo "usage: $0 <https-url> | --file <headers.txt>" >&2; exit 2; }
[ "$#" -ge 1 ] || usage

if [ "$1" = "--file" ]; then
  [ "$#" -eq 2 ] && [ -f "$2" ] || usage
  headers=$(tr -d '\r' < "$2")
else
  case "$1" in https://*) ;; *) echo "error: give an https:// URL" >&2; exit 2;; esac
  headers=$(curl -sS -I --max-time 15 "$1" | tr -d '\r')
fi

fails=0
get() { printf '%s\n' "$headers" | grep -i "^$1:" | tail -n1 | cut -d: -f2- | sed 's/^ *//' || true; }
pass() { printf 'PASS  %-28s %s\n' "$1" "$2"; }
fail() { printf 'FAIL  %-28s %s\n' "$1" "$2"; fails=$((fails + 1)); }
warn() { printf 'WARN  %-28s %s\n' "$1" "$2"; }

hsts=$(get Strict-Transport-Security)
if [ -z "$hsts" ]; then fail HSTS "missing"
else
  age=$(printf '%s' "$hsts" | grep -io 'max-age=[0-9]*' | cut -d= -f2 || true)
  age=${age:-0}
  if [ "$age" -ge 31536000 ]; then pass HSTS "$hsts"
  elif [ "$age" -gt 0 ]; then warn HSTS "max-age=$age (< 1 year: fine while staging)"
  else fail HSTS "no valid max-age: $hsts"; fi
  printf '%s' "$hsts" | grep -qi preload && warn HSTS-preload "preload set: confirm all subdomains are HTTPS and sign-off exists"
fi

xcto=$(get X-Content-Type-Options)
[ "$(printf '%s' "$xcto" | tr 'A-Z' 'a-z')" = "nosniff" ] && pass X-Content-Type-Options "$xcto" || fail X-Content-Type-Options "${xcto:-missing}"

rp=$(get Referrer-Policy)
[ -n "$rp" ] && pass Referrer-Policy "$rp" || fail Referrer-Policy "missing (suggest strict-origin-when-cross-origin)"

csp=$(get Content-Security-Policy); cspro=$(get Content-Security-Policy-Report-Only)
if [ -n "$csp" ]; then pass Content-Security-Policy "enforced"
elif [ -n "$cspro" ]; then warn Content-Security-Policy "report-only (enforce when reports are clean)"
else fail Content-Security-Policy "missing"; fi

xfo=$(get X-Frame-Options)
if [ -n "$xfo" ] || printf '%s' "$csp" | grep -qi 'frame-ancestors'; then pass Clickjacking "${xfo:-CSP frame-ancestors}"
else fail Clickjacking "no X-Frame-Options or frame-ancestors"; fi

pp=$(get Permissions-Policy)
[ -n "$pp" ] && pass Permissions-Policy "$pp" || warn Permissions-Policy "missing (disable unused features)"

xpb=$(get X-Powered-By)
[ -z "$xpb" ] && pass X-Powered-By "absent" || fail X-Powered-By "leaks: $xpb"

srv=$(get Server)
if printf '%s' "$srv" | grep -Eq '[0-9]+\.[0-9]+'; then fail Server "version leaked: $srv"; else pass Server "${srv:-absent}"; fi

xxss=$(get X-XSS-Protection)
if [ -n "$xxss" ] && ! printf '%s' "$xxss" | grep -q '^0'; then warn X-XSS-Protection "deprecated; remove or set 0"; fi

echo "fails=$fails"
exit "$fails"
