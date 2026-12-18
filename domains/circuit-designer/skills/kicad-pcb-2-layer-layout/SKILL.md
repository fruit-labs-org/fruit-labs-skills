---
name: kicad-pcb-2-layer-layout
description: Lays out a 2-layer PCB in KiCad and produces a fab and assembly package (Gerber X2, Excellon drill, pick-and-place, BOM, fab notes) that passes DRC and the fab's DFM rules. Covers placement, IPC-2221 trace width and spacing, ground return paths, thermal reliefs, fiducials and panelisation. Use when the user asks to "lay out the PCB", "route the board", "trace width for 2 A", "export Gerbers", "generate drill files", "pick and place file", "DRC errors", "get my board ready for JLCPCB/PCBWay", or "2-layer layout review".
license: MIT
metadata:
  author: Fruit Labs
  domain: circuit-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# KiCad 2-layer PCB layout and fab outputs

You get a 2-layer board, laid out in KiCad 10 (9.x compatible), that passes DRC with the fab's own limits loaded as rules, has a solid ground reference under every signal, traces sized by IPC-2221 with margin, and a zipped fab package (Gerber X2 + Excellon + drill map), an assembly package (CPL/position + BOM) and a fab-notes file. The standard is: the fab's DFM check returns no errors, the assembler's placement preview shows every part correctly rotated, and the board works on first power-up when the schematic is right.

## Intake
Defaults in **bold**; skip what the brief answers.
1. Board size and mechanical constraints (enclosure, mounting holes, connector positions)? → **smallest rectangle that fits, 4 × M3 holes at corners, connectors on one edge**.
2. Fab and assembler? → **low-cost fab, standard 2-layer: 1.6 mm FR-4, 1 oz outer copper, HASL lead-free or ENIG for fine pitch, green mask**.
3. Highest current and voltage on the board? → **< 2 A, < 30 V**. Any mains or > 60 V DC: stop, read `references/mains-safety.md`, require a qualified engineer.
4. Fast or sensitive signals (USB, Ethernet, RF, switch-mode regulator, precision analog)? → **USB 2.0 full-speed and one buck converter**.
5. Assembly: who and which sides? → **turnkey SMT, top side only; through-hole hand-soldered**.
6. Quantity? → **5 prototypes**; panelise only if the assembler requires it or > ~50 small boards.

## Output levels
- `quick`: placed and routed board, DRC clean, Gerbers + drill.
- `standard` (default): plus fab rules loaded, ground pour strategy, trace-width table, CPL + BOM, fab notes, 3D check.
- `detailed`: plus placement rationale, return-path review, test-point plan, thermal estimate, DFM checklist filled.
- `expert`: plus impedance-controlled pairs with the fab's stack-up, panel design with rails/fiducials/mouse bites, IPC-2581/ODB++ output, layout review report.
- Audience: `beginner` explains each rule; `pro` terse; `client-ready` adds PDF assembly drawings and a renders folder.

## Workflow
1. **Board setup** (Board Setup dialog): physical stack-up 2 layers 1.6 mm; Constraints = the fab's minimums **plus margin** (see `references/dfm-fab-rules.md`; default design rules: 0.2 mm track/space, 0.3 mm via drill / 0.6 mm via pad, 0.3 mm copper-to-edge, 0.15 mm silk-to-pad). Net classes: `Default` 0.2 mm, `Power` width from the script below, `HV` with clearance from the standard if any.
2. **Trace widths:** `python3 scripts/ipc2221.py width --current 2 --rise 10 --oz 1` → minimum width; round up and add ~25 %. For a reverse check: `... current --width-mm 0.5`. Also check voltage drop on long power runs.
3. **Outline and mechanics first:** Edge.Cuts closed outline (rounded corners 1 mm), mounting holes with keep-outs, connectors locked at their mechanical positions, import enclosure DXF if any. Lock them.
4. **Placement (80 % of layout quality):** group by schematic sheet; critical loops first — switch-mode regulator power loop (input cap, switch, diode/FET, inductor) as small as possible; crystal ≤ 5 mm from MCU pins with no traces under it; decoupling caps at each power pin with via to GND right at the cap; connectors and their ESD parts at the edge; analog away from switching nodes. All SMD on top for single-sided assembly. Uniform orientation of polarised parts.
5. **Ground strategy for 2 layers:** make **bottom a near-solid GND plane**; route signals on top, short jumps on bottom crossing at right angles and kept short. Pour GND on top too and **stitch top/bottom GND with vias** (grid roughly every 5–10 mm, plus beside every layer change of a fast signal). Never route a signal across a slot or split in the plane under it — return current follows the signal path directly underneath.
6. **Routing order:** power and high-current paths → sensitive/fast signals (USB D+/D− as a pair, matched length within a few mm for full-speed) → everything else. 45° corners (cosmetic, not electrical, below GHz). Use wide traces or pours for power. Thermal reliefs on pads in pours (hand-solderable); solid connection only for high-current/thermal pads with thermal vias.
7. **Silkscreen and fab layer:** refdes readable, not on pads (fab clips silk on mask openings), pin 1 / polarity markers visible after assembly, board name + revision + date, `${REVISION}` text variable. Fiducials: 3 global fiducials (1 mm copper dot, 2 mm mask opening is common practice) for machine assembly unless the assembler says they're optional.
8. **Vias:** tent signal vias (cover with mask) unless they're test points; never via-in-pad on a standard 2-layer process (solder wicks away) unless the fab offers plugged/capped vias.
9. **DRC:** refill zones (B) then DRC with *test for parity between PCB and schematic* on. CLI: `kicad-cli pcb drc --schematic-parity --refill-zones --severity-error --exit-code-violations -o drc.rpt board.kicad_pcb` (exit 5 = violations). Fix all errors; review warnings (courtyard overlap, silk over copper).
10. **Outputs:** run `scripts/export_fab.sh <board.kicad_pcb> <top.kicad_sch> <new_out_dir>` (use `--dry-run` first to print the exact `kicad-cli` commands). Details and flags in `references/fab-outputs.md`. Write `fab-notes.txt` from the template there.
11. **Check outputs, not the CAD:** open Gerbers + drill in GerbView or the fab's online viewer; upload to the fab's DFM check; in the assembler's placement preview correct any rotated parts.

