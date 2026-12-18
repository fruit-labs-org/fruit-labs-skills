---
name: iot-esp32-firmware
description: Writes and ships production firmware for ESP32-family and Arduino-class boards with ESP-IDF, Arduino-ESP32 or PlatformIO. Covers partition tables, Wi-Fi provisioning, MQTT over TLS, OTA updates with rollback, secure boot and flash encryption, NVS, deep sleep and battery budgets, watchdogs, logging, factory test, and baseline IoT security rules (ETSI EN 303 645, EU RED EN 18031, EU Cyber Resilience Act, UK PSTI). Use it when the user asks for "ESP32 firmware", "Arduino code", "IoT device", "sensor node", "smart home device", "OTA update", "MQTT", "deep sleep battery life" or "make my ESP32 secure".
license: MIT
metadata:
  author: Fruit Labs
  domain: software-solutions
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# IoT and ESP32 / Arduino firmware

You get firmware that boots reliably, recovers from bad updates, reconnects by itself, sleeps when it should, and has no default passwords or plaintext secrets — plus the build, flash and factory steps to reproduce it. The bar: a device left alone for a year keeps working, and a broken OTA can't brick it.

## Intake

1. **Hardware:** exact chip/module (ESP32, -S3, -C3, -C6, -C5, -H2, -P4; or AVR/RP2040 Arduino), flash/PSRAM size, sensors/actuators and their buses, power source. Default: ESP32-S3 module, 8 MB flash, USB power.
2. **Framework:** ESP-IDF, Arduino-ESP32, or Arduino as an ESP-IDF component? Default: **ESP-IDF v5.5** for products (v6.0 is current but has breaking changes — pick it for new designs only after checking every component); Arduino-ESP32 **3.3.x** (on IDF 5.5) for prototypes and simple devices.
3. **Connectivity and backend:** Wi-Fi, BLE, Thread/Zigbee, LoRa, cellular? MQTT broker or HTTPS API? Cloud (AWS IoT, Azure IoT, own broker)? Default: Wi-Fi + MQTT over TLS to the client's broker.
4. **Power:** mains or battery? Target battery life and reporting interval? Default: mains; if battery, deep sleep between readings and a measured budget.
5. **Fleet and updates:** how many devices, how are they provisioned and updated? Default: BLE or SoftAP provisioning app, HTTPS OTA from the client's server with signed images.
6. **Market:** sold to consumers in the EU/UK? Default: assume yes → security baseline required (see `references/security-compliance.md`); get compliance sign-off from a test lab.

## Output levels

- **quick:** single sketch/app, reads sensor, publishes over MQTT/HTTP, credentials in config, serial logs.
- **standard (default):** structured project (components), custom partition table, provisioning, MQTT/TLS with reconnect/backoff, OTA with rollback, NVS config, watchdogs, deep sleep if battery, unit tests on logic, build script, README.
- **detailed:** standard + secure boot v2 + flash encryption plan (dev and release modes), NVS encryption, device identity (per-device certs), factory test firmware, power measurements, CI builds, crash dump upload.
- **expert:** detailed + fleet OTA with staged rollout and anti-rollback, SBOM, vulnerability handling process (CRA), manufacturing line scripts (eFuse burn, cert injection), RF/EMC pre-compliance notes, long-run soak tests.
- **Audience:** `beginner` = wiring diagram + Arduino IDE steps; `pro` = IDF project + Kconfig; `client-ready` = datasheet-style product notes, provisioning guide, compliance checklist.

## Workflow

1. **Project setup.**
   - IDF: `idf.py create-project <name>`, `idf.py set-target esp32s3`, `idf.py menuconfig`. Pin the IDF version in README and CI (Docker `espressif/idf:v5.5.x`).
   - Arduino: Boards Manager "esp32 by Espressif" 3.3.x; or PlatformIO — note official PlatformIO `espressif32` still targets Arduino core 2.x; for 3.x use the community **pioarduino** platform (pin a release).
