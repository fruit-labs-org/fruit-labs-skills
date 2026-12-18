# Sources (checked 2026-12-18)

- WCAG 2.2, 1.4.11 Non-text Contrast (3:1) and the logotype exception in 1.4.3: https://www.w3.org/TR/WCAG22/
- Inkscape 1.4 CLI export flags: https://man.archlinux.org/man/inkscape.1.en.txt
- Chrome headless (rendering SVG/HTML to PNG/PDF): https://developer.chrome.com/docs/automation-and-testing/headless-cli
- Pillow ICO saving (`sizes`): https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html#ico
- Web app manifest icons and maskable purpose: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/icons
- SIL Open Font License (logo use of OFL fonts is allowed; the font itself can't be sold alone): https://openfontlicense.org/
- WIPO Global Brand Database (trademark pre-screen): https://branddb.wipo.int/

`scripts/logo_pack.py` was tested on macOS with Chrome and Pillow 11.3. Sample SVGs gave transparent PNGs at 512/1024/2048, a 3-size ICO, a 180 px apple-touch icon on a solid colour, 192/512 icons, and vector PDFs (`pdfimages -list` showed no raster images).
