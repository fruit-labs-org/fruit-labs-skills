# Sources (checked 2026-12-18)

- Chrome headless CLI flags (`--screenshot`, `--print-to-pdf`, `--no-pdf-header-footer`, `--timeout`, `--virtual-time-budget`): https://developer.chrome.com/docs/automation-and-testing/headless-cli
- New headless mode and chrome-headless-shell: https://developer.chrome.com/docs/chromium/new-headless
- CSS Paged Media Level 3 (`size`, `marks`, `bleed`; Working Draft): https://www.w3.org/TR/css-page-3/
- Inkscape 1.4 man page (export flags): https://man.archlinux.org/man/inkscape.1.en.txt and https://wiki.inkscape.org/wiki/Using_the_Command_Line
- ImageMagick command-line options (`-black-point-compensation`, `-intent`, `-profile`, `-density`): https://imagemagick.org/command-line-options/
- Ghostscript pdfwrite (`ColorConversionStrategy`, `PDFX`, `PDFSETTINGS` notes): https://ghostscript.readthedocs.io/en/latest/VectorDevices.html
- Ghostscript colour management (`-sOutputICCProfile`, `-dRenderIntent`, `-dBlackPtComp`): https://ghostscript.readthedocs.io/en/latest/GhostscriptColorManagement.html
- ICC profile registry (FOGRA39, FOGRA51/52, GRACoL): https://registry.color.org/profile-registry/
- FOGRA39 characterisation data (ISO 12647-2 coated offset; the page points to eci.org for the ICC profiles; checked 2026-12-23): https://registry.color.org/cmyk-registry/fogra39
- Fogra characterisation data: https://fogra.org/en/downloads/work-tools/characterisation-data
- FOGRA39 vs FOGRA51 practical notes (vendor article; treat as secondary): https://old.aldertech.com/?p=1007197
- rembg (CLI, models, edge flags, licence): https://github.com/danielgatis/rembg
- Affinity (single app, free for individuals): https://www.affinity.studio/
- GIMP (current release): https://www.gimp.org/
- Pillow ImageCms: https://pillow.readthedocs.io/en/stable/reference/ImageCms.html

Tested locally (macOS, Chrome, Python 3.9, Pillow 11.3): `render_html.sh` (PNG, PDF, page sizes checked with `pdfinfo`), `print_page.py` (2-page 91×61 mm and crop-mark variants rendered and inspected), `to_cmyk.py` and `preflight_image.py` (OS generic CMYK profile, sample images and PDFs). Font embedding behaviour (Type 3 vs CID TrueType) was observed in those tests.
Not runtime-tested (tools not installed): `pdf_to_cmyk.sh` (Ghostscript), `svg_export.sh` (Inkscape). Both are `bash -n` clean and use flags from the docs above.
