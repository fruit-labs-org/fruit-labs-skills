---
name: circuit-design-end-to-end
description: Runs a complete electronics project from requirements to a working, tested board: block diagram, power budget, component selection, KiCad schematic, ngspice simulation, design review, 2-layer layout, fab and assembly order, bring-up with a current-limited bench supply, test plan and revisions, with the KiCad project under git. Use when the user says "design a circuit", "build a PCB from scratch", "I want to make a device that…", "plan my hardware project", "bring-up plan", "how do I test my new board", "power budget", or "put my KiCad project in git".
license: MIT
metadata:
  author: Fruit Labs
  domain: circuit-designer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Circuit design end to end

You get a hardware project run the way a senior engineer runs it: written requirements, a block diagram and power budget that justify every major part, a reviewed KiCad schematic and 2-layer layout, a fab/assembly order package, and a bring-up and test record that proves each requirement — all versioned in git so the next revision starts from facts. The standard is: rev A powers up without smoke, every requirement has a measured pass/fail, and every change for rev B is written down with its reason. **Any mains-connected or hazardous-voltage design stops at a qualified electrical engineer** (see `references/mains-safety.md`).

## Intake
Defaults in **bold**; skip what's already answered.
1. What must the device do, measured how? (inputs, outputs, accuracy, update rate) → write 5–15 numbered requirements with numbers.
2. Power source? → **USB-C 5 V (sink, ≤ 500 mA without negotiation)** or a stated battery. **Mains → stop: certified AC-DC module + qualified engineer.**
3. Environment and size? → **indoor, 0–40 °C, enclosure-free prototype, ≤ 60 × 40 mm**.
4. Quantity and who assembles? → **5 prototypes, turnkey top-side SMT**.
5. Certification needed (product for sale)? → **No, prototype only**. If yes: EMC/safety plan with a test lab from the start.
6. Firmware/MCU preference? → **an MCU family the user already knows**; otherwise a mainstream part with good stock and free tools.

## Output levels
- `quick`: requirements list, block diagram, part shortlist, power budget.
- `standard` (default): plus schematic + layout via the two KiCad skills, order package, bring-up checklist.
- `detailed`: plus simulations of critical blocks, design-review records, full test plan mapped to requirements, rev-B change list.
- `expert`: plus worst-case/tolerance analysis, thermal estimates, EMC pre-compliance plan, DFM/DFT review, production test fixture outline.
- Audience: `beginner` explains each phase and tool; `pro` terse artefacts; `client-ready` adds a design report PDF and a one-page status.

## Workflow
1. **Requirements** (`requirements.md`, template in `references/requirements-and-power-budget.md`): numbered, measurable, with how each is tested. Freeze rev A scope.
2. **Block diagram:** blocks (power, MCU, sensors, interfaces, protection) with interface types and voltages on every arrow. Draw as the root KiCad sheet or a text diagram in the repo.
3. **Power budget:** table per rail: loads, typical and peak current, duty cycle → average; regulator choice (LDO when Vin−Vout small and current low; buck when (Vin−Vout)×I > ~0.5 W or battery life matters); dissipation and junction temperature; battery life = capacity × derating / average current.
4. **Component selection:** key parts first (MCU, sensors, regulator) with stock, lifecycle and second source (see `kicad-schematic-bom`). Read each datasheet's application circuit and layout guidelines — they define the schematic and placement.
5. **Schematic:** follow skill `kicad-schematic-bom` (hierarchical sheets, PWR_FLAG, fields, ERC 0, BOM).
6. **Simulation** of what's uncertain, not everything: filters, op-amp stages, transistor switches, RC timing, regulator stability with your caps (vendor models). KiCad's embedded **ngspice** (Simulator: OP, DC, AC, TRAN, NOISE, FFT…; models via `Sim.*` fields; generic parts in the `Simulation_SPICE` library) or standalone ngspice (`ngspice -b circuit.cir`). Details: `references/simulation-ngspice.md`.
7. **Design review** before layout: checklist from `kicad-schematic-bom`; second pair of eyes (human or a fresh agent session given only the PDF and requirements).
8. **Layout:** follow skill `kicad-pcb-2-layer-layout` (placement, GND plane, IPC-2221 widths, DRC, fab outputs).
9. **Order:** fab + assembly package, fab notes, BOM re-checked for stock on order day. Order a few extra bare boards for rework experiments. Record order parameters in `MEMORY`/notes in the repo, not prices.
10. **Bring-up** with `references/bring-up-test-plan.md`: visual inspection → resistance checks of rails to GND unpowered → current-limited bench supply power-up → rails → clocks → programming → peripherals one at a time. Log every measurement.
11. **Verification:** run the test plan against every requirement; record pass/fail with the measured value.
12. **Revisions:** every bodge, finding and wish goes into `CHANGES-revB.md` with the reason; tag the repo `revA-ordered`, `revA-bringup`; bump revision in the title block/silk.
13. **Version control:** KiCad project in git with the `.gitignore` and conventions in `references/kicad-git.md`; outputs per revision in `fab/revA/` (or release artefacts), not overwritten.

