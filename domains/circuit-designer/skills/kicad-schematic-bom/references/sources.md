# Sources (checked 2026-12-18)

| Topic | Source | What was verified |
|---|---|---|
| KiCad 10 release | https://www.kicad.org/blog/2026/03/Version-10.0.0-Released/ | 10.0.0 released March 2026; design variants, new CLI features |
| KiCad 10 point releases | https://www.kicad.org/blog/2026/10/KiCad-10.0.8-Release/ | 10.0.x is the current stable line (10.0.8, Oct 2026); BOM `--preset` CLI fix |
| kicad-cli reference (10.0) | https://docs.kicad.org/10.0/en/cli/cli.html | `sch erc`, `sch export bom` (incl. `--variant`, `--exclude-dnp`, deprecated `--include-excluded-from-bom`), `sch export pdf`, `jobset run`, macOS binary path |
| kicad-cli reference (9.0) | https://docs.kicad.org/9.0/en/cli/cli.html | full flag lists for `sch export bom`, `python-bom`, `netlist` formats, ERC exit code 5 |
| Schematic editor manual (10.0) | https://docs.kicad.org/10.0/en/eeschema/eeschema.html | PWR_FLAG explanation, DNP / Exclude from BOM attributes, Symbol Fields Table as BOM tool, ERC label/sheet checks |
| Assembler BOM/CPL format | https://jlcpcb.com/help/article/how-to-generate-the-bom-and-centroid-file-from-kicad | BOM needs Comment, Designator, Footprint, LCSC Part #; CPL headers Designator, Mid X, Mid Y, Rotation, Layer |

## Not verified here (practitioner knowledge, check per part)
- MLCC DC-bias loss and derating factors: read each manufacturer's DC-bias curve.
- Pull-up value ranges and decoupling defaults are common practice; the IC datasheet always wins.
- Lifecycle terms (Active, NRND, EOL) vary by manufacturer; check the manufacturer's product page.
