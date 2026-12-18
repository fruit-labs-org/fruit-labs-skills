---
name: kicad-schematic-bom
description: Draws a clean, reviewable KiCad schematic and exports a manufacturer-ready bill of materials (BOM) with MPN, manufacturer and distributor/LCSC fields, ERC passing and parts chosen for stock, lifecycle and second sources. Use when the user asks to "draw the schematic", "make a BOM", "export BOM from KiCad", "fix ERC errors", "PWR_FLAG error", "pick parts", "add LCSC part numbers", "hierarchical sheets", "decoupling caps", or wants a schematic design review in KiCad 9 or 10.
license: MIT
metadata:
  author: Fruit Labs
  domain: circuit-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# KiCad schematic and BOM

You get a KiCad (10.x, also valid for 9.x) schematic that a second engineer can review without asking questions, passes ERC with zero unexplained errors, links every symbol to a checked footprint, and exports a BOM that an assembler can quote from directly: one row per unique part with manufacturer, MPN and supplier part number, DNP handled, and each line in stock with a known lifecycle status. The standard is "a contract manufacturer can build it from the files alone".

## Intake
Ask only what changes the result. Defaults in **bold**.
1. KiCad version installed? → **10.x** (current stable line is 10.0.x; 9.x syntax is the same for the commands used here).
2. Who assembles? → **a low-cost turnkey assembler that uses LCSC numbers**; otherwise hand assembly (then Digi-Key/Mouser numbers).
3. Assembly side and technology? → **SMD on top only, 0603 passives minimum**, through-hole only for connectors.
4. Quantity and lifetime? → **prototype run of 5–50, design life 5 years** (drives lifecycle and second-source rigor).
5. Any mains voltage, high voltage (>60 V DC / >30 V AC RMS) or batteries over a few Wh? → **No**. If yes, read `mains-safety.md` in the `circuit-design-end-to-end` skill's references and stop: that part needs a qualified electrical engineer.
6. Existing block diagram / requirements? → if none, run `circuit-design-end-to-end` first or write a 10-line requirement list.

## Output levels
- `quick`: single-sheet schematic, ERC clean, BOM CSV with Reference/Value/Footprint/Qty.
- `standard` (default): hierarchical sheets per function, full fields (MPN, Manufacturer, LCSC or supplier PN), ERC report, BOM CSV, short design notes.
- `detailed`: plus part-selection table (stock, lifecycle, second source), power-tree page, test-point plan, design-review checklist filled.
- `expert`: plus worst-case notes (tolerances, derating), simulation of critical blocks, alternates column in BOM, variant/DNP strategy.
- Audience: `beginner` explains each ERC fix and why; `pro` terse checklist; `client-ready` adds a PDF schematic export and a BOM with a cover note.

