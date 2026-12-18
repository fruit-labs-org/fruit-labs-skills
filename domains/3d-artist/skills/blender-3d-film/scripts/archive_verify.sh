#!/bin/bash
# Move finished projects to an archive share safely: copy, checksum-verify, compare counts, then delete locally.
# archive_verify.sh <dest_root> <project_dir> [project_dir ...]
# Symlinks are skipped, not followed. node_modules is excluded (reinstall it with npm i).
# Nothing is deleted unless the checksum verify finds no differences and the file counts match,
# and then only after you confirm (type "yes"), or with ARCHIVE_DELETE=1 for unattended runs.
# ARCHIVE_DELETE=0 copies and verifies only.
set -u
[ $# -ge 2 ] || { echo "usage: archive_verify.sh <dest_root> <project_dir> [...]"; exit 1; }
DST="$1"; shift
OPTS=(-rt --no-links --exclude node_modules --exclude .DS_Store)
mkdir -p "$DST" || exit 1
for SRC in "$@"; do
  SRC="${SRC%/}"; p=$(basename "$SRC")
  if [ -L "$SRC" ]; then echo "SKIP symlink $SRC"; continue; fi
  echo "== $p copy $(date +%T)"
  rsync "${OPTS[@]}" "$SRC/" "$DST/$p/" 2>/dev/null || { echo "COPY FAILED $p"; continue; }
  diff=$(rsync "${OPTS[@]}" -c -n -i "$SRC/" "$DST/$p/" 2>&1 | grep -v '^\.d' | grep -v '^skipping non-regular file' || true)
  n1=$(find "$SRC" -type f -not -path '*/node_modules/*' -not -name .DS_Store | wc -l)
  n2=$(find "$DST/$p" -type f | wc -l)
  if [ -z "$diff" ] && [ "$n1" -eq "$n2" ]; then
    echo "VERIFIED $p files=$n1"
    ok="${ARCHIVE_DELETE:-ask}"
    if [ "$ok" = ask ]; then read -r -p "Delete local $SRC ? type yes: " ans; [ "$ans" = yes ] && ok=1 || ok=0; fi
    if [ "$ok" = 1 ] && [ -d "$SRC" ] && [ "$SRC" != "/" ] && [ "$SRC" != "$HOME" ]; then
      rm -rf -- "$SRC" && echo "OK $p archived and removed locally"
    else
      echo "KEPT local $SRC"
    fi
  else
    echo "VERIFY FAILED $p ($n1 local / $n2 archived); local copy kept"; echo "$diff" | head -5
  fi
done
