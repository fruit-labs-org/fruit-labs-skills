# Store assets and limits (checked 2026-12-18; re-check the official pages before a big shoot)

## Apple App Store

| Asset | Spec |
|---|---|
| App icon | 1024×1024 PNG in the asset catalog, no transparency, no rounded corners (system masks) |
| iPhone 6.9" screenshots | Accepted portrait sizes: 1320×2868, 1290×2796, 1260×2736 (landscape = swapped). Required set for iPhone apps |
| iPad 13" screenshots | 2064×2752 or 2048×2732 portrait (landscape swapped). Required if the app runs on iPad |
| Count | 1–10 per device set |
| Scaling | If the UI is the same across sizes, provide the largest set; App Store Connect scales down for smaller devices |
| App preview video | Optional, up to 3 per set, 15–30 s (check spec page for resolutions) |
| Text | Name ≤ 30, subtitle ≤ 30, keywords ≤ 100 bytes, promotional text ≤ 170, description ≤ 4000 |

## Google Play

| Asset | Spec |
|---|---|
| App icon | 512×512, 32-bit PNG with alpha, ≤ 1024 KB |
| Feature graphic | 1024×500, JPEG or 24-bit PNG, no alpha. Required |
| Phone screenshots | 2–8; JPEG or 24-bit PNG (no alpha); each side 320–3840 px; long side ≤ 2× short side |
| Tablet screenshots | Recommended for large-screen visibility; third-party guides cite 1080–7680 px per side (verify in Play Console help) |
| Promo video | YouTube URL, public or unlisted, no ads |
| Text | Title ≤ 30, short description ≤ 80, full description ≤ 4000 |

## Screenshot method

1. Seed realistic demo data (no real customer data, no personal names that could be real).
2. Capture from simulator/emulator of the exact class: iPhone 6.9" class simulator, iPad 13" simulator, a 1080×1920+ Android phone emulator. Status bar clean (iOS: `xcrun simctl status_bar booted override --time 9:41 --batteryLevel 100`; Android: demo mode via `adb shell settings put global sysui_demo_allowed 1`).
3. Add captions (short benefit line, ≥ 40 pt equivalent so it reads on a phone), optional device frame, consistent background.
4. Export at the exact target size, PNG without alpha for Play.
5. Validate: `python3 scripts/check_store_assets.py --store <preset> files…`.
6. Order: 1 value proposition, 2 main task, 3 key differentiator, 4 social/secondary feature, 5 trust (privacy/security/support).

## Folder layout

```
store/
  ios/iphone/01-home.png …
  ios/ipad/01-home.png …
  android/phone/01-home.png …
  android/feature.png
  android/icon-512.png
  listing.md          # copy per store and locale
  release-notes.md
```
