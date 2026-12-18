#!/usr/bin/env bash
# archive_verify.sh - copy an EXPLICIT list of paths to an archive, verify, and
# only then (optionally) delete the originals.
#
#   archive_verify.sh LIST_FILE DEST_DIR            # copy + verify, print delete commands
#   archive_verify.sh LIST_FILE DEST_DIR --plan     # show what would happen, change nothing
#   archive_verify.sh LIST_FILE DEST_DIR --delete   # copy + verify, then ask "yes" on the
#                                                   # terminal before deleting verified sources
#
# LIST_FILE: one absolute path per line. Blank lines and lines starting with # are ignored.
# Safety rules (all enforced, none optional):
#   - only absolute paths from the list; no globbing, no "..", no folder scanning
#   - symlinks are refused (the entry itself, any parent component, or any link inside a folder)
#   - protected locations are refused (home root, Downloads, Documents, Desktop, system dirs)
#   - nothing in DEST is overwritten; an existing DEST/<name> refuses the entry
#   - verification = same file count + same directory count + identical SHA-256 of every file
#   - deletion only with --delete, only for verified entries, only after typing "yes" on a TTY
# Works with macOS bash 3.2, openrsync / GNU rsync, shasum or sha256sum.

set -u
export LC_ALL=C

die() { printf 'ERROR: %s\n' "$*" >&2; exit 2; }

[ $# -ge 2 ] || die "usage: $0 LIST_FILE DEST_DIR [--plan|--delete]"
LIST=$1; DEST=$2; MODE=${3:-copy}
case "$MODE" in copy|--plan|--delete) ;; *) die "unknown option: $MODE" ;; esac
[ -f "$LIST" ] || die "list file not found: $LIST"
command -v rsync >/dev/null 2>&1 || die "rsync not found"
if command -v shasum >/dev/null 2>&1; then SHA="shasum -a 256"
elif command -v sha256sum >/dev/null 2>&1; then SHA="sha256sum"
else die "need shasum or sha256sum"; fi

HOME_P=$(cd "$HOME" 2>/dev/null && pwd -P || printf '%s' "$HOME")
# Exact paths that may never be an entry or contain an entry.
PROTECTED_TREES="$HOME_P/Downloads $HOME_P/Documents $HOME_P/Desktop $HOME_P/Library/Mobile?Documents $HOME_P/.ssh $HOME_P/.gnupg"
# Exact paths that may never be an entry themselves (things under them are allowed).
PROTECTED_EXACT="/ $HOME_P /Users /home /System /Library /Applications /usr /bin /sbin /etc /var /private /opt /Volumes /mnt /tmp /private/tmp"

phys() { # physical path of an existing path without following the final component
  local d b; d=$(dirname -- "$1"); b=$(basename -- "$1")
  d=$(cd "$d" 2>/dev/null && pwd -P) || return 1
  [ "$d" = "/" ] && printf '/%s' "$b" || printf '%s/%s' "$d" "$b"
}

