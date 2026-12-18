# Sources (checked 2026-12-18)

| Topic | Source | What was verified |
|---|---|---|
| KiCad 10 release / current stable | https://www.kicad.org/blog/2026/03/Version-10.0.0-Released/ , https://www.kicad.org/blog/2026/10/KiCad-10.0.8-Release/ | 10.0 released March 2026; 10.0.8 in Oct 2026 |
| kicad-cli (10.0) | https://docs.kicad.org/10.0/en/cli/cli.html | `pcb drc` (`--schematic-parity`, `--refill-zones`, `--save-board`, exit code 5), `pcb export gerbers/drill/pos/ipc2581/odb/step/pdf`, `pcb render`, `--variant`, `--generate-tenting`, macOS path |
| kicad-cli (9.0) | https://docs.kicad.org/9.0/en/cli/cli.html | full flag lists for gerbers, drill, pos (default units inches; gerber pos can't do `both`) |
| KiCad PCB Calculator | https://docs.kicad.org/10.0/en/pcb_calculator/pcb_calculator.html | track width tool uses IPC-2221 formulas |
| IPC-2221C spacing table | https://gitlab.com/kicad/code/kicad/-/raw/master/pcb_calculator/calculator_panels/panel_electrical_spacing_ipc2221.cpp | Table 6-1 values, 8 columns B1–B5/A6–A8, per-volt increments > 500 V; comment "values come from IPC2221C Dec 2023" |
| Spacing table (2221B, 3 columns) | https://www.smpspowersupply.com/ipc2221pcbclearance.html | cross-check of B1/B2/B4-style values; IPC gives values only to 500 V natively |
| IPC-2221 trace formula | https://www.advancedpcb.com/en-us/tools/trace-width-calculator/ | k = 0.048 / 0.024, b = 0.44, c = 0.725, 1.378 mil/oz; fit range 35 A, 400 mil, 10–100 °C, 0.5–3 oz |
| IPC-2152 | https://www.electronics.org/TOC/IPC-2152.pdf | title "Standard for Determining Current Carrying Capacity in Printed Board Design", August 2009; charts for internal and external conductors combined |
| Fab A capabilities | https://jlcpcb.com/capabilities/pcb-capabilities | 2-layer min trace/space, drill, via, annular ring, edge clearance, silk, mask bridge |
| Fab B capabilities | https://www.pcbway.com/capabilities.html | min trace/space 0.1 mm, drill 0.15 mm, annular ring 0.15 mm, silk 0.15 mm / 0.8 mm |
| Assembler BOM/CPL headers | https://jlcpcb.com/help/article/how-to-generate-the-bom-and-centroid-file-from-kicad | CPL headers, rotation correction via plugin option |
| Mains safety | see `mains-safety.md` sources below | |

## Mains safety sources
- IEC webstore (official standard texts): https://webstore.iec.ch — IEC 62368-1, IEC 60664-1, IEC 60384-14. Standard texts are paywalled; concepts in `mains-safety.md` are stated at definition level only, with no spacing values.

## Not verified / practitioner knowledge
- Script's sanity value (1 A/10 °C/1 oz ext ≈ 11.8 mil ≈ 0.30 mm) is computed from the verified formula; matches common calculators.
- Fiducial size (1 mm dot, 2–3 mm opening), recommended "margin" rules (0.2/0.2 mm, 0.3/0.6 mm vias), V-score copper keep-back ~0.4 mm and 2-layer routing practice are common industry practice, not read from a single cited page. Check the assembler's own guide.
- Solder mask not counting as coating for B4/B5: conservative practice; confirm in the standard.
- IEC 62368-1 replacing IEC 60950-1 and IEC 60065: widely known; exact transition dates per market not re-verified in this session.
