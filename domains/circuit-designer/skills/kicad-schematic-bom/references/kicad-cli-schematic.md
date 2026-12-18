# kicad-cli: schematic commands (KiCad 9 / 10)

Verified against the official reference manual (docs.kicad.org/10.0/en/cli/cli.html and 9.0). `kicad-cli` ships with KiCad. macOS path: `/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli`. Subcommands: `fp`, `jobset`, `pcb`, `sch`, `sym`, `version`. Always run `kicad-cli <cmd> --help` on the installed version before scripting; flags drift between majors.

## ERC
```sh
kicad-cli sch erc [options] project.kicad_sch
  -o, --output FILE           report file (default <input>.rpt / .json)
  --format report|json
  --units mm|in|mils
  --severity-all | --severity-error | --severity-warning | --severity-exclusions
  --exit-code-violations      exit 0 = clean, 5 = violations (use in CI)
  -D, --define-var NAME=VALUE override project text variables
```
CI pattern: `kicad-cli sch erc --severity-error --exit-code-violations --format json -o erc.json top.kicad_sch`

## BOM (CSV)
```sh
kicad-cli sch export bom [options] project.kicad_sch
  -o, --output FILE           default <input>.csv
  --preset NAME               saved BOM preset in the schematic, e.g. "Grouped By Value"
  --format-preset NAME        saved format preset, e.g. CSV
  --fields LIST               ordered fields; '*' = all. Default Reference,Value,Footprint,${QUANTITY},${DNP}
  --labels LIST               column headers for those fields
  --group-by LIST             group references when these fields match
  --sort-field FIELD          default Reference;  --sort-asc for ascending
  --filter STRING             remove lines matching filter
  --exclude-dnp               drop symbols with "Do not populate"
  --variant NAME              (10.x) design variant to output
  --field-delimiter / --string-delimiter / --ref-delimiter / --ref-range-delimiter
  --keep-tabs / --keep-line-breaks
```
Notes:
- `--include-excluded-from-bom` is **deprecated and has no effect in 10.0**.
- Quote `${QUANTITY}` in single quotes in POSIX shells so the shell does not expand it.
- Preset route: build the view in the Symbol Fields Table (GUI), save as preset, then `--preset "<name>"` in CI so GUI and CLI agree.

Example (assembler format):
```sh
kicad-cli sch export bom -o bom.csv \
  --fields 'Value,Reference,Footprint,LCSC,MPN,Manufacturer,${QUANTITY}' \
  --labels 'Comment,Designator,Footprint,LCSC Part #,MPN,Manufacturer,Qty' \
  --group-by 'Value,Footprint,LCSC' --exclude-dnp top.kicad_sch
```

## Legacy XML BOM (for Python BOM scripts / plugins)
```sh
kicad-cli sch export python-bom -o top-bom.xml top.kicad_sch
```

## Netlist
```sh
kicad-cli sch export netlist -o top.net --format kicadsexpr top.kicad_sch
# formats: kicadsexpr (default), kicadxml, cadstar, orcadpcb2, spice, spicemodel, pads, allegro
```
`--format spice` gives a SPICE netlist to run in standalone ngspice.

## PDF for review
```sh
kicad-cli sch export pdf -o schematic.pdf top.kicad_sch
# also --drawing-sheet, --define-var, --variant (10.x), theme/page options: see --help
```

## Jobsets (KiCad 9+)
Define all outputs once in a `.kicad_jobset` file (GUI: Jobsets), then:
```sh
kicad-cli jobset run --stop-on-error -f outputs.kicad_jobset project.kicad_pro
```
Good for "one command builds every deliverable" and CI.
