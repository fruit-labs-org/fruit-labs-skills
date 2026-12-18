# Schematic design-review checklist

Mark each item Y / N / N/A, add a note for every N. Severity: **S1** board won't work or is unsafe, **S2** works with rework, **S3** cosmetic/documentation.

## Documentation
- [ ] Title block: project, revision, date, sheet names; revision history note
- [ ] Block diagram / root sheet shows all sheets and main signal flow
- [ ] Every non-obvious choice has a text note (why this value, which app-note)

## Power
- [ ] Power tree documented: source → regulators → loads, with current per rail
- [ ] Each regulator's input range covers worst-case input incl. transients
- [ ] Regulator dissipation computed: LDO P = (Vin − Vout) × I; junction temp within limits
- [ ] Input protection: reverse polarity, over-current (fuse/PTC), ESD/surge on external input
- [ ] Every rail: PWR_FLAG or driven, net name, test point, bulk + local decoupling
- [ ] Power sequencing / enable pins tied (no floating EN)
- [ ] Mains or hazardous voltage? → flagged for a qualified engineer (see mains-safety reference)

## ICs and pins
- [ ] Every IC pin connected or intentionally NC (no-connect flag)
- [ ] No floating CMOS inputs (pull-up/down on unused inputs per datasheet)
- [ ] Reset, boot/strap pins at correct levels; programming interface accessible
- [ ] Open-drain lines have pull-ups (one set per bus)
- [ ] Logic levels compatible across every interface (3.3 V vs 5 V, VIH/VIL)
- [ ] Crystal load capacitors computed: C = 2 × (CL − Cstray)

## Connectors and external world
- [ ] Pinout matches the mating cable/board; pin 1 orientation documented
- [ ] ESD protection on every external signal; series resistors where helpful
- [ ] USB: CC resistors (5.1k pull-downs for a sink on USB-C), D+/D− routed as a pair, VBUS protection
- [ ] Mechanical: mounting holes (GND or isolated, decided)

## Parts and BOM
- [ ] Every symbol has footprint; IC/connector/transistor pinouts verified against datasheet
- [ ] Passives fully specified; MLCC DC-bias and voltage derating checked
- [ ] Every BOM line: MPN, manufacturer, supplier PN, Active lifecycle, stock date
- [ ] DNP parts marked with the attribute; exclude-from-BOM parts are intentional
- [ ] ERC: 0 errors; exclusions commented

## Testability and bring-up
- [ ] Test points on rails, GND, clocks, key buses
- [ ] Current-measurement option per rail (0 Ω link or jumper) on first prototypes
- [ ] Status LED on main rail and one MCU GPIO
- [ ] Debug UART exposed
