# Fabrication and assembly outputs (kicad-cli, KiCad 9/10)

Flags verified in docs.kicad.org/10.0/en/cli/cli.html (and 9.0). Run `kicad-cli <cmd> --help` on the installed version before scripting. `scripts/export_fab.sh` wraps the commands below.

## File set for a 2-layer order
| File | Layer / content | Format |
|---|---|---|
| `*-F_Cu.gtl`, `*-B_Cu.gbl` | top / bottom copper | Gerber X2 (RS-274X with attributes) |
| `*-F_Mask.gts`, `*-B_Mask.gbs` | solder mask | Gerber |
| `*-F_Silkscreen.gto`, `*-B_Silkscreen.gbo` | silkscreen | Gerber |
| `*-F_Paste.gtp`, `*-B_Paste.gbp` | paste (stencil) | Gerber |
| `*-Edge_Cuts.gm1` | board outline | Gerber |
| `*-PTH.drl`, `*-NPTH.drl` | plated / non-plated holes | Excellon |
| drill map | visual check | Gerber X2 / PDF |
| `positions.csv` | pick-and-place (CPL / centroid) | CSV, mm |
| `bom.csv` | BOM | CSV |
| `fab-notes.txt` | order parameters | text |
| optional: IPC-D-356 netlist, IPC-2581, ODB++ | electrical test / intelligent formats | |

Protel extensions (`.gtl` etc.) are the default; `--no-protel-ext` gives `.gbr`.

## Commands
```sh
# Checks (exit code 5 = violations)
kicad-cli sch erc --severity-error --exit-code-violations -o erc.rpt top.kicad_sch
kicad-cli pcb drc --schematic-parity --refill-zones --severity-error --exit-code-violations -o drc.rpt board.kicad_pcb
#   --save-board together with --refill-zones writes the refilled zones back to the file

# Gerbers: one file per layer; X2 + netlist attributes by default (--no-x2, --no-netlist to disable)
kicad-cli pcb export gerbers -o gerbers/ \
  -l F.Cu,B.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts board.kicad_pcb
#   --board-plot-params  use the plot settings saved in the board (match the GUI Plot dialog)
#   --subtract-soldermask  remove silk where there is no mask
#   --use-drill-file-origin  only if the drill file uses the same origin

# Drill: Excellon (default) or gerber; separate PTH/NPTH; map file
kicad-cli pcb export drill -o gerbers/ --format excellon -u mm \
  --excellon-separate-th --generate-map --map-format gerberx2 board.kicad_pcb
#   --drill-origin absolute|plot   keep the same origin as the Gerbers
#   --excellon-oval-format route|alternate   (slots)

# Pick-and-place / position file
kicad-cli pcb export pos -o positions.csv --format csv --units mm --side both --exclude-dnp board.kicad_pcb
#   --side front|back|both  (gerber format does not support both)
#   --smd-only, --exclude-fp-th, --bottom-negate-x, --use-drill-file-origin
#   units default is inches: always pass --units mm

# BOM (from schematic)
kicad-cli sch export bom -o bom.csv --fields 'Reference,Value,Footprint,LCSC,${QUANTITY}' \
  --labels 'Designator,Comment,Footprint,LCSC Part #,Qty' --group-by 'Value,Footprint,LCSC' --exclude-dnp top.kicad_sch

# Optional
kicad-cli pcb export ipc2581 -o board.xml --version C board.kicad_pcb
kicad-cli pcb export odb -o board-odb.zip --compression zip board.kicad_pcb
kicad-cli pcb export step -o board.step board.kicad_pcb         # enclosure fit check
kicad-cli pcb render -o board.png board.kicad_pcb               # raytraced image (see --help for view options)
kicad-cli pcb export pdf -o pdf/ -l F.Fab,Edge.Cuts board.kicad_pcb   # assembly drawing (see --help)
```
KiCad 10 adds `--variant <name>` to bom/gerbers/pos/ipc2581/odb for design variants.

IPC-D-356 netlist: available from the GUI (File → Fabrication Outputs). A CLI command for it was not confirmed in the 10.0 CLI reference — check `kicad-cli pcb export --help`.

## Position-file header mapping (assembler template)
KiCad CSV: `Ref, Val, Package, PosX, PosY, Rot, Side` → typical assembler: `Designator, Mid X, Mid Y, Rotation, Layer`. Rename columns; keep mm. Then correct rotations per part in the assembler's preview (KiCad library zero orientation ≠ assembler tape orientation). Community plugins exist that apply rotation tables automatically — still verify visually.

## Fab-notes template (`fab-notes.txt`)
```
Board:           <board-name> rev <REV>  (date YYYY-MM-DD)
Layers:          2
Material:        FR-4, standard Tg
Thickness:       1.6 mm
Outer copper:    1 oz (35 um)
Min track/space: 0.2 / 0.2 mm     Min drill: 0.3 mm (vias), finished hole sizes in drill file
Surface finish:  HASL lead-free  | ENIG
Solder mask:     green, both sides    Silkscreen: white, both sides
Via treatment:   tented
Outline:         Edge.Cuts layer (routed); internal cutouts: <yes/no>
Impedance ctrl:  none
Quantity:        <n>    Panelisation: single boards | panel <x>×<y>, V-score/mouse bites, rails <mm>
Electrical test: yes (flying probe)
Files:           Gerber X2 + Excellon (mm, absolute origin); drill map included
Assembly:        top side SMT; BOM + CPL attached; DNP parts excluded
Notes:           <anything unusual: castellated holes, edge plating, slot sizes>
```

## Panelisation basics
- Only panelise when the assembler requires it or boards are small (< ~50 × 50 mm) and numerous; many fabs panelise for you.
- **V-score**: straight lines only, through the whole panel; keep copper ≥ ~0.4 mm from the score line (check fab), no overhanging connectors.
- **Tabs + mouse bites**: for irregular outlines; a row of small NPTH holes per tab, sized to the fab's panel guide; they leave rough edges — keep parts away from tabs.
- Rails 5 mm with 3 fiducials and tooling holes for assembly.
- KiCad community tool KiKit automates panels (not bundled with KiCad; review before installing).

## Gerber review (don't skip)
Open every layer in GerbView or the fab's online viewer: outline closed; copper pours present (zones were filled); silk not over pads; drill hits centred on pads; no missing layers; board size matches.
