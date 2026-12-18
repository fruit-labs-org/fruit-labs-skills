# Example: BLE temperature logger, rev A (filled sample)

## Requirements
| ID | Requirement | Priority | Test method |
|---|---|---|---|
| R1 | Runs ≥ 12 months on 2 × AA alkaline at 20 °C, 1 sample/min, BLE upload every 15 min | Must | Measure average current over 1 h with a power analyser; compute life |
| R2 | Temperature −10…50 °C, ±0.5 °C | Must | 3-point comparison with reference thermometer |
| R3 | Board ≤ 50 × 35 mm, fits battery holder footprint | Must | Gerber dimensions, test fit |
| R4 | Field firmware update over BLE | Should | OTA update succeeds 10/10 |

## Power budget (3V0 rail from 2 × AA via buck-boost)
| Load | Current | Duty | Average |
|---|---|---|---|
| MCU+radio sleep | 3 µA | ~100 % | 3.0 µA |
| Sensor conversion | 150 µA for 10 ms each minute | 0.017 % | 0.03 µA |
| BLE upload burst | 8 mA for 2 s every 15 min | 0.22 % | 17.8 µA |
| Regulator quiescent | 1 µA | 100 % | 1.0 µA |
| **Total** | | | **≈ 22 µA** |

Life ≈ 2000 mAh (usable, conservative for AA alkaline at low drain) × 0.75 derating / 0.022 mA ≈ 68 000 h ≈ 7.8 years on paper → limited in practice by battery shelf life and self-discharge; R1 (12 months) passes with wide margin. Values are illustrative; take real numbers from datasheets and measurement.

## Decisions
- Buck-boost instead of LDO: battery voltage 3.2 V → 1.8 V crosses 3.0 V output.
- Sensor with I2C and one-shot mode: lowest average current.
- No mains, no hazardous voltage: standard bring-up applies.
