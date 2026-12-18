# OTA, partitions, reconnects and power

## Partition table example (8 MB flash)
```csv
# Name,    Type, SubType,  Offset,   Size
nvs,       data, nvs,      0x9000,   0x6000
otadata,   data, ota,      0xf000,   0x2000
phy_init,  data, phy,      0x11000,  0x1000
nvs_keys,  data, nvs_keys, 0x12000,  0x1000, encrypted
ota_0,     app,  ota_0,    0x20000,  0x300000
ota_1,     app,  ota_1,    0x320000, 0x300000
coredump,  data, coredump, 0x620000, 0x10000
storage,   data, littlefs, 0x630000, 0x1D0000
```
App partitions must be 64 KB aligned. Changing the table in the field needs a careful migration (usually not possible via OTA) — get it right before shipping.

## OTA state machine
```
download (esp_https_ota) → verify signature/size → set boot partition → reboot
→ new app: state PENDING_VERIFY → self-test (≤60 s)
   ok   → esp_ota_mark_app_valid_cancel_rollback()
   fail → esp_ota_mark_app_invalid_rollback_and_reboot()
   crash/WDT before marking → bootloader rolls back on next boot
```
- Server: serve a manifest `{version, url, sha256, min_battery, rollout_pct}`; device checks on boot and on a schedule with jitter.
- Staged rollout: 1 % → 10 % → 100 % with crash-rate gates.
- Keep the last two releases available for rollback.
- Delta OTA (`esp_delta_ota`) reduces download size for cellular/LoRa-constrained devices.

## Reconnect pattern
```
delay = min(cap, base * 2^attempt) ; sleep(random(0, delay))   # full jitter
base = 1 s, cap = 300 s; reset attempt on success
```
Use Wi-Fi and MQTT events, not polling. Distinguish auth failures (stop and signal) from transient failures (retry).

## MQTT conventions
- Topics: `<org>/<device-type>/<device-id>/{state,telemetry,cmd,ota}`; device subscribes only to its own `cmd`.
- LWT: `.../status` = `offline` retained; publish `online` retained after connect.
- Payload: compact JSON or CBOR with `ts`, `fw`, `seq`.
- Broker ACLs per device identity (client cert CN = device id).

## Power budgeting
| State | Typical draw (measure your board) |
|---|---|
| Wi-Fi TX bursts | hundreds of mA peak — size the regulator/bulk capacitor |
| Active CPU, radio off | tens of mA |
| Light sleep | ~1 mA range |
| Deep sleep (RTC timer) | ~10 µA on the chip; boards often 10–100× higher due to regulators/LEDs/USB-UART |
Example: 5 s awake at 80 mA + 295 s asleep at 0.02 mA per 300 s → avg ≈ (5×80 + 295×0.02)/300 ≈ 1.35 mA → 2000 mAh × 0.8 / 1.35 ≈ 1185 h ≈ 49 days. Cut awake time first (static IP, fast reconnect with saved BSSID/channel, batch sends).

## Watchdogs and diagnostics
- TWDT on app tasks; Interrupt WDT on by default; RTC WDT covers boot hangs.
- Core dump to flash → upload on next boot → decode with `idf.py coredump-info` using the matching `.elf`.
- Log `esp_reset_reason()` and uptime with every telemetry burst.
