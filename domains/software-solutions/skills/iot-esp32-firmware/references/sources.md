# Sources (checked 2026-12-18)

## Espressif
- ESP-IDF v6.0 release (Mar 2026; Picolibc, MbedTLS 4.x/PSA, breaking changes): https://developer.espressif.com/blog/2026/03/idf-v6-0-release/ and https://www.espressif.com/en/news/ESP_IDF_6.0
- ESP-IDF 6.0 migration guide: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/migration-guides/release-6.x/6.0/system.html
- Arduino-ESP32 3.3.x based on ESP-IDF 5.5: https://newreleases.io/project/github/espressif/arduino-esp32/release/3.3.0 and https://github.com/espressif/arduino-esp32/releases
- Arduino-ESP32 2.x → 3.0 migration: https://docs.espressif.com/projects/arduino-esp32/en/latest/migration_guides/2.x_to_3.0.html
- OTA and app rollback: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/ota.html
- esp_https_ota: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/esp_https_ota.html
- Partition tables: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/partition-tables.html
- Secure Boot V2: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/security/secure-boot-v2.html
- Flash encryption: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/security/flash-encryption.html
- NVS encryption: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/storage/nvs_encryption.html
- Security overview / production guide: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/security/security.html
- Sleep modes: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/sleep_modes.html
- Watchdogs: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/wdts.html
- ESP-MQTT: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/protocols/mqtt.html
- Certificate bundle: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/protocols/esp_crt_bundle.html
- esp-idf-sbom tool: https://github.com/espressif/esp-idf-sbom

## PlatformIO
- Arduino core 3.x not officially supported by platform-espressif32: https://github.com/platformio/platform-espressif32/issues/1225
- pioarduino fork: https://github.com/pioarduino/platform-espressif32

## Regulation and standards
- ETSI EN 303 645: https://www.etsi.org/deliver/etsi_en/303600_303699/303645/
- RED delegated regulation (EU) 2022/30 factsheet (applies 1 Aug 2025; EN 18031): https://www.gov.uk/government/publications/radio-equipment-regulations-2017/regulation-eu-202230-factsheet
- EN 18031 application guide (Spain, MTDFP): https://digital.gob.es/content/dam/portal-mtdfp/avance-digital/telecomunicacion-e-infraestructuras-digitales/areas_interes/equipos-telecomunicacion/documents/Guia-aplicacion-EN-18031.pdf
- CRA reporting (from 11 Sep 2026): https://digital-strategy.ec.europa.eu/en/policies/cra-reporting
- CRA overview (Ireland NCSC): https://ncsc.gov.ie/cra/
- UK PSTI product security regime: https://www.gov.uk/government/publications/the-uk-product-security-and-telecommunications-infrastructure-product-security-regime

Not verified: exact deep-sleep currents per chip (use the chip datasheet); 24-hour CRA early-warning wording (check Article 14 of Regulation (EU) 2024/2847); latest pioarduino release number.
