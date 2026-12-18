# Store assets and listing specs (checked 2026-12-18)

## Apple App Store screenshots
- Formats: `.jpeg`, `.jpg`, `.png`; no alpha/transparency. 1–10 per display size.
- Required: iPhone **6.9"-class (Dynamic Island, large)** unless you provide it, smaller sizes are scaled from the largest provided; the page also lists the 6.1"-class medium display; iPad **13"** if the app runs on iPad. Re-read the spec page for which exact size is mandatory today.

| Device class | Portrait sizes (px) |
|---|---|
| iPhone 6.9" (Dynamic Island large) | 1320×2868, 1290×2796, 1260×2736 |
| iPhone 6.1"-class (Dynamic Island medium) | 1206×2622, 1179×2556 |
| iPad 13" | 2064×2752, 2048×2732 |
Landscape: swap width and height.

- App previews (video): optional, up to 3 per size (check current length/format spec on the page).
- Text fields (well-known limits, re-check in the console): name 30 chars, subtitle 30, keywords 100 bytes, promotional text 170, description 4000.

## Google Play
| Asset | Spec |
|---|---|
| App icon | 512×512, 32-bit PNG with alpha, ≤ 1024 KB |
| Feature graphic | 1024×500, JPEG or 24-bit PNG (no alpha) |
| Phone screenshots | 2–8; JPEG or 24-bit PNG; each side 320–3840 px; long side ≤ 2.3× short side; ≤ 8 MB |
| For promotion eligibility | ≥ 4 screenshots ≥ 1080 px: 1080×1920 portrait or 1920×1080 landscape |
| Tablets / Chromebook | ≥ 4, sides 1080–7680 px, 16:9 or 9:16 |
| Foldables | 3–8, sides 960–3840 px |
| Android XR | 4–8, 8:5, recommended 3840×2400 |
- Text (well-known limits, re-check in the console): title 30 chars, short description 80, full description 4000.
- Icon/screenshots must not contain ranking, price or "best/#1" claims or Play badges.

## Check dimensions quickly
```sh
sips -g pixelWidth -g pixelHeight shots/*.png      # macOS
file shots/*.png                                   # any Unix
python3 -c "import struct,sys;[print(f, struct.unpack('>II', open(f,'rb').read()[16:24])) for f in sys.argv[1:]]" shots/*.png
```
Alpha check (Apple rejects transparency in screenshots): `sips -g hasAlpha shots/*.png`.
