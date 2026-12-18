# Bring-up and test plan (low-voltage boards)

For anything mains-connected: do not follow this alone — `mains-safety.md` applies and a qualified engineer leads bring-up.

## Kit
Current-limited bench supply, multimeter, oscilloscope (10× probes, short ground spring for ripple), magnifier/microscope, thermal camera or fingertip *only on low-voltage boards*, ESD mat and strap, programmer/debugger, USB isolator if the board talks to a PC during power experiments.

## Procedure (log every step in `bringup-log.md`)
1. **Visual:** orientation of ICs/diodes/electrolytics, solder bridges on fine pitch, missing parts vs BOM, tombstoned passives, correct part on each rail regulator.
2. **Unpowered resistance:** each rail to GND. Expect from hundreds of Ω up (depends on loads); **near 0 Ω = short**, stop and find it. Input to GND too.
3. **First power (smoke test):** bench supply at nominal input voltage, **current limit ≈ 1.5–2× expected idle current** (e.g. 50–100 mA for a small MCU board). Power on, watch current for 2–3 s. If it hits the limit: off, find the short (thermal camera at low current, or touch-test on low-voltage only).
4. **Rails:** measure every rail at its test point: within tolerance (typ ±5 % or regulator spec). Check ripple with scope (20 MHz bandwidth limit, short ground). Check sequencing / enable timing if specified.
5. **Raise current limit** to expected peak + margin once rails are right.
6. **Clocks and reset:** crystal oscillating (probe carefully — probe capacitance can stop it; use 10× probe), reset line released.
7. **Programming:** connect debugger, read device ID, flash a blink + UART hello firmware.
8. **Peripherals one by one:** I2C scan (expected addresses), SPI ID reads, ADC on known input, USB enumeration, radio at low power.
9. **Full-function and requirement tests** (table below), then **stress:** temperature extremes, minimum/maximum input voltage, peak load, long run.
10. Bodges: document each (photo, what, why) in `CHANGES-revB.md`.

## Log template
```
Board SN: 001  rev A  date YYYY-MM-DD  tester: <initials>
Input: 5.00 V, limit 100 mA → idle 23 mA OK
3V3 TP1: 3.31 V (spec 3.3 ±3 %) OK; ripple 18 mVpp
Crystal 32.768 kHz: OK  |  Debugger ID read: OK
I2C scan: 0x48 found (expected 0x48) OK
Issues: D2 LED reversed on silk (rev B fix)
```

## Test plan template (`test-results.md`)
| Req | Test | Setup | Expected | Measured | Pass |
|---|---|---|---|---|---|
| R1 | Peak input current | 5.0 V supply, radio TX loop | ≤ 400 mA | | |

## Failure triage
- Current limit hit at power-on → short or reversed part. Inject limited current, find hot spot; check reversed diodes/ICs and bridges first.
- Rail low → regulator in current limit, wrong feedback resistors, load short, dropout at low input.
- Rail high → missing feedback connection, wrong resistor values, LDO with no minimum load.
- MCU won't program → power, reset, boot pins, debug pin swap (SWDIO/SWCLK, TX/RX), wrong footprint pinout.
- Intermittent → solder joints, crystal load caps, insufficient bulk capacitance on radio bursts (watch rail on scope while transmitting).
