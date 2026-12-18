#!/usr/bin/env bash
# backup_numbered.sh - copy each file (or folder) to <path>.bak.NN before you edit it.
#
# Usage:  backup_numbered.sh <file-or-dir> [<file-or-dir> ...]
#         backup_numbered.sh --list <file>      # show existing backups, newest last
#
# - NN is the next free number (01, 02, ... 99, then 100, 101, ...). Existing backups are
#   never overwritten: the copy refuses to clobber (cp -n) and the result is re-checked.
# - Keeps timestamps and permissions (cp -p). Folders are copied recursively (cp -R -p).
# - Symlinks are copied as links, never followed out of the tree (cp -P / -R semantics).
# - Verifies the copy (cmp for files, file count + diff -rq for folders) and prints the path.
# - Read-only on the original. Never deletes anything.
set -euo pipefail

die() { echo "backup_numbered: $*" >&2; exit 1; }

[ $# -ge 1 ] || die "usage: backup_numbered.sh <file-or-dir> [...]  |  --list <file>"

if [ "$1" = "--list" ]; then
  [ $# -eq 2 ] || die "usage: backup_numbered.sh --list <file>"
  ls -1d "${2%/}".bak.[0-9]* 2>/dev/null | sort -t. -k3,3n -s || echo "(no backups of $2)"
  exit 0
fi

next_free() {
  local base="$1" n=1 cand
  while :; do
    cand=$(printf '%s.bak.%02d' "$base" "$n")
    [ -e "$cand" ] || [ -L "$cand" ] || { printf '%s' "$cand"; return; }
    n=$((n + 1))
    [ "$n" -le 9999 ] || die "more than 9999 backups of $base; prune old ones by hand first"
  done
}

status=0
for src in "$@"; do
  src="${src%/}"
  if [ ! -e "$src" ] && [ ! -L "$src" ]; then
    echo "backup_numbered: skip, not found: $src" >&2; status=1; continue
  fi
  dst=$(next_free "$src")
  if [ -d "$src" ] && [ ! -L "$src" ]; then
    cp -R -p "$src" "$dst"
    a=$(find "$src" | wc -l | tr -d ' '); b=$(find "$dst" | wc -l | tr -d ' ')
    if [ "$a" != "$b" ] || ! diff -rq "$src" "$dst" >/dev/null 2>&1; then
      echo "backup_numbered: VERIFY FAILED for folder $src -> $dst ($a vs $b entries)" >&2; status=1; continue
    fi
    echo "backed up folder: $src -> $dst ($a entries)"
  else
    cp -n -p -P "$src" "$dst"
    [ -e "$dst" ] || [ -L "$dst" ] || { echo "backup_numbered: copy not created: $dst" >&2; status=1; continue; }
    if [ -L "$src" ]; then
      [ "$(readlink "$src")" = "$(readlink "$dst")" ] || { echo "backup_numbered: VERIFY FAILED (link) $dst" >&2; status=1; continue; }
    elif ! cmp -s "$src" "$dst"; then
      echo "backup_numbered: VERIFY FAILED $src -> $dst" >&2; status=1; continue
    fi
    echo "backed up: $src -> $dst ($(wc -c < "$dst" | tr -d ' ') bytes)"
  fi
done
exit "$status"
