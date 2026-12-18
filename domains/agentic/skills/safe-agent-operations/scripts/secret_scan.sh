#!/usr/bin/env bash
# secret_scan.sh - read-only grep of a folder for likely secrets. Prints MASKED matches only.
#
# Usage:  secret_scan.sh <folder> [--include-env]
#   --include-env   also scan .env* files (by default they are only LISTED, not read,
#                   because they are expected to hold secrets and must be git-ignored)
#
# Output: <file>:<line>: <rule>: <first 4 chars>****  (the secret itself is never printed)
# Exit:   0 = nothing found, 1 = findings, 2 = usage error.
# Skips:  .git, node_modules, .venv, venv, dist, build, binary files, files > 2 MB.
#
# This is a quick pre-commit / pre-publish net, not a replacement for a full scanner
# such as gitleaks or trufflehog, and it cannot see secrets already in git history.
set -uo pipefail

[ $# -ge 1 ] && [ -d "$1" ] || { echo "usage: secret_scan.sh <folder> [--include-env]" >&2; exit 2; }
root="$1"; include_env=0; [ "${2:-}" = "--include-env" ] && include_env=1

# rule-name|extended regex (POSIX ERE; BSD and GNU grep compatible). '(i)' = case-insensitive
rules=(
  'private-key|-----BEGIN ([A-Z]+ )?PRIVATE KEY-----'
  'aws-access-key-id|(AKIA|ASIA)[0-9A-Z]{16}'
  'github-token|(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{60,}'
  'gitlab-token|glpat-[A-Za-z0-9_-]{20}'
  'slack-token|xox[baprs]-[A-Za-z0-9-]{10,}'
  'stripe-live-key|(sk|rk)_live_[A-Za-z0-9]{20,}'
  'google-api-key|AIza[0-9A-Za-z_-]{35}'
  'anthropic-key|sk-ant-[A-Za-z0-9_-]{20,}'
  'openai-style-key|sk-(proj-)?[A-Za-z0-9_-]{32,}'
  'jwt|eyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}'
  'url-with-password|[a-z][a-z0-9+.-]*://[^/:@[:space:]]+:[^/@[:space:]]{3,}@'
  'generic-assignment(i)|(api[_-]?key|secret|token|passw(or)?d|client[_-]?secret)["'"'"']?[[:space:]]*[:=][[:space:]]*["'"'"'][^"'"'"'[:space:]$<{]{12,}["'"'"']'
)

excl=(--exclude-dir=.git --exclude-dir=node_modules --exclude-dir=.venv --exclude-dir=venv
      --exclude-dir=dist --exclude-dir=build)
[ "$include_env" -eq 1 ] || excl+=(--exclude='.env' --exclude='.env.*')

found=0
mask() { awk -v rule="$1" '{
    # input: file:line:match  -> mask everything after the first 4 chars of the match
    i = index($0, ":"); f = substr($0, 1, i-1); rest = substr($0, i+1)
    j = index(rest, ":"); l = substr(rest, 1, j-1); m = substr(rest, j+1)
    printf "%s:%s: %s: %s****\n", f, l, rule, substr(m, 1, 4)
  }'; }

for r in "${rules[@]}"; do
  name="${r%%|*}"; rx="${r#*|}"; ci=""
  case "$name" in *"(i)") name="${name%(i)}"; ci="-i";; esac
  out=$(grep -rnIoE $ci "${excl[@]}" -- "$rx" "$root" 2>/dev/null | while IFS= read -r ln; do
          f="${ln%%:*}"; sz=$(wc -c < "$f" 2>/dev/null || echo 0)
          [ "$sz" -le 2097152 ] && printf '%s\n' "$ln"; done)
  if [ -n "$out" ]; then
    printf '%s\n' "$out" | mask "$name"; found=1
  fi
done

if [ "$include_env" -eq 0 ]; then
  envs=$(find "$root" \( -name .git -o -name node_modules \) -prune -o -type f -name '.env*' -print 2>/dev/null)
  if [ -n "$envs" ]; then
    echo "--- .env files present (not read; confirm they are git-ignored and never committed):"
    printf '%s\n' "$envs"
  fi
fi

if [ "$found" -eq 1 ]; then
  echo "--- findings above: rotate any real secret first, then remove it (and from git history)." >&2
  exit 1
fi
echo "secret_scan: no likely secrets found in $root"
exit 0
