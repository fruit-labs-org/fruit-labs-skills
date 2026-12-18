# Circuit designer

Electronics design in KiCad 10 from requirements to a tested board: schematic and BOM, 2-layer layout with IPC-2221 sizing, fab/assembly outputs, simulation and bring-up.
Mains or hazardous-voltage work is always routed to a qualified electrical engineer; these skills never certify a design as safe.

- **circuit-design-end-to-end** (starter): requirements → power budget → parts → schematic → ngspice simulation → review → layout → order → bring-up and test → revisions, with the KiCad project in git.
- **kicad-schematic-bom** (starter): clean hierarchical KiCad schematic, ERC passing, fields (MPN, manufacturer, LCSC/supplier), part selection, and assembler-ready BOM export with `kicad-cli`.
- **kicad-pcb-2-layer-layout** (starter): 2-layer placement and routing, IPC-2221 trace width/spacing (tested calculator script), DFM for low-cost fabs, Gerber X2/Excellon/position files via `kicad-cli`, fab notes, panelisation basics.

See `CHEATSHEET.md` for the one-page rules.