## Quality bar
- [ ] Every requirement is measurable and maps to a test with a recorded result.
- [ ] Power budget per rail with peak current; regulator dissipation and Tj computed within datasheet limits.
- [ ] Key parts: Active lifecycle, stock ≥ 10× build, second source or explicit single-source note.
- [ ] Schematic ERC 0 errors and reviewed; layout DRC 0 errors with fab rules; Gerbers viewed.
- [ ] Uncertain analog/power blocks simulated or prototyped, with results saved.
- [ ] Bring-up done with current limit set; first-power current recorded per rail.
- [ ] Project in git; fab outputs archived per revision; tags on ordered revisions.
- [ ] Mains/hazardous voltage: absent, or designed/reviewed by a qualified engineer (never self-certified).
- [ ] Certification route written down if the device will be sold (CE/UKCA/FCC/BIS/UL as relevant).

## Common mistakes
- **Skipping requirements** → endless redesign; "works" isn't testable. Write numbers first.
- **Power budget on typical currents** → brown-outs on radio bursts. Size regulators and bulk capacitance for peak (e.g. Wi-Fi TX peaks).
- **LDO overheating**: 12 V → 3.3 V at 200 mA = 1.74 W in a small package. Use a buck.
- **No current limit at first power-up** → a solder bridge burns traces/parts. Start at ~1.5–2× expected idle current.
- **No way to measure per-rail current or cut a rail** → add 0 Ω links / jumpers on rev A.
- **Changing schematic and PCB in separate branches** → painful merges of KiCad files. One person edits a board at a time; branch per revision, not per feature.
- **Committing generated junk / ignoring needed files** → commit `fp-lib-table`/`sym-lib-table` and project libraries; ignore backups, `fp-info-cache`, `*.kicad_prl`.
- **Simulating ideal parts and trusting it** → use vendor models; simulation complements, never replaces, a measurement.
- **Treating a pre-certified module as product certification** → the end product still needs its own conformity assessment.
- **Probing mains with a grounded scope** → see `references/mains-safety.md`: differential probe only, never defeat the scope earth.

## Verify before done
1. Show the requirements table with a result column filled (or "not yet tested" explicitly).
2. Show ERC/DRC reports (0 errors) and the output file list from the layout skill.
3. Show the bring-up log: current at first power, each rail measured vs expected (±5 % or as spec'd), ripple where relevant.
4. `git status` clean and `git tag` lists the revision; `.gitignore` present.
5. Read the intake answers back and confirm each is met or listed as open.

## Handover
- Repo: `requirements.md`, block diagram, `power-budget.md`, KiCad project + libraries, `sim/` (netlists, plots), `fab/revA/` package, `bringup-log.md`, `test-results.md`, `CHANGES-revB.md`, `README.md` with how to build outputs.
- Short status note: what works, what failed, what changes in rev B, open risks (incl. any certification needs).

## Examples
1. "I want a battery-powered temperature logger that runs a year on 2×AA and uploads over BLE. Design it end to end." → requirements, power budget showing average current and life, part shortlist, schematic/layout plan, bring-up plan.
2. "My board is back from the assembler. How do I bring it up safely?" → step-by-step bring-up with current limits, measurements to log, failure triage.
3. "Set up my KiCad project in git properly." → `.gitignore`, what to commit, tags per revision, output folders.
4. "I want to build a smart plug that switches 230 V." → stop: explains mains hazard, recommends certified module + qualified engineer and lab; offers help on the low-voltage control side only.

## References
- `references/requirements-and-power-budget.md` — templates for requirements and power budget, regulator decision guide.
- `references/simulation-ngspice.md` — KiCad simulator and standalone ngspice usage.
- `references/bring-up-test-plan.md` — smoke-test procedure, rail checks, test plan template, failure triage.
- `references/kicad-git.md` — git setup, `.gitignore`, revision conventions.
- `references/mains-safety.md` — mandatory for any mains or hazardous-voltage design.
- `examples/requirements-example.md` — a filled requirements + power budget sample.
- `references/sources.md` — sources.
