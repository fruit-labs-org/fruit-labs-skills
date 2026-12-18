# Sources (checked 2026-12-18)

| Topic | Source | What was verified |
|---|---|---|
| KiCad 10 release | https://www.kicad.org/blog/2026/03/Version-10.0.0-Released/ | 10.0 released March 2026 |
| KiCad current point release | https://www.kicad.org/blog/2026/10/KiCad-10.0.8-Release/ | 10.0.8 (Oct 2026) |
| KiCad simulator | https://docs.kicad.org/10.0/en/eeschema/eeschema.html | embedded ngspice; analyses OP, DC, AC, TRAN, PZ, NOISE, SP, FFT, Custom; fields `Sim.Device`, `Sim.Type`, `Sim.Params`, `Sim.Library`, `Sim.Name`, `Sim.Ibis.Pin`, `Sim.Ibis.Model`; `Simulation_SPICE` library and `Simulation_SPICE.sp` |
| kicad-cli | https://docs.kicad.org/10.0/en/cli/cli.html | `sch export netlist --format spice`, `sch erc`/`pcb drc` exit codes, `jobset run`, `sch/pcb export pdf` |
| ngspice | https://ngspice.sourceforge.io/news.html , https://ngspice.sourceforge.io/docs.html | ngspice 47 released 11 Aug 2026; manual location |
| KiCad .gitignore | https://raw.githubusercontent.com/github/gitignore/main/KiCad.gitignore | ignore list incl. `fp-info-cache`, `*.kicad_prl`, `.history` (KiCad 9+), and that it ignores all `*.csv`/`*.xml` |
| IPC-2221 / layout | see `kicad-pcb-2-layer-layout/references/sources.md` | |
| Safety standards | https://webstore.iec.ch (IEC 62368-1, IEC 60664-1, IEC 60384-14) | definition-level concepts only; no spacing values reproduced |

## Not verified / practitioner knowledge
- `Sim.Pins` field (pin mapping) is used in KiCad 7+ but was not in the 10.0 manual excerpt read; check in the Simulation Model dialog.
- `ngspice -b` batch mode and the `.control` syntax in the example deck are standard ngspice usage; the deck was not executed here (ngspice not installed on the authoring machine).
- Bring-up current limits, ±5 % rail tolerance, battery derating 0.7–0.8 and regulator thresholds are engineering rules of thumb; the datasheet and requirements override them.
- Certification marks named (CE, UKCA, FCC, BIS, UL) are examples; scope per product and market must be set by a compliance engineer.
