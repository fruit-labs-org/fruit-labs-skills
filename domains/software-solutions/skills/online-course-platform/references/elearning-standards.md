# E-learning interoperability standards

| Standard | What it does | Use when | Watch out |
|---|---|---|---|
| SCORM 1.2 | Package (zip + `imsmanifest.xml`) + JS runtime API in the LMS frame | Importing legacy/authoring-tool content | `cmi.suspend_data` limited to 4,096 chars; one score; browser-only, same-origin API discovery |
| SCORM 2004 (4th ed.) | Adds sequencing/navigation, larger suspend data | Content that needs sequencing rules | Complex, inconsistent LMS support for sequencing |
| xAPI (IEEE 9274.1.1-2023, "xAPI 2.0") | Statements "actor verb object" sent to an LRS over REST | Tracking learning anywhere: apps, simulations, offline, real-world | Needs a Learning Record Store; no launch/packaging rules by itself; 1.0.3 statements remain compatible |
| cmi5 | xAPI profile adding launch, packaging and LMS rules (pass/complete/waive) | New tracked content where SCORM would have been used | Needs an LMS with cmi5 support + LRS |
| LTI 1.3 / LTI Advantage | Secure launch (OIDC + JWT) of an external tool from an LMS, plus Names & Roles, Assignment & Grade Services, Deep Linking | Plug your tool into school/university LMSs, or embed third-party tools | Register keys per platform (client_id, deployment_id, JWKS URL); test with 1EdTech reference implementation; certification optional but expected by institutions |
| Open Badges 3.0 | Verifiable credentials for achievements | Employer-verifiable certificates | Needs issuer keys and hosting of verification |
| QTI 3.0 | Question/test interchange | Moving question banks between systems | Partial support in many tools |

## Practical rules
- Authoring tools (Storyline, Rise, Captivate, iSpring, H5P) export SCORM 1.2, SCORM 2004, xAPI and often cmi5 — pick cmi5 if your LMS supports it, else SCORM 1.2 for maximum compatibility.
- Serve SCORM content same-origin with the LMS page, or use a dispatch service; cross-origin iframes break API discovery.
- LTI 1.3 security: validate `iss`, `aud`, `nonce`, `exp`, signature via platform JWKS; reject replays; state cookie with `SameSite=None; Secure` for third-party iframe launches.
- xAPI: use registered verbs (ADL vocabulary) and a profile; send statements in batches; never put PII in activity IDs.
