# Simulation with ngspice (KiCad embedded or standalone)

ngspice is the open-source SPICE simulator KiCad embeds (latest release noted: ngspice 47, August 2026). Manual: https://ngspice.sourceforge.io/docs.html

## When to simulate (and when not)
- Yes: filters and op-amp stages (gain, phase margin, noise), RC timing, transistor/MOSFET switching, LED/current-sense networks, start-up of regulators with vendor models, tolerance sweeps.
- Rarely useful: digital logic, MCU behaviour, anything whose model you don't have. A breadboard or evaluation board can be faster.
- Never: as a substitute for safety analysis of mains circuits.

## In KiCad (Schematic editor → Inspect → Simulator)
- Analyses: **OP** (DC operating point), **DC** sweep, **AC** small-signal, **TRAN** transient, **PZ** pole-zero, **NOISE**, **SP** (S-parameter), **FFT**, and **Custom** (raw SPICE commands).
- Model fields on symbols: `Sim.Device`, `Sim.Type`, `Sim.Params`, `Sim.Library` (model file, path relative to project), `Sim.Name` (model/subcircuit name), `Sim.Pins` mapping, IBIS: `Sim.Ibis.Pin`, `Sim.Ibis.Model`. Edit via Symbol Properties → Simulation Model.
- `Simulation_SPICE` symbol library: sources (VDC, VSIN, VPULSE…), generic NPN/PMOS/OPAMP etc.; models in `Simulation_SPICE.sp` (e.g. `kicad_builtin_opamp`).
- Mark parts that have no model (connectors, mounting holes, MCU) with **Exclude from simulation**.
- Keep a separate simulation sheet or a copy of the circuit block with sources, so the production schematic stays clean.

## Standalone (scriptable, good for CI or sweeps)
Export a SPICE netlist: `kicad-cli sch export netlist --format spice -o sim/block.cir top.kicad_sch`, then add analysis/control lines, or write the deck by hand:
```spice
* RC low-pass, fc = 1/(2*pi*R*C) ≈ 1.59 kHz
V1 in 0 AC 1 PULSE(0 3.3 0 1n 1n 1m 2m)
R1 in out 1k
C1 out 0 100n
.control
ac dec 20 10 1meg
meas ac f3db WHEN vdb(out)=-3
tran 10u 5m
wrdata sim/rc_tran.txt v(out)
.endc
.end
```
Run headless: `ngspice -b sim/rc.cir` (batch mode). Save plots/data in `sim/` and commit the deck, not huge raw files.

## Model hygiene
- Use the manufacturer's SPICE model (op-amps, regulators, MOSFETs); note model version and source URL in a comment.
- Check model pin order against the symbol (`Sim.Pins`) — the commonest simulation bug.
- Convergence trouble: add realistic series resistance/ESR, avoid ideal switches with zero rise time, set `.options` only after fixing the circuit.
- Tolerance: run a Monte Carlo or at least min/max corner of key resistors/caps when accuracy matters.
