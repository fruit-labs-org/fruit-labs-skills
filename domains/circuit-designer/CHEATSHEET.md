# Circuit designer cheat sheet (KiCad 10, checked 2026-12-18)

## Flow
Requirements (numbers + test) → block diagram → power budget (peak + average) → key parts (stock, lifecycle, 2nd source) → schematic + ERC → simulate the uncertain blocks → review → layout + DRC → Gerbers viewed → order → bring-up with current limit → test vs requirements → rev B change list.

## Schematic rules
- Hierarchical sheets per function; hierarchical labels between sheets; global labels only for rails.
- `PWR_FLAG` on every rail fed only by a connector or passive (fixes "Input Power pin not driven by any Output Power pins").
- Every symbol: footprint, `MPN`, `Manufacturer`, supplier/`LCSC` field; DNP as attribute.
- Verify footprint pin numbering vs symbol vs datasheet for every IC, transistor, connector.
- 100 nF per power pin + bulk per rail; MLCC voltage ≥ 2× rail (DC bias).
- Parts: Active lifecycle, stock ≥ 10× build, alternate MPN recorded, stock date noted.

## kicad-cli (exit code 5 = violations)
```sh
kicad-cli sch erc --severity-error --exit-code-violations -o erc.rpt top.kicad_sch
kicad-cli sch export bom -o bom.csv --fields 'Reference,Value,Footprint,MPN,LCSC,${QUANTITY}' \
  --labels 'Designator,Comment,Footprint,MPN,LCSC Part #,Qty' --group-by 'Value,Footprint,MPN' --exclude-dnp top.kicad_sch
kicad-cli pcb drc --schematic-parity --refill-zones --severity-error --exit-code-violations -o drc.rpt board.kicad_pcb
kicad-cli pcb export gerbers -o gerbers/ board.kicad_pcb          # X2 by default
kicad-cli pcb export drill -o gerbers/ --format excellon -u mm --excellon-separate-th --generate-map board.kicad_pcb
kicad-cli pcb export pos -o positions.csv --format csv --units mm --side both --exclude-dnp board.kicad_pcb
kicad-cli sch export netlist --format spice -o sim/block.cir top.kicad_sch
kicad-cli jobset run -f outputs.kicad_jobset project.kicad_pro
```
`pos` defaults to inches: always `--units mm`. Run `--help` on the installed version first.

## IPC-2221 trace width
`I = k·ΔT^0.44·A^0.725`, A in mil², k = 0.048 external / 0.024 internal; width = A / (oz × 1.378) mil.
- 1 oz external, ΔT 10 °C: 0.5 A ≈ 0.12 mm · 1 A ≈ 0.30 mm · 2 A ≈ 0.78 mm · 3 A ≈ 1.37 mm. Add ~25 %.
- Fit valid to 35 A, 10–100 °C, 0.5–3 oz. Conservative; IPC-2152 (2009) is the newer standard.
- Also check voltage drop: 1 oz ≈ 0.5 mΩ per square.
- Script: `python3 scripts/ipc2221.py width --current 2 --rise 10 --oz 1`.

## IPC-2221 functional spacing (B2 external uncoated, A7 leads uncoated, < 3050 m)
0–15 V: 0.1 / 0.13 mm · 16–30 V: 0.1 / 0.25 · 31–50 V: 0.64 / 0.4 · 51–100 V: 0.64 / 0.5 · 101–150 V: 0.64 / 0.8 · 151–300 V: 1.25 / 0.8 · 301–500 V: 2.5 / 1.5 (IPC-2221C).
**Not a safety standard.** Mains isolation follows IEC 62368-1 / the product standard.

## 2-layer layout
- Bottom = near-solid GND; signals on top; short bottom jumps; stitch GND vias every ~5–10 mm.
- Never route a signal over a split/slot in its return plane.
- Placement first: power loops tiny, crystal close, decoupling at pins with via to GND, connectors + ESD at edge.
- Thermal reliefs on pour pads (solid only for high current/thermal pads).
- Tent vias; no via-in-pad on standard process.
- 3 fiducials for machine assembly; pin-1/polarity marks visible after placement.
- Refill zones before DRC and plotting; check Gerbers + drill in a viewer.

## Fab limits (standard 2-layer, 1 oz; re-check on order day)
- Absolute: 0.1/0.1 mm track/space, 0.15 mm drill, annular 0.15–0.18 mm min, copper-edge 0.2 mm, silk 0.15 mm line / 0.8–1.0 mm text.
- Design to: 0.2/0.2 mm, via 0.3/0.6 mm, copper-edge 0.3 mm, silk text ≥ 1 mm.
- Assembler CPL headers: `Designator, Mid X, Mid Y, Rotation, Layer`; fix rotations in the assembler preview.

## Bring-up
1. Visual, then rail-to-GND resistance unpowered (≈ 0 Ω = short, stop).
2. Bench supply, current limit ≈ 1.5–2× expected idle; watch the first seconds.
3. Rails ±5 % at test points, ripple with short ground spring.
4. Clock, reset, debugger ID, blink; then peripherals one by one. Log everything.

## Mains and high-voltage safety (hard rules)
- **Stop:** any mains-connected design needs a qualified electrical engineer; never call it safe without professional review.
- Prefer a **certified pre-built AC-DC module**; design only the low-voltage side.
- Creepage (surface) and clearance (air) per **IEC 62368-1** — larger than IPC-2221; depend on working voltage, pollution degree, material group, altitude; mains-to-user needs double/reinforced insulation (basic is not enough). PCB slots increase creepage.
- Fuse first after the inlet; MOV after the fuse; **X/Y capacitors only safety-rated (IEC 60384-14)**; bleeder across X caps.
- Protective earth on accessible metal (Class I) or double/reinforced insulation (Class II); proper enclosure and strain relief.
- Rated isolation parts across the barrier; clear keep-out on all layers.
- Measuring: **never ground a scope probe on a mains-referenced node** — use a rated differential probe; never defeat scope earth; isolation transformer on the DUT.
- Never work live; discharge and verify capacitors; one-hand rule; no rings; not alone.
- Selling it: CE / UKCA / FCC / UL / BIS (as relevant) via a qualified engineer and accredited lab; a certified module does not certify the product.

## Git
Commit `.kicad_pro/.kicad_sch/.kicad_pcb`, lib tables, project libraries, `.kicad_dru`, docs. Ignore backups, `fp-info-cache`, `*.kicad_prl`, `.history`. Tag `revA-ordered`; outputs in `fab/revA/`.
