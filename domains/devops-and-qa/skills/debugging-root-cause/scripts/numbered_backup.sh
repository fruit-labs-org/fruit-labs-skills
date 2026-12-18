#!/usr/bin/env bash
# numbered_backup.sh - copy FILE to FILE.001, FILE.002, ... before you change it.
# Never overwrites an existing backup. Works for files and directories.
# Usage: numbered_backup.sh <path> [<path> ...]
set -euo pipefail

if [ "$#" -eq 0 ]; then
  echo "usage: $0 <file-or-dir> [...]" >&2
  exit 2
fi

for src in "$@"; do
  if [ ! -e "$src" ]; then
    echo "error: '$src' does not exist" >&2
    exit 1
  fi
  src="${src%/}"
  n=1
  while :; do
    dest=$(printf '%s.%03d' "$src" "$n")
    [ -e "$dest" ] || break
    n=$((n + 1))
    if [ "$n" -gt 999 ]; then
      echo "error: 999 backups of '$src' already exist; clean up first" >&2
      exit 1
    fi
  done
  # -p keeps timestamps/modes; -R copies directories; -n never overwrites
  cp -pRn "$src" "$dest"
  if [ -f "$src" ] && ! cmp -s "$src" "$dest"; then
    echo "error: backup '$dest' does not match '$src'" >&2
    exit 1
  fi
  echo "backup: $dest"
done
