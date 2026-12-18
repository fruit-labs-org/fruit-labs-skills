#!/bin/bash
# Render an HTML title card to a transparent PNG with headless Chrome.
# render_title.sh <card.html> <out.png> [width] [height]
# The HTML needs a transparent background: html,body{background:transparent;margin:0}
# Load fonts with @font-face from local files next to the HTML.
set -euo pipefail
HTML="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; OUT="$2"; W="${3:-3840}"; H="${4:-2160}"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
command -v google-chrome >/dev/null 2>&1 && CHROME=google-chrome
# Pass the window size as one literal argument. In zsh an unquoted string variable is not word-split.
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --default-background-color=00000000 \
  --window-size="$W,$H" --screenshot="$OUT" "file://$HTML" >/dev/null 2>&1
echo "TITLE $OUT"
