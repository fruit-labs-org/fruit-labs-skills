# Logo deliverables

## File matrix
| File | Colour | Who uses it |
|---|---|---|
| SVG (outlined) | RGB | web, apps, designers, any size |
| PDF (vector, text to paths) | RGB, plus a CMYK version for print | printers, sign makers, documents |
| EPS (level 3) | RGB or CMYK | older print, embroidery and sign shops that still ask for it |
| PNG transparent, 512/1024/2048 px wide | sRGB | Office, slides, social, email signatures |
| JPG on white, 2048 px | sRGB | places that reject transparency |
| favicon.ico (16/32/48) + favicon.svg | sRGB | browsers |
| apple-touch-icon.png 180×180, solid background, no transparency | sRGB | iOS home screen |
| icon-192.png, icon-512.png | sRGB | web app manifest; add a maskable version with ~10 % safe padding |
| Social avatar 1000×1000 (icon centred, safe for circular crops) | sRGB | profile pictures |

Variants for each: primary (horizontal), stacked, icon only, full colour, black (K only), white (reversed).

## Colour spec template
| Name | HEX | RGB | CMYK (profile) | Pantone (bridge) | Use |
|---|---|---|---|---|---|
| Primary | #0B6E4F | 11 110 79 | from the printer's profile, e.g. PSO Coated v3 | nearest match, approved on a physical swatch | logo, CTAs |
- Derive CMYK by converting with the printer's ICC profile (relative colorimetric), then adjust by eye on a printed proof. Don't use a calculator's naive formula.
- Pantone: choose from the physical guide (coated "C" or uncoated "U") under a D50 light, not from a screen.

## Clear space and minimum size
- Clear space = a unit taken from the logo (e.g. the cap height or the icon width ÷ 2) on all sides.
- Minimum size: full logo ≥ 20–25 mm wide in print and ≥ 80–120 px on screen (decide by testing). Icon only ≥ 16 px.

## CMYK and Pantone finishing (in a vector app)
1. Open the SVG/PDF in Illustrator or Affinity, and set the document colour mode to CMYK with the printer's profile.
2. Replace colours with defined swatches: CMYK process swatches and/or Pantone spot swatches (exact names).
3. Black version: 100 K only (not rich black) for small sizes.
4. Export PDF (PDF/X-4 if the printer wants it) and EPS. Check separations in Output Preview.

## Favicon HTML
```html
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
```
An SVG favicon can carry `@media (prefers-color-scheme: dark)` inside its `<style>` to switch colours.
