#!/bin/bash
# adb_post.sh: small, safe steps for ADB-assisted posting from a computer to an Android phone.
# DRY RUN BY DEFAULT: it only prints the adb commands. Add --run as the FIRST argument to execute.
# There is deliberately NO "post" or "share-final" command: the last tap that publishes is done
# only after the user has seen the final screenshot and said yes, and is a separate explicit `tap`.
#
# Usage: adb_post.sh [--run] <command> [args]
#   devices                         list connected devices
#   push <local.mp4> [remote_dir]   copy the video to the phone (default /sdcard/Movies)
#   scan <remote_path>              ask the media scanner to index the file (deprecated broadcast; verify)
#   find-id <remote_path>           print the MediaStore _id for the file (build content://media/external/video/media/<id>)
#   share <content_uri> [package]   open the share flow for the video (default package com.instagram.android; "none" = chooser)
#   shot <name>                     save a screenshot to ./shots/NN_<name>.png (do this after EVERY step and look at it)
#   tap <x> <y>                     tap a point (read coordinates from the last screenshot)
#   type "<text>"                   type plain text: letters, digits, space and . , : / _ - ? ! only
#   type-b64 "<text>"               type any text (including #, emoji-free unicode) via the ADBKeyBoard IME, if the user installed it
#   back | home                     key events
# Env: ADB_SERIAL=<serial> to target one device.
set -euo pipefail

RUN=0
if [ "${1:-}" = "--run" ]; then RUN=1; shift; fi
CMD="${1:-}"; shift || true

ADB=(adb)
[ -n "${ADB_SERIAL:-}" ] && ADB=(adb -s "$ADB_SERIAL")

say() { printf '%q ' "$@"; printf '\n'; }
do_adb() {
  if [ "$RUN" = 1 ]; then "${ADB[@]}" "$@"; else printf '[dry-run] '; say "${ADB[@]}" "$@"; fi
}
need() { [ "$#" -ge 2 ] || { echo "missing argument: $1" >&2; exit 2; }; }

case "$CMD" in
  devices) do_adb devices -l ;;
  push)
    need "local file" "$@"
    src="$1"; dir="${2:-/sdcard/Movies}"
    [ "$RUN" = 1 ] && [ ! -f "$src" ] && { echo "no such file: $src" >&2; exit 2; }
    do_adb push "$src" "$dir/$(basename "$src")"
    echo "next: scan $dir/$(basename "$src")" ;;
  scan)
    need "remote path" "$@"
    do_adb shell am broadcast -a android.intent.action.MEDIA_SCANNER_SCAN_FILE -d "file://$1" ;;
  find-id)
    need "remote path" "$@"
    case "$1" in *"'"*) echo "path must not contain a single quote" >&2; exit 2;; esac
    do_adb shell content query --uri content://media/external/video/media --projection _id:_data --where "\"_data='$1'\"" ;;
  share)
    need "content uri" "$@"
    uri="$1"; pkg="${2:-com.instagram.android}"
    case "$uri" in content://media/*/[0-9]*) ;; *) echo "use a full item URI such as content://media/external/video/media/123" >&2; exit 2;; esac
    if [ "$pkg" = none ]; then
      do_adb shell am start -a android.intent.action.SEND -t video/mp4 --eu android.intent.extra.STREAM "$uri" --grant-read-uri-permission
    else
      do_adb shell am start -a android.intent.action.SEND -t video/mp4 --eu android.intent.extra.STREAM "$uri" --grant-read-uri-permission -p "$pkg"
    fi ;;
  shot)
    need "name" "$@"
    name="${1//[^A-Za-z0-9_-]/_}"
    n=1; [ -d shots ] && n=$(( $(find shots -maxdepth 1 -name '*.png' | wc -l) + 1 ))
    out=$(printf 'shots/%02d_%s.png' "$n" "$name")
    if [ "$RUN" = 1 ]; then mkdir -p shots; "${ADB[@]}" exec-out screencap -p > "$out"; echo "saved $out: open it and check before the next step";
    else printf '[dry-run] '; say "${ADB[@]}" exec-out screencap -p; echo "[dry-run] > $out"; fi ;;
  tap)
    need "x" "$@"; need "y" "${@:2}"
    [[ "$1" =~ ^[0-9]+$ && "$2" =~ ^[0-9]+$ ]] || { echo "x and y must be integers" >&2; exit 2; }
    do_adb shell input tap "$1" "$2" ;;
  type)
    need "text" "$@"
    t="$1"
    if [[ ! "$t" =~ ^[A-Za-z0-9\ .,:/_?!-]*$ ]]; then
      echo "refused: 'input text' mangles characters such as # % & ' \" and non-ASCII." >&2
      echo "use type-b64 (ADBKeyBoard IME) or type that part by hand, then check a screenshot." >&2; exit 3
    fi
    t="${t// /%s}"
    do_adb shell input text "$t"
    echo "warning: the phone keyboard may autocorrect brand names; take a shot and read it" ;;
  type-b64)
    need "text" "$@"
    b64=$(printf '%s' "$1" | base64 | tr -d '\n')
    do_adb shell am broadcast -a ADB_INPUT_B64 --es msg "$b64"
    echo "needs the ADBKeyBoard IME active (adb shell ime set com.android.adbkeyboard/.AdbIME); restore with: adb shell ime reset" ;;
  back) do_adb shell input keyevent KEYCODE_BACK ;;
  home) do_adb shell input keyevent KEYCODE_HOME ;;
  ""|-h|--help) sed -n '2,22p' "$0" ;;
  *) echo "unknown command: $CMD" >&2; exit 2 ;;
esac