## Quality bar
- [ ] DRC (zones refilled, schematic parity on): 0 errors, 0 unconnected items.
- [ ] Design rules ≥ fab minimums + margin (IPC-6012 Class 2 product assumption unless stated).
- [ ] Every power trace width ≥ IPC-2221 result for its current at ≤ 10–20 °C rise, plus margin; script output saved.
- [ ] Functional spacing ≥ IPC-2221 Table 6-1 for the working voltage (`ipc2221.py spacing`); hazardous voltage spacing set by a qualified engineer per IEC 62368-1/product standard.
- [ ] Continuous GND reference under every fast/sensitive trace; stitching vias present.
- [ ] Decoupling caps ≤ ~2 mm from their pins with direct via to GND.
- [ ] Copper ≥ 0.3 mm from board edge (≥ fab minimum 0.2 mm), and no copper under V-score lines.
- [ ] Silk not on pads; text ≥ 1.0 mm height, ≥ 0.15 mm line.
- [ ] Courtyards don't overlap; connectors overhang the edge only where intended.
- [ ] 3 fiducials (or assembler confirms not needed); pin-1 marks visible after placement.
- [ ] Gerbers viewed layer by layer; drill file aligns with copper; outline closed.
- [ ] CPL rotations confirmed in assembler preview.

## Common mistakes
- **Pick-and-place parts rotated 90°/180° at the assembler** → KiCad footprint zero-orientation ≠ the assembler's library orientation. Check every part in their 3D/placement preview and apply their rotation corrections (or a plugin that applies them); diodes/LEDs/ICs are the usual victims.
- **Slots or splits in the bottom GND plane** under signals → large loop area, EMI and noise. Keep bottom layer for GND; route jumpers short.
- **Thermal reliefs missing on hand-soldered pads in big pours** → cold joints. Keep reliefs; solid only where current/thermal needs it.
- **Silkscreen on pads / tiny text** → clipped or unreadable. Respect 0.15 mm line, ≥ 1 mm text.
- **Courtyard overlap** ignored → parts physically collide or the machine can't place. Treat as error.
- **Forgetting fiducials or tooling holes** when the assembler needs them → extra charges or refusal.
- **Unfilled zones at export** → Gerbers with no pours. Always refill before DRC and plot (`--refill-zones`).
- **Copper too near edge / under V-score** → exposed copper, shorts to enclosure.
- **Untented vias next to fine-pitch pads** → solder bridges/wicking.
- **Acid traps:** acute copper angles were a concern with old etch processes; modern etch processes make them a non-issue — don't waste time on them.
- **Wrong drill origin / mixed units** between Gerber and drill → offset holes. Export both with the same origin (absolute default) and check in a viewer.
- **Reading IPC-2221 internal-layer values as exact** → they're conservative; IPC-2152 is the newer data. On 2 layers only the external formula applies.

## Verify before done
1. `python3 scripts/ipc2221.py selftest` passes; show the width table you used.
2. DRC report: 0 errors (paste the summary).
3. List the output files; open Gerbers + drill in a viewer and confirm each layer, the outline, hole alignment.
4. Fab DFM upload: no errors (or each warning explained).
5. Assembler placement preview: every polarised part's orientation checked against silkscreen.
6. Compare the fab notes against the intake answers (thickness, copper, finish, colour, quantity).

## Handover
- `board.kicad_pcb` + project; `fab/` zip (Gerbers, drill, drill map); `assembly/` (positions.csv, bom.csv); `fab-notes.txt`; `drc.rpt`; trace-width table; 3D render (`kicad-cli pcb render`); list of open risks.

## Examples
1. "Lay out this ESP32 sensor board on 2 layers, 50 × 40 mm, USB-C on the short edge, for JLCPCB assembly." → placed/routed board, bottom GND plane, Gerber/drill/CPL/BOM package, fab notes.
2. "What trace width do I need for 3 A on 1 oz outer copper with 10 °C rise?" → script run, result with margin and IPC-2152 caveat.
3. "Generate fab outputs from my KiCad board with the command line." → `export_fab.sh --dry-run`, then real run, viewer check list.
4. "Review my 2-layer layout before I order." → checklist of findings (returns, decoupling, DFM, silk, fiducials) by severity.

## References
- `references/dfm-fab-rules.md` — fab minimums (verified pages), recommended rules, DFM checklist. Read at step 1 and before ordering.
- `references/ipc-2221.md` — trace-width formula, spacing table, IPC-2152 notes. Read at step 2.
- `references/fab-outputs.md` — exact kicad-cli export commands, file list, fab-notes template, panelisation. Read at step 10.
- `references/mains-safety.md` — mandatory for any mains/high-voltage design.
- `scripts/ipc2221.py` — width/current/spacing calculator (tested). `scripts/export_fab.sh` — ERC/DRC + output export (dry-run tested).
- `examples/fab-notes.txt` — filled fab-notes example.
- `references/sources.md` — sources.
