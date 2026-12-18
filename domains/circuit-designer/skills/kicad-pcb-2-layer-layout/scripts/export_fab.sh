#!/usr/bin/env bash
# Export a 2-layer fab + assembly package with kicad-cli (KiCad 9/10).
# Usage: export_fab.sh [--dry-run] <board.kicad_pcb> <schematic.kicad_sch> <out_dir>
# Runs ERC and DRC first and stops on violations. Never deletes anything;
# refuses to write into a non-empty output folder.
# Flags verified against https://docs.kicad.org/10.0/en/cli/cli.html
set -euo pipefail

DRY=0
if [[ "${1:-}" == "--dry-run" ]]; then DRY=1; shift; fi
if [[ $# -ne 3 ]]; then
  echo "usage: $0 [--dry-run] <board.kicad_pcb> <schematic.kicad_sch> <out_dir>" >&2
  exit 2
fi
PCB="$1"; SCH="$2"; OUT="$3"
KCLI="${KICAD_CLI:-kicad-cli}"

run() {
  printf '+'; printf ' %q' "$@"; printf '\n'
  if [[ $DRY -eq 0 ]]; then "$@"; fi
}

if [[ $DRY -eq 0 ]]; then
  command -v "$KCLI" >/dev/null 2>&1 || { echo "kicad-cli not found (set KICAD_CLI)" >&2; exit 3; }
  [[ -f "$PCB" ]] || { echo "board not found: $PCB" >&2; exit 3; }
  [[ -f "$SCH" ]] || { echo "schematic not found: $SCH" >&2; exit 3; }
  if [[ -d "$OUT" ]] && [[ -n "$(ls -A "$OUT")" ]]; then
    echo "output folder is not empty: $OUT (choose a new one)" >&2; exit 4
  fi
  mkdir -p "$OUT/gerbers" "$OUT/assembly" "$OUT/reports"
fi

# 1. Checks: exit code 5 = violations found.
# --refill-zones refills pours in memory for the check; the board file is not
# saved (no --save-board). Refill + save in the GUI before plotting Gerbers.
run "$KCLI" sch erc --severity-error --exit-code-violations -o "$OUT/reports/erc.rpt" "$SCH"
run "$KCLI" pcb drc --schematic-parity --refill-zones --severity-error --exit-code-violations \
    -o "$OUT/reports/drc.rpt" "$PCB"

# 2. Fabrication: Gerbers (X2 by default) + Excellon drill + drill map.
run "$KCLI" pcb export gerbers -o "$OUT/gerbers" \
    -l "F.Cu,B.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts" "$PCB"
run "$KCLI" pcb export drill -o "$OUT/gerbers" --format excellon -u mm \
    --excellon-separate-th --generate-map --map-format gerberx2 "$PCB"

# 3. Assembly: position (CPL) file + BOM.
run "$KCLI" pcb export pos -o "$OUT/assembly/positions.csv" --format csv --units mm \
    --side both --exclude-dnp "$PCB"
run "$KCLI" sch export bom -o "$OUT/assembly/bom.csv" \
    --fields 'Reference,Value,Footprint,MPN,Manufacturer,LCSC,${QUANTITY},${DNP}' \
    --labels 'Designator,Value,Footprint,MPN,Manufacturer,LCSC,Qty,DNP' \
    --group-by 'Value,Footprint,MPN' --exclude-dnp "$SCH"

echo "Done. Next: open the Gerbers in a viewer (KiCad GerbView or the fab's viewer),"
echo "rename CPL/BOM headers if the assembler needs them, zip gerbers/ and upload."
