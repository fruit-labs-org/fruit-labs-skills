# Device security and compliance

## ESP32 platform security
| Feature | What it does | Notes |
|---|---|---|
| Secure Boot V2 | Bootloader and app must be signed (RSA-3072 or ECDSA depending on chip) | Keys: up to 3 digests in eFuse on newer chips (revocation). Keep private keys offline/HSM. |
| Flash encryption | AES-XTS encryption of flash contents with an eFuse key | **Development mode** allows re-flashing plaintext via UART (limited count); **Release mode** locks it. Choose per batch. |
| NVS encryption | Encrypts NVS key-value data | HMAC-based scheme on chips with HMAC peripheral; or `nvs_keys` partition protected by flash encryption. |
| Anti-rollback | `secure_version` in app vs eFuse counter | Prevents downgrading to a vulnerable build. Burns eFuse bits; plan the number space. |
| Digital Signature / HMAC peripherals | Keep device private key unreadable by software | Use for TLS client auth (DS peripheral) on supported chips. |
| JTAG / download mode | Debug and flashing access | Disable or secure (`Secure Download Mode`) in production. |

eFuse burning is **one-way**. Rehearse the full sequence on spare boards; script it (`espefuse.py`, or let the bootloader do it on first boot); record a per-device log without secrets.

## Production line (outline)
1. Flash factory image (signed) → first boot generates/enables flash encryption and secure boot per config.
2. Inject per-device identity (certificate + key into DS/secure element or encrypted NVS) — generate keys on device where possible.
3. Print label with device ID and provisioning PoP / QR (unique per device).
4. Run factory test firmware (sensors, radio RSSI, buttons, LEDs) → record pass/fail.

## Baseline rules (consumer IoT)
**ETSI EN 303 645** provisions (13 categories): no universal default passwords; vulnerability disclosure policy; keep software updated; store credentials securely; communicate securely; minimise attack surface; software integrity; protect personal data; resilience to outages; examine telemetry; easy user data deletion; easy installation/maintenance; validate input.

**EU Radio Equipment Directive delegated act (EU) 2022/30** — applies from **1 Aug 2025** to internet-connected radio equipment. Harmonised standards **EN 18031-1/-2/-3** (network protection, privacy, fraud) cited with restrictions (e.g. EN 18031-2 default-password clauses) — restricted clauses mean a notified body may be needed.

**EU Cyber Resilience Act (Regulation (EU) 2024/2847)**:
- Reporting of actively exploited vulnerabilities and severe incidents via ENISA's Single Reporting Platform from **11 Sep 2026** (applies to products already on the market too); early warning within 24 h — confirm in the regulation text.
- Essential requirements, conformity assessment and CE marking under CRA from **11 Dec 2027**.
- Expect: secure by default, security updates for the support period, SBOM, vulnerability handling process, technical documentation.

**UK PSTI regime** (in force since 29 Apr 2024): no universal default/easily guessable passwords; published way to report vulnerabilities; stated minimum security-update period.

Compliance is a legal/conformity matter: use this as an engineering checklist and get the test lab or notified body to confirm.

## Firmware checklist mapping
- [ ] Unique credentials per device (EN 303 645 5.1, PSTI, EN 18031)
- [ ] Vulnerability disclosure page + `security.txt` on the vendor site (5.2, PSTI, CRA)
- [ ] Signed OTA with rollback and a published support period (5.3, CRA)
- [ ] Secrets in DS/HMAC/secure element or encrypted NVS (5.4)
- [ ] TLS 1.2+ with verification; no plaintext protocols (5.5)
- [ ] Unused services/ports/debug interfaces disabled (5.6)
- [ ] Secure boot (5.7); factory reset wipes personal data (5.11)
- [ ] SBOM per release and CVE monitoring of components (CRA)