2. **Partition table** (`partitions.csv`) for OTA: `nvs`, `otadata`, `phy_init`, `ota_0`, `ota_1` (each ≥ 1.25× app size), optional `nvs_keys` (NVS encryption), `coredump`, data (`spiffs`/`littlefs`). Never ship `factory`-only layouts on devices that need OTA.
3. **Config and secrets:** user config in NVS (namespaced keys, versioned schema); no Wi-Fi passwords or API keys in source; per-device credentials injected at manufacturing or provisioning. Enable NVS encryption when flash encryption is on.
4. **Provisioning:** Espressif provisioning (BLE or SoftAP) with security scheme 2 (SRP6a) or 1 with a per-device proof-of-possession printed on the label; Improv-Wi-Fi for web flashing hobby devices. No shared default PoP or password.
5. **Networking:** event-driven Wi-Fi with exponential backoff + jitter (cap ~5 min); MQTT via `esp-mqtt` with TLS, server verification via the certificate bundle (`esp_crt_bundle_attach`) or pinned CA; mutual TLS with per-device certs for cloud IoT; QoS 1 for state, retained "online"/LWT "offline"; time sync (SNTP) before TLS when certificate dates matter.
6. **OTA with rollback:**
   - `CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE=y`; new image boots in `ESP_OTA_IMG_PENDING_VERIFY`; run self-test (Wi-Fi up, broker reachable, sensors OK) then `esp_ota_mark_app_valid_cancel_rollback()`; on failure `esp_ota_mark_app_invalid_rollback_and_reboot()`.
   - Download with `esp_https_ota` over HTTPS; signed images (secure boot) so only your key's builds run; optional anti-rollback (`secure_version` eFuse) for security fixes.
   - Never update during low battery; resume or restart cleanly on power loss.
7. **Security hardening** (production): Secure Boot V2 + flash encryption **release mode**, JTAG/UART download disabled or secured per chip, debug logs reduced. eFuse burns are **irreversible**: rehearse on sacrificial boards, keep signing keys in an HSM/offline, document the line process. See `references/security-compliance.md`.
8. **Reliability:** Task Watchdog on all long-running tasks; no blocking in ISRs; stack high-water checks (`uxTaskGetStackHighWaterMark`); brownout detector on; core dump to flash and upload on next boot; reset reason logged (`esp_reset_reason()`).
9. **Power (battery):** deep sleep with timer/GPIO/ext wake; keep small state in RTC memory (`RTC_DATA_ATTR`); turn off sensors via a load switch; batch transmissions; measure with a power profiler, don't estimate from datasheets alone. Budget: `avg_current = Σ(current_i × time_i) / period` → `life_h = capacity_mAh × 0.8 / avg_mA`.
10. **Test and release:** host unit tests (Unity / `idf.py --preview set-target linux` where supported), hardware-in-loop smoke test, 72 h soak, OTA A→B→A, power-cut during OTA, Wi-Fi drop, broker down. Version via `PROJECT_VER`/git describe; release artifacts: `.bin`, `.elf` (for crash decoding), SBOM, changelog.

## Quality bar

- [ ] No universal default passwords/PoP; per-device credentials (ETSI EN 303 645 provision 5.1; UK PSTI; EN 18031).
- [ ] All network traffic TLS with server verification; no `skip_cert_common_name_check` or insecure flags in release.
- [ ] OTA signed, over HTTPS, with rollback verified by test (bad image → device returns to previous).
- [ ] Secure boot + flash encryption (release mode) on production units, or a written risk acceptance.
- [ ] Secrets in encrypted NVS or secure element; none in source/git (`grep` clean).
- [ ] Task watchdog enabled; no task can starve others; reset reasons logged.
- [ ] Reconnect logic survives Wi-Fi/broker outages of hours without reboot loops.
- [ ] Battery devices: measured current profile and life estimate documented.
- [ ] Vulnerability disclosure contact and support period published (CRA / PSTI expectation).
- [ ] SBOM generated (`esp-idf-sbom` or equivalent) for each release.
- [ ] Factory reset clears user data and credentials.

