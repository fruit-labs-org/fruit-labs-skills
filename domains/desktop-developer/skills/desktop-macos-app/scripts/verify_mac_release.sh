#!/usr/bin/env bash
# Read-only release checks for a macOS app (and optional DMG/PKG).
# Usage: verify_mac_release.sh /path/to/App.app [/path/to/App.dmg|App.pkg]
# Changes nothing. Exits non-zero if any check fails.
set -u

if [[ $# -lt 1 ]]; then
  echo "usage: $0 /path/to/App.app [/path/to/App.dmg|.pkg]" >&2
  exit 2
fi
APP="$1"
PKG="${2:-}"
FAIL=0

if [[ "$(uname -s)" != "Darwin" ]]; then
  echo "This script needs macOS (codesign, spctl, stapler)." >&2
  exit 2
fi
if [[ ! -d "$APP" ]]; then
  echo "Not an app bundle: $APP" >&2
  exit 2
fi

check() {
  local label="$1"; shift
  echo "== $label"
  if "$@"; then echo "   PASS"; else echo "   FAIL"; FAIL=1; fi
}

check "codesign strict verify (app)" codesign --verify --deep --strict --verbose=2 "$APP"

echo "== signature details"
DETAILS="$(codesign -dv --verbose=4 "$APP" 2>&1)"
echo "$DETAILS" | grep -E '^(Authority|TeamIdentifier|Timestamp|Runtime Version|CodeDirectory)' | sed 's/^/   /'
if echo "$DETAILS" | grep -q 'flags=.*runtime'; then
  echo "   PASS hardened runtime on"
else
  echo "   FAIL hardened runtime missing"; FAIL=1
fi
if echo "$DETAILS" | grep -q '^Authority=Developer ID Application'; then
  echo "   PASS Developer ID identity"
else
  echo "   WARN not signed with Developer ID Application (fine only for App Store builds)"
fi
if ! echo "$DETAILS" | grep -q '^Timestamp='; then
  echo "   FAIL no secure timestamp"; FAIL=1
fi

echo "== entitlements"
codesign -d --entitlements - "$APP" 2>/dev/null | sed 's/^/   /' || true

echo "== architectures"
EXE_NAME="$(/usr/libexec/PlistBuddy -c 'Print :CFBundleExecutable' "$APP/Contents/Info.plist" 2>/dev/null || true)"
if [[ -n "$EXE_NAME" && -f "$APP/Contents/MacOS/$EXE_NAME" ]]; then
  echo "   $(lipo -archs "$APP/Contents/MacOS/$EXE_NAME" 2>/dev/null || echo unknown)"
else
  echo "   could not find main executable"
fi

check "Gatekeeper assessment (app)" spctl --assess --type execute -vv "$APP"
check "stapled ticket (app)" xcrun stapler validate "$APP"

if [[ -n "$PKG" ]]; then
  if [[ ! -f "$PKG" ]]; then
    echo "Not a file: $PKG" >&2; FAIL=1
  else
    case "$PKG" in
      *.pkg)
        check "pkg signature" pkgutil --check-signature "$PKG"
        check "Gatekeeper assessment (pkg)" spctl --assess --type install -vv "$PKG"
        ;;
      *)
        check "codesign verify (dmg)" codesign --verify --verbose=2 "$PKG"
        check "Gatekeeper assessment (dmg)" spctl --assess --type open --context context:primary-signature -vv "$PKG"
        ;;
    esac
    check "stapled ticket ($(basename "$PKG"))" xcrun stapler validate "$PKG"
    echo "== sha256"
    shasum -a 256 "$PKG" | sed 's/^/   /'
  fi
fi

echo
if [[ $FAIL -eq 0 ]]; then echo "ALL CHECKS PASSED"; else echo "SOME CHECKS FAILED"; fi
exit $FAIL
