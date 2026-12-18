#!/bin/bash
# Convert an RGB PDF (for example from headless Chrome) to a CMYK PDF with Ghostscript.
#
#   pdf_to_cmyk.sh in.pdf out_cmyk.pdf /path/to/PSOcoated_v3.icc
#
# STATUS: syntax-checked only (bash -n). Ghostscript was not installed on the test
# machine, so run it on one sample page and check the result with a preflight tool
# (Acrobat Output Preview, or `pdfimages -list` + a soft proof) before using it on a job.
#
# What it does: pdfwrite with ColorConversionStrategy=CMYK, using the printer's ICC
# profile as the output profile. PDFSETTINGS is left unset on purpose: the Ghostscript
# docs say /prepress is NOT the highest quality; unset or /default is.
#
# Known limits (why a DTP app's PDF/X-4 export is still the safer final step):
# - Pure RGB black (0,0,0) becomes 4-colour rich black. Small black text then
#   registers badly. Keep body text 100 K in a DTP app, or accept it for big type only.
# - No TrimBox/BleedBox and no PDF/X OutputIntent are written by this script.
# - Transparency is kept as is (PDF 1.4+), so ask the printer whether they flatten.
set -euo pipefail
if [ $# -ne 3 ]; then sed -n '2,6p' "$0"; exit 1; fi
IN="$1"; OUT="$2"; PROFILE="$3"
command -v gs >/dev/null 2>&1 || { echo "Ghostscript (gs) not found" >&2; exit 1; }
[ -f "$IN" ] || { echo "No such input: $IN" >&2; exit 1; }
[ -f "$PROFILE" ] || { echo "No such ICC profile: $PROFILE" >&2; exit 1; }
if [ -e "$OUT" ] && [ "${OVERWRITE:-0}" != "1" ]; then
  echo "Refusing to overwrite $OUT (set OVERWRITE=1 to allow)" >&2; exit 1
fi

gs -dSAFER -dBATCH -dNOPAUSE -dQUIET \
   -sDEVICE=pdfwrite \
   -dCompatibilityLevel=1.6 \
   -dAutoRotatePages=/None \
   -dEmbedAllFonts=true -dSubsetFonts=true \
   -sColorConversionStrategy=CMYK \
   -sProcessColorModel=DeviceCMYK \
   "-sOutputICCProfile=$PROFILE" \
   -dRenderIntent=1 \
   "-sOutputFile=$OUT" "$IN"

[ -s "$OUT" ] || { echo "Conversion failed" >&2; exit 1; }
echo "WROTE $OUT  (now preflight it: fonts embedded, colour CMYK, size incl. bleed)"