## Common mistakes

- **OTA partitions too small** for the next feature release — first big update fails in the field. Fix: leave ≥25 % headroom; monitor binary size in CI.
- **Rollback enabled but app never marks itself valid** → reboots into old image after every update. Fix: explicit self-test and `mark_app_valid` call.
- **Burning flash-encryption/secure-boot eFuses on the first board while experimenting** → bricked or permanently dev-mode boards. Fix: dev mode first, script the line process, rehearse.
- **Blocking `delay()` loops with Wi-Fi** → watchdog resets that look random. Fix: event-driven code, FreeRTOS tasks, feed WDT properly.
- **Reconnect storms:** a fleet retries every second after a broker outage and DDoSes it. Fix: exponential backoff with jitter.
- **Deep sleep current far above datasheet** because a regulator, LED or sensor stays powered. Fix: measure the board, gate peripherals, hold GPIO states.
- **Arduino core 2.x code on 3.x** — LEDC/timer APIs changed and some libraries break. Fix: follow the 2.x→3.0 migration guide; pin library versions.
- **Clock not set before TLS** → certificate "not yet valid". Fix: SNTP sync first, or disable time checks only for pinned certs.
- **Logging Wi-Fi passwords/tokens over serial.** Fix: redact; lower log level in release.

## Verify before done

Show output for:
1. `idf.py build size` (or PlatformIO size) — app fits OTA slot with ≥25 % headroom.
2. Serial log of first boot → provisioning → MQTT connected → data published (broker side: `mosquitto_sub -v -t '<topic>/#'` with TLS).
3. OTA test: good image applies and is marked valid; deliberately broken image (self-test fails) rolls back; power cut mid-download recovers.
4. Outage test: broker stopped 30 min → device reconnects with backoff, no reboot loop.
5. 24–72 h soak: no resets (`esp_reset_reason` log), heap stable.
6. Battery devices: power profiler capture of one wake cycle + computed life.
7. Production config: `espefuse.py summary` (on a sacrificial unit) shows secure boot/flash encryption as planned; `grep -rniE "password|secret|token" main/` returns only config key names.

## Handover

- Source repo, pinned toolchain (Docker image/tag), `sdkconfig.defaults`, `partitions.csv`, build/flash scripts.
- Release artifacts per version: `.bin`, `.elf`, SBOM, changelog, signed manifest for OTA.
- Provisioning guide, factory test procedure, manufacturing (eFuse/cert) procedure, key custody notes (where keys live, who holds them — no keys in the handover).
- Wiring diagram/pinout, power budget, compliance checklist with open items for the test lab.

## Examples

1. "Write ESP32 firmware for a temperature/humidity sensor that reports to MQTT every 5 minutes on battery." → IDF project, deep sleep timer wake, sensor power gating, MQTT/TLS publish, measured battery-life estimate, OTA on wake when flagged.
2. "Add secure OTA updates to our Arduino ESP32 product." → partition change plan, HTTPS OTA with signed images, rollback self-test, migration path for devices in the field.
3. "We're selling a smart plug in Europe — what does the firmware need for compliance?" → gap analysis against EN 303 645 / EN 18031 / CRA timeline, provisioning without default passwords, update policy, vulnerability disclosure, SBOM.
4. "My ESP32 keeps rebooting randomly." → reset-reason logging, core dump decode, watchdog/brownout/stack analysis, fix and soak test.

## References

- `references/security-compliance.md` — secure boot, flash encryption, NVS encryption, and EU/UK rules; read before production.
- `references/ota-and-power.md` — OTA design, partition examples, power budgeting, reconnect patterns.
- `references/sources.md` — URLs for versions, APIs and regulations.
