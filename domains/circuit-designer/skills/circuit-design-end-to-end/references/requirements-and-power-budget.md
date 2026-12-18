# Requirements and power budget

## Requirements template (`requirements.md`)
| ID | Requirement (measurable) | Priority | Test method | Result |
|---|---|---|---|---|
| R1 | Operates from USB-C 5 V, draws ≤ 400 mA peak | Must | Bench supply 5.0 V, measure peak over 1 min of radio use | |
| R2 | Measures temperature −10…50 °C, ±0.5 °C | Must | Compare to reference thermometer at 3 points | |
| R3 | Board ≤ 60 × 40 mm, 4 × M3 holes | Must | Gerber dimensions | |
| R4 | ESD on external connector pins (IEC 61000-4-2 level as decided) | Should | Pre-compliance or lab | |

Rules: one number per requirement; "Must/Should/Could"; each has a test; scope frozen per revision.

## Block diagram (text form is fine)
```
USB-C ──5V──> [Protection: fuse/PTC, TVS, reverse] ──VBUS──> [Buck/LDO 3V3] ──3V3──> MCU, sensor
                                                                   MCU ──I2C 400k──> sensor
                                                                   MCU ──USB FS───> USB-C D+/D−
```
Every arrow: signal type, voltage, speed.

## Power budget template (`power-budget.md`)
| Rail | Load | Typ (mA) | Peak (mA) | Duty | Avg (mA) | Notes |
|---|---|---|---|---|---|---|
| 3V3 | MCU active | 40 | 350 (radio TX) | 5 % | | datasheet table x.y |
| 3V3 | MCU sleep | 0.01 | | 95 % | | |
| 3V3 | Sensor | 0.5 | 1 | 100 % | | |
| **3V3 total** | | | **peak sum** | | **Σ avg** | regulator sized for peak × 1.3 |

Average = Σ (current × duty). Battery life (h) ≈ usable capacity (mAh) × derating (0.7–0.8 for temperature, ageing, cut-off) / average (mA). Include regulator quiescent current — it often dominates in sleep.

## Regulator decision guide
- **LDO** when (Vin − Vout) × I < ~0.3–0.5 W for small packages, low noise needed, or simplicity matters. Check dropout at minimum Vin, quiescent current for battery designs, and output-capacitor stability requirements.
- **Buck** when dissipation would be high, Vin ≫ Vout, or battery life matters (efficiency 85–95 % typical at mid load; check light-load mode).
- **Boost / buck-boost** when the battery crosses the output voltage (e.g. Li-ion 3.0–4.2 V → 3.3 V).
- Dissipation: P = (Vin − Vout) × I (+ Vin × Iq). Tj = Ta + P × θJA (θJA from the datasheet, which assumes a specific copper area — your board may be worse).
- Layout-sensitive: buck converters (hot loop) — follow the datasheet layout example exactly.

## Component shortlist record
| Function | Part (MPN) | Why | Stock/lifecycle (date) | Second source |
|---|---|---|---|---|
