# Code-based design tools: recipes

Everything here runs from a shell. Install only what the user approves; prefer what is already on the machine.

## Headless Chrome (HTML/CSS/SVG → PNG/PDF)
- New headless mode: `--headless=new` (Chrome 112+). Since Chrome 132 the old headless mode lives only in the separate `chrome-headless-shell` binary.
- PNG: `chrome --headless=new --hide-scrollbars --window-size=1080,1350 --force-device-scale-factor=2 --screenshot=out.png file:///abs/page.html`
- Transparent PNG: add `--default-background-color=00000000`, and the page must not paint a background (`html,body{background:transparent}`).
- PDF: `chrome --headless=new --no-pdf-header-footer --print-to-pdf=out.pdf file:///abs/page.html` (older builds: `--print-to-pdf-no-header`).
- Wait for fonts/images: `--virtual-time-budget=3000`, or `--timeout=5000`.
- Use a throwaway `--user-data-dir` so the user's profile, extensions and logins never touch the render.
- Chrome PDFs: RGB, MediaBox only (no TrimBox/BleedBox), fonts subset-embedded. A static TTF/OTF via `@font-face` → CID TrueType; system or variable fonts → Type 3 (seen in testing).
- Playwright or Puppeteer give the same engine with more control (`page.pdf({ width, height, printBackground: true })`, `page.screenshot({ omitBackground: true })`). Use them when you need loops, per-element shots or wait-for-selector.

## CSS for print
```css
@page { size: 216mm 303mm; margin: 0; }          /* A4 + 3 mm bleed each side */
body { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 216mm; height: 303mm; break-after: page; position: relative; overflow: hidden; }
h1 { font-feature-settings: "kern", "liga"; hyphens: auto; text-wrap: balance; }
p  { orphans: 3; widows: 3; text-wrap: pretty; }
```
- CSS Paged Media Level 3 defines `marks: crop cross` and `bleed:` for `@page`, but it is a Working Draft and Chrome doesn't draw marks. Make the page trim + bleed yourself (`print_page.py`).
- Long documents (catalogues, e-books in print): Paged.js (a polyfill for running headers, page counters and margin boxes) or WeasyPrint. Both run locally; check the licence and current version before adding them.

## SVG rules that save hours
- Always set `viewBox`; use `width/height` in mm for print artboards (`width="91mm" height="61mm" viewBox="0 0 91 61"`).
- Logos: convert text to paths before delivery, and use no filters, masks or embedded bitmaps in the master.
- Keep strokes as strokes in the master, but outline them in the delivery copies if the logo will be scaled by people who don't scale strokes.
- Name groups with `id` (`id="symbol"`, `id="wordmark"`). Inkscape `--export-id` can then export parts.

## Pillow (Python) for raster
- Resize: `im.resize((w, h), Image.LANCZOS)`. Downscale in one step, never upscale for print.
- Colour: `ImageCms.buildTransform(srgb, cmyk_profile, "RGB", "CMYK", renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC, flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)` (see `to_cmyk.py`).
- Save JPEG for photos: `quality=88–92, subsampling=0` for text or sharp edges; embed `icc_profile`.
- ICO: `im.save("favicon.ico", sizes=[(16,16),(32,32),(48,48)])`.

## ImageMagick 7 (`magick`, IM6 uses `convert`)
- Needs the LittleCMS delegate for profiles: check `magick -version` lists `lcms`.
- RGB → CMYK with profiles: `magick in.tif -profile sRGB.icc -intent relative -black-point-compensation -profile PSOcoated_v3.icc out.tif` (the first `-profile` assigns the source if untagged; the second converts).
- Set print resolution metadata: `magick in.png -units PixelsPerInch -density 300 out.png`.
- Trim and pad on white: `magick in.png -trim +repage -background white -gravity center -extent 2000x2000 out.jpg`.
- Contact sheet: `magick montage *.png -tile 3x -geometry 360x450+12+12 sheet.png`.

## Inkscape 1.4 CLI
- `inkscape in.svg --export-type=png --export-width=2000 --export-area-page --export-background-opacity=0 --export-filename=out.png`
- `inkscape in.svg --export-type=pdf --export-text-to-path --export-area-page --export-filename=out.pdf`
- EPS: `--export-type=eps --export-ps-level=3`. Plain SVG: `--export-plain-svg`.
- One object: `--export-id=symbol --export-id-only`. List ids: `--query-all`.
- Inkscape exports RGB. For CMYK/spot, finish in a DTP app.

## Ghostscript (`gs`, pdfwrite)
- `-sColorConversionStrategy` accepts `LeaveColorUnchanged`, `Gray`, `RGB`, `CMYK`, `UseDeviceIndependentColor`.
- `-sOutputICCProfile=<file>` sets the output profile; `-dRenderIntent=0..3` = perceptual, colorimetric, saturation, absolute; black point compensation is on by default.
- `-dPDFX` (with an edited `PDFX_def.ps` pointing at your ICC profile) writes PDF/X output; it forces a low compatibility level. Prefer a DTP app for PDF/X-4.
- Don't set `-dPDFSETTINGS=/prepress` for "best quality": the docs say leaving it unset (or `/default`) is better.
- `-dSAFER` always.

## rembg (background removal, MIT code, model weights have their own licences)
- `pip install "rembg[cpu,cli]"`, then `rembg i in.jpg out.png`. Choose a model with `-m` (`birefnet-general`, `isnet-general-use`, `u2net`...); `-om` saves only the mask.
- Edge quality: `-dc` (colour decontamination, cheap, removes halos), `-a` (alpha matting, slower), `-vm` (ViTMatte, extra download).
- Models download on first use (some are ~1 GB). Ask before downloading, and run on a GPU box if there is one.

## Poppler tools (read-only checks)
- `pdfinfo -box f.pdf` (page size and boxes), `pdffonts f.pdf` (embedding), `pdfimages -list f.pdf` (image ppi and colour; an empty list means pure vector).