## Workflow
1. **Project setup.** New project in its own folder, under git (see `circuit-design-end-to-end` for `.gitignore`). Title block: project, revision (`A`, `B`…), date, sheet name. Set text variables (`${REVISION}`) in Schematic Setup so every sheet updates.
2. **Libraries.** Use the KiCad official libraries first. Put custom symbols/footprints in a **project-local** library (`<project>.kicad_sym`, `<project>.pretty`) referenced via `${KIPRJMOD}`, never in a path on one machine. Imported vendor symbols: re-check pin numbers against the datasheet.
3. **Structure.** Root sheet = block diagram of hierarchical sheets (Power, MCU, Sensors, Connectors, …). Signal flow left→right, power top→bottom, GND down. One function per sheet; A4/A3 size.
4. **Connections.** Wires within a sheet; **local labels** for in-sheet nets; **hierarchical labels + sheet pins** between parent/child; **global labels** only for truly global nets (rails). Use power symbols for rails. Name every meaningful net (`I2C_SDA`, `VBUS`, `3V3`) — names appear in DRC and in the fab netlist.
5. **Power flags.** For each rail driven only by passive pins or a connector (e.g. `VBUS` from a USB connector, a rail after a ferrite/fuse), place a `PWR_FLAG`. ERC otherwise reports "Input Power pin not driven by any Output Power pins". Power nets do not pass through components, so a rail after an inline ferrite needs its own flag.
6. **Fields.** Add the same field set to every symbol (Symbol Fields Table, KiCad's spreadsheet view): `MPN`, `Manufacturer`, `LCSC` (or `Supplier`, `SupplierPN`), `Tolerance`/`Voltage` where it matters, `DNP` attribute for unfitted parts, *Exclude from BOM* for logos/test points/mounting holes. Fill values with full spec: `10k 1% 0402`, `100n 16V X7R 0402`.
7. **Footprints.** Assign every footprint (Footprint Assignment tool). For every non-passive, open the footprint and check **pin 1 and pin numbering match the symbol** against the datasheet package drawing. This is the single most expensive schematic error.
8. **Decoupling and support parts.** Per IC: 100 nF X7R per power pin close to the pin, plus bulk (1–10 µF) per rail per IC cluster; follow the datasheet's own recommendation first. Pull-ups on open-drain lines (I2C 2.2k–10k by bus speed/capacitance), reset RC, boot strapping, ESD on external connectors, test points on every rail and key bus.
9. **Part selection.** Use `references/part-selection-and-bom.md`: in stock in ≥ 10× needed quantity, *Active* lifecycle (not NRND/EOL), second source for every passive and common IC, basic-parts preference at turnkey assemblers.
10. **ERC.** Run in GUI or `kicad-cli sch erc --severity-error --exit-code-violations -o erc.rpt <project>.kicad_sch`. Exit code 5 = violations. Fix, or exclude with a written comment — never blanket-ignore.
11. **BOM export.** `kicad-cli sch export bom -o bom.csv --fields 'Reference,Value,Footprint,MPN,Manufacturer,LCSC,${QUANTITY},${DNP}' --labels 'Designator,Value,Footprint,MPN,Manufacturer,LCSC,Qty,DNP' --group-by 'Value,Footprint,MPN' --exclude-dnp <project>.kicad_sch`. More flags in `references/kicad-cli-schematic.md`. Rename headers to the assembler's template (e.g. `Comment, Designator, Footprint, LCSC Part #`).
12. **Review.** Fill `references/schematic-review-checklist.md`. Export PDF: `kicad-cli sch export pdf -o schematic.pdf <project>.kicad_sch` (see the CLI reference) for reviewers.

## Quality bar
- [ ] ERC: 0 errors; every warning fixed or excluded with a comment.
- [ ] Every symbol has a footprint; every IC/connector footprint pin-mapped against the datasheet (initials + date in notes).
- [ ] Every non-DNP BOM line has Manufacturer + MPN + supplier PN; no blank cells.
- [ ] Every line: lifecycle Active, stock ≥ 10× build quantity at time of export (date noted).
- [ ] Passives fully specified (value, tolerance, voltage, dielectric, package); MLCC voltage rating ≥ 2× rail for X7R/X5R DC-bias derating.
- [ ] Every rail has PWR_FLAG or an output-power driver, a net name, and a test point.
- [ ] Decoupling per datasheet on every IC power pin.
- [ ] Net names on all inter-sheet signals; no unlabelled wires crossing sheets.
- [ ] Title block revision and date match the export.
- [ ] Mains/hazardous-voltage content flagged for qualified review (or absent).

## Common mistakes
- **"Input Power pin not driven" ERC error** → rail comes from a connector/passive. Add `PWR_FLAG`; don't change the IC pin type to passive to hide it.
- **Footprint pin order ≠ symbol** (SOT-23 transistors, LDO SOT-223 variants, USB-C, MOSFETs) → generic symbols assume one pinout. Check the specific MPN's datasheet; prefer symbols tied to a specific footprint.
- **Labels that look connected but aren't**: label text with a trailing space, or a wire end that only touches a label's body. ERC "Label not connected" — zoom and fix.
- **Global labels everywhere** → impossible to trace. Use hierarchical labels; reserve global for rails.
- **MLCC DC-bias**: a 10 µF 6.3 V 0402 biased at 5 V can lose well over half its nominal capacitance. Check the manufacturer's DC-bias curve; go larger package or higher voltage.
- **Generic values in BOM** ("10uF") → assembler substitutes the cheapest part with wrong voltage. Always full spec + MPN.
- **DNP parts still in BOM** or fitted by the assembler → set the DNP attribute and export with `--exclude-dnp`.
- **Stock checked once, ordered weeks later** → re-check on order day; keep alternates in an `Alt_MPN` field.
- **Duplicate references after copying sheets** → run Annotate; check the BOM for repeated designators.

## Verify before done
1. Show the ERC report summary (errors = 0) from `kicad-cli sch erc --exit-code-violations` (exit 0) or the GUI.
2. Open `bom.csv`: count lines, confirm no empty MPN/supplier cells (e.g. `python3 -c "import csv;r=list(csv.DictReader(open('bom.csv')));print([x['Designator'] for x in r if not x['MPN']])"` prints `[]`).
3. Cross-check total Qty against the number of placed non-DNP symbols.
4. Spot-check 3 footprints (largest IC, a connector, a transistor) pin 1 against datasheets.
5. Walk the review checklist and report anything open.

## Handover
- `<project>.kicad_pro/.kicad_sch` (+ sheets), project-local libraries.
- `schematic.pdf`, `erc.rpt`, `bom.csv` (assembler header format), part-selection notes with stock date.
- Filled design-review checklist and list of open questions.

## Examples
1. "Draw a KiCad schematic for an ESP32-S3 board powered from USB-C with a 3.3 V LDO and an I2C temperature sensor." → hierarchical sheets (Power, MCU, Sensor, USB), PWR_FLAG on VBUS, decoupling per datasheet, BOM with LCSC numbers.
2. "ERC says 'Input Power pin not driven by any Output Power pins' on +5V. Fix it." → explanation, PWR_FLAG placement, re-run ERC, report clean.
3. "Export a BOM from my KiCad project in the format the assembler wants (Comment, Designator, Footprint, LCSC Part #)." → kicad-cli command with fields/labels, header mapping, empty-cell check.
4. "Review my schematic before I send it to layout." → filled checklist with findings ranked by severity.

## References
- `references/kicad-cli-schematic.md` — exact `kicad-cli sch` commands and flags (ERC, BOM, netlist, PDF). Read before scripting exports.
- `references/part-selection-and-bom.md` — choosing parts, lifecycle, second sources, BOM columns, decoupling rules. Read at step 8–11.
- `references/schematic-review-checklist.md` — the review checklist. Use at step 12.
- `examples/bom-template.csv` — BOM column template.
- `references/sources.md` — sources and verification notes.
