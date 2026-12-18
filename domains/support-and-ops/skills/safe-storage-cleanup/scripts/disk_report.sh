#!/usr/bin/env bash
# disk_report.sh - READ-ONLY size report for a developer machine (macOS or Linux).
# It never deletes, moves or changes anything. It prints:
#   1. free space per volume (df -h)
#   2. known rebuildable caches that exist, with size, rebuild cost and the official clean command
#   3. the largest first-level folders under a path you choose (default: $HOME)
#
#   disk_report.sh [PATH] [TOP_N]      e.g. disk_report.sh "$HOME" 15
#
# Symlinks are reported, never followed (du -P is the default for du; find -P).
# Downloads, Documents, Desktop are sized but flagged "personal: never auto-clean".

set -u
export LC_ALL=C
ROOT=${1:-$HOME}
TOP=${2:-15}
OS=$(uname -s)

human() { awk -v k="$1" 'BEGIN{s="KB MB GB TB";split(s,u," ");i=1;while(k>=1024&&i<4){k/=1024;i++};printf "%7.1f %s",k,u[i]}'; }
size_k() { du -sk -- "$1" 2>/dev/null | awk '{print $1}'; }

echo "== Free space"
# network shares (//user@host/share) are hidden so a pasted report does not leak hosts or users
df -h 2>/dev/null | awk 'NR==1 || ($1 !~ /^\/\// && $1 != "map" && ($NF=="/" || $NF ~ /^\/(System\/Volumes\/Data|home|mnt|Volumes)/))'
echo

echo "== Rebuildable caches found (size | rebuild cost | official clean command)"
row() { # path, cost, command
  [ -e "$1" ] || return 0
  if [ -L "$1" ]; then printf '  %-55s  symlink -> %s (not followed)\n' "$1" "$(readlink "$1")"; return 0; fi
  k=$(size_k "$1"); [ -n "$k" ] || return 0
  printf '  %s  %-55s | %-28s | %s\n' "$(human "$k")" "$1" "$2" "$3"
}
H=$HOME
row "$H/.npm/_cacache"                         "re-download on next install"  "npm cache clean --force  (or: npm cache verify)"
row "$H/Library/pnpm/store"                    "re-download on next install"  "pnpm store prune"
row "$H/.local/share/pnpm/store"               "re-download on next install"  "pnpm store prune"
row "$H/Library/Caches/Yarn"                   "re-download on next install"  "yarn cache clean"
row "$H/.cache/yarn"                           "re-download on next install"  "yarn cache clean"
row "$H/Library/Caches/pip"                    "re-download wheels"           "pip cache purge"
row "$H/.cache/pip"                            "re-download wheels"           "pip cache purge"
row "$H/.cache/uv"                             "re-download wheels"           "uv cache prune  (or: uv cache clean)"
row "$H/Library/Caches/Homebrew"               "re-download bottles"          "brew cleanup --prune=all  (preview: brew cleanup -n)"
row "$H/.gradle/caches"                        "slow first build, re-download" "stop daemons (gradle --stop), then remove old version folders"
row "$H/.m2/repository"                        "re-download artifacts"        "remove only artifacts you no longer build"
row "$H/.cargo/registry"                       "re-download crates"           "cargo cache tool or remove registry/cache"
row "$H/go/pkg/mod"                            "re-download modules"          "go clean -modcache"
if [ "$OS" = "Darwin" ]; then
  row "$H/Library/Developer/Xcode/DerivedData"   "full rebuild of each project" "close Xcode, then remove DerivedData contents"
  row "$H/Library/Developer/Xcode/Archives"      "NOT rebuildable (shipped builds + dSYMs)" "keep unless the release is retired; archive first"
  row "$H/Library/Developer/Xcode/iOS DeviceSupport" "re-created when a device connects" "remove versions for iOS releases you no longer debug"
  row "$H/Library/Developer/CoreSimulator/Devices" "simulators re-created on demand" "xcrun simctl delete unavailable"
  row "$H/Library/Caches"                        "apps rebuild; may log you out of some" "per app only; never wipe the whole folder"
fi
if command -v docker >/dev/null 2>&1; then
  echo "  docker: run 'docker system df' to see images/containers/volumes/build cache (volumes may hold DATA)"
fi
echo

echo "== Largest first-level items under $ROOT (top $TOP)"
TMP=$(mktemp "${TMPDIR:-/tmp}/disk_report.XXXXXX") || exit 1
trap 'rm -f -- "$TMP"' EXIT
find -P "$ROOT" -mindepth 1 -maxdepth 1 -print 2>/dev/null | while IFS= read -r p; do
  if [ -L "$p" ]; then printf '0\t%s  [symlink, not followed]\n' "$p"; continue; fi
  k=$(size_k "$p"); printf '%s\t%s\n' "${k:-0}" "$p"
done | sort -rn | head -n "$TOP" > "$TMP"
while IFS="$(printf '\t')" read -r k p; do
  flag=""
  case "$p" in */Downloads|*/Documents|*/Desktop|*/Pictures|*/Movies|*/Music) flag="  [personal: never auto-clean]";; esac
  printf '  %s  %s%s\n' "$(human "$k")" "$p" "$flag"
done < "$TMP"
echo
echo "Read-only report. Nothing was changed. Pick explicit paths, then use archive_verify.sh or the official clean commands above."
