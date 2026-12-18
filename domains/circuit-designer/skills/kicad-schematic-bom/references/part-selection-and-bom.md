# Part selection and BOM

## Decision guide: picking a part
1. **Function and spec first** (from the datasheet, not the distributor summary): absolute max, recommended operating range, package thermal resistance, tolerances over temperature.
2. **Availability:** stock at two or more distributors, or at the assembler, ≥ 10× build quantity. For production, look at lead time too.
3. **Lifecycle:** *Active* only. Avoid *NRND* (not recommended for new designs), *Last time buy*, *Obsolete*. Check on the manufacturer page, not only the distributor.
4. **Second source:** passives, LDOs, MOSFETs, logic, op-amps → pin-compatible alternates exist; record one in `Alt_MPN`. Single-source parts (MCUs, sensors, PMICs) → accept consciously and note it.
5. **Assembler library:** turnkey assemblers split parts into "basic" (pre-loaded, no extra feeder setup) and "extended" (extra setup per unique part). Prefer basic parts for passives; it reduces setup on every order.
6. **Package:** 0603/0402 passives for hand-rework friendliness (0603) vs density (0402). Avoid QFN/BGA if the user will hand-solder. Avoid packages the assembler can't place (check their capabilities).
7. **Derating defaults:** MLCC voltage ≥ 2× working (DC bias), electrolytic ≥ 1.5× working and check ripple current/temperature life, resistor power ≤ 50 % of rating, MOSFET V_DS ≥ 1.5× max bus incl. transients, diode/regulator junction temperature with margin.

## Field schema (add to every symbol)
| Field | Example | Notes |
|---|---|---|
| Value | `100n 16V X7R` | human-readable spec, shown on schematic |
| Footprint | `Capacitor_SMD:C_0402_1005Metric` | library:footprint |
| Manufacturer | `<manufacturer>` | |
| MPN | `<exact orderable part number>` | incl. packaging suffix if it matters |
| LCSC / SupplierPN | `C<number>` | assembler or distributor PN |
| Alt_MPN | second source | optional |
| Tolerance / Voltage / Dielectric | `1%`, `16V`, `X7R` | where the value alone is ambiguous |
| DNP (attribute) | — | set attribute, not a text field |
| Datasheet | URL | built-in field |

## BOM CSV columns (assembler-ready)
`Designator, Qty, Value/Comment, Footprint, Manufacturer, MPN, Supplier PN (LCSC/Digikey/Mouser), Alt_MPN, DNP, Notes`
- One row per unique MPN; designators comma-separated.
- Turnkey assemblers typically require at least `Comment, Designator, Footprint, <their part #>`; rename headers with `--labels`.
- Keep a master BOM in the repo (with alternates and notes); export the assembler variant per order.

## Decoupling and support parts (defaults; datasheet overrides)
- 100 nF X7R per power pin, closest to the pin; one 1–10 µF bulk per rail per IC cluster; regulators: input/output capacitors exactly as the datasheet's stability section requires (some LDOs need ESR in a window).
- Ferrite bead + caps for analog supply (AVDD) filtering; check the bead's DC current rating and impedance at DC current.
- I2C pull-ups: one set per bus, 2.2k (fast, short) to 10k (slow, low power).
- ESD/TVS diode on every connector pin that leaves the board; reverse-polarity protection (P-MOSFET or Schottky) on DC input; fuse or PTC on external power.
- Test points: every rail, GND, reset, UART TX/RX, programming interface.
- Programming/debug header always fitted on prototypes.

## Lifecycle and stock record (paste into design notes)
```
Checked on YYYY-MM-DD at <distributor/assembler>:
U1 <MPN> Active, stock N, alt: <MPN or none>
...
```