check_entry() { # prints reason and returns 1 if refused
  local p=$1 pp t
  case "$p" in /*) ;; *) echo "not an absolute path"; return 1 ;; esac
  case "/$p/" in */../*|*/./*) echo "contains . or .. components"; return 1 ;; esac
  [ -L "$p" ] && { echo "is a symlink -> $(readlink "$p")"; return 1; }
  [ -e "$p" ] || { echo "does not exist"; return 1; }
  pp=$(phys "$p") || { echo "cannot resolve parent"; return 1; }
  [ "$pp" = "${p%/}" ] || { echo "a parent folder is a symlink (real path: $pp)"; return 1; }
  for t in $PROTECTED_EXACT; do [ "$pp" = "$t" ] && { echo "protected location"; return 1; }; done
  for t in $PROTECTED_TREES; do
    case "$pp/" in $t/*) echo "inside protected folder ${t##*/}"; return 1 ;; esac
  done
  if [ -d "$p" ] && [ -n "$(find "$p" -type l -print 2>/dev/null | head -n 1)" ]; then
    echo "folder contains symlinks (first: $(find "$p" -type l -print 2>/dev/null | head -n 1)); archive their targets explicitly or remove the links by hand"
    return 1
  fi
  case "$DEST_P/" in "$pp"/*) echo "destination is inside this entry"; return 1 ;; esac
  [ -e "$DEST_P/$(basename -- "$p")" ] && { echo "DEST already has $(basename -- "$p") (never overwrite)"; return 1; }
  return 0
}

manifest() { # $1 = root dir or file; prints "sha  relpath" sorted
  if [ -d "$1" ]; then
    (cd "$1" && find . -type f -print0 | sort -z | xargs -0 $SHA 2>/dev/null)
  else
    $SHA < "$1" | awk '{print $1"  ."}'
  fi
}
count_f() { [ -d "$1" ] && find "$1" -type f | wc -l | tr -d ' ' || echo 1; }
count_d() { [ -d "$1" ] && find "$1" -type d | wc -l | tr -d ' ' || echo 0; }
human() { awk -v k="$1" 'BEGIN{s="KB MB GB TB";split(s,u," ");i=1;while(k>=1024&&i<4){k/=1024;i++};printf "%.1f %s",k,u[i]}'; }

# --- destination -------------------------------------------------------------
case "$DEST" in /*) ;; *) die "DEST_DIR must be an absolute path" ;; esac
[ -L "$DEST" ] && die "DEST_DIR is a symlink; give the real path"
if [ ! -d "$DEST" ]; then
  [ "$MODE" = "--plan" ] && DEST_P=$DEST || { mkdir -p -- "$DEST" || die "cannot create $DEST"; }
fi
[ -d "$DEST" ] && DEST_P=$(cd "$DEST" && pwd -P)

# --- plan --------------------------------------------------------------------
OK_LIST=""; N_OK=0; N_SKIP=0; TOTAL_K=0; SEEN=" "
echo "== Plan (list: $LIST -> dest: $DEST_P)"
while IFS= read -r line || [ -n "$line" ]; do
  p=$(printf '%s' "$line" | sed -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//')
  [ -z "$p" ] && continue
  case "$p" in \#*) continue ;; esac
  [ "$p" != "/" ] && p=${p%/}
  if reason=$(check_entry "$p"); then
    b=$(basename -- "$p")
    case "$SEEN" in *" $b "*) echo "  SKIP  $p  (another entry has the same name $b)"; N_SKIP=$((N_SKIP+1)); continue ;; esac
    SEEN="$SEEN$b "
    k=$(du -sk -- "$p" 2>/dev/null | awk '{print $1}'); k=${k:-0}
    TOTAL_K=$((TOTAL_K + k)); N_OK=$((N_OK+1))
    OK_LIST="$OK_LIST$p
"
    printf '  OK    %-60s %10s  files=%s\n' "$p" "$(human "$k")" "$(count_f "$p")"
  else
    echo "  SKIP  $p  ($reason)"; N_SKIP=$((N_SKIP+1))
  fi
done < "$LIST"
echo "== $N_OK entries to archive ($(human "$TOTAL_K")), $N_SKIP skipped"
[ "$MODE" = "--plan" ] && { echo "Plan only: nothing copied or deleted."; exit 0; }
[ "$N_OK" -gt 0 ] || { echo "Nothing to do."; exit 1; }

# --- copy + verify -----------------------------------------------------------
MAN_DIR="$DEST_P/.archive_manifests"; mkdir -p -- "$MAN_DIR" || die "cannot create $MAN_DIR"
VERIFIED=""; N_VER=0; N_FAIL=0; VER_K=0
printf '%s' "$OK_LIST" > "$MAN_DIR/.ok_list.$$"
while IFS= read -r p; do
  [ -z "$p" ] && continue
  b=$(basename -- "$p"); echo "-- copy $p"
  if ! rsync -a -- "$p" "$DEST_P/"; then echo "   FAIL rsync error"; N_FAIL=$((N_FAIL+1)); continue; fi
  sf=$(count_f "$p"); df=$(count_f "$DEST_P/$b"); sd=$(count_d "$p"); dd=$(count_d "$DEST_P/$b")
  manifest "$p" > "$MAN_DIR/$b.src.sha256"; manifest "$DEST_P/$b" > "$MAN_DIR/$b.sha256"
  if [ "$sf" = "$df" ] && [ "$sd" = "$dd" ] && cmp -s "$MAN_DIR/$b.src.sha256" "$MAN_DIR/$b.sha256"; then
    echo "   VERIFIED files=$sf dirs=$sd sha256 match (manifest: $MAN_DIR/$b.sha256)"
    rm -f -- "$MAN_DIR/$b.src.sha256"
    VERIFIED="$VERIFIED$p
"; N_VER=$((N_VER+1))
    k=$(du -sk -- "$p" | awk '{print $1}'); VER_K=$((VER_K + ${k:-0}))
  else
    echo "   FAIL files $sf/$df dirs $sd/$dd or checksum mismatch: source kept, see $MAN_DIR/$b.src.sha256"
    N_FAIL=$((N_FAIL+1))
  fi
done < "$MAN_DIR/.ok_list.$$"
rm -f -- "$MAN_DIR/.ok_list.$$"
echo "== Verified $N_VER, failed $N_FAIL"
[ "$N_VER" -gt 0 ] || exit 1

# --- delete (only verified, only with --delete + typed yes) ------------------
if [ "$MODE" != "--delete" ]; then
  echo "== Sources were NOT deleted. After you have checked the archive, these commands remove them:"
  printf '%s' "$VERIFIED" | while IFS= read -r p; do [ -n "$p" ] && printf "rm -rf -- '%s'\n" "$p"; done
  [ "$N_FAIL" -eq 0 ] && exit 0 || exit 1
fi
{ : < /dev/tty; } 2>/dev/null || die "--delete needs an interactive terminal; nothing deleted (sources kept, archive verified)"
echo "== About to DELETE $N_VER verified source(s), $(human "$VER_K") total:"
printf '%s' "$VERIFIED" | sed 's/^/   /'
printf 'Type yes to delete exactly these paths: '
IFS= read -r answer < /dev/tty || answer=""
[ "$answer" = "yes" ] || { echo "Not confirmed; nothing deleted."; exit 0; }
printf '%s' "$VERIFIED" > "$MAN_DIR/.verified.$$"
while IFS= read -r p; do
  [ -z "$p" ] && continue
  b=$(basename -- "$p")
  # re-check right before deleting: still not a link, still same real path, still same checksums
  if reason=$(DEST_P=/nonexistent check_entry "$p") && manifest "$p" | cmp -s - "$MAN_DIR/$b.sha256"; then
    rm -rf -- "$p" && echo "   deleted $p"
  else
    echo "   KEPT $p (changed since verification or failed re-check: ${reason:-checksum differs})"
  fi
done < "$MAN_DIR/.verified.$$"
rm -f -- "$MAN_DIR/.verified.$$"
