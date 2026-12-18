# Sources (checked 2026-12-18)

- ImageMagick montage: `-tile`, `-geometry`, `-label`, `-title`, `-background`, `-frame`. IM7 calls it as `magick montage`. https://imagemagick.org/montage/
- FFmpeg filters, `tile` (`layout`, `nb_frames`, `margin`, `padding`, `color`, `overlap`, `init_padding`). Options confirmed with `ffmpeg -h filter=tile` on ffmpeg 9.1. https://ffmpeg.org/ffmpeg-filters.html#tile
- Pillow ImageOps: `contain`, `pad`, `fit`, `exif_transpose`. https://pillow.readthedocs.io/en/stable/reference/ImageOps.html
- Choosing a fractional design when a full factorial is too large: NIST/SEMATECH e-Handbook, section 5.3.3. https://www.itl.nist.gov/div898/handbook/pri/section3/pri33.htm. The 9-run L9 table in `variant-matrix.md` was checked by hand: each pair of columns contains every level pair exactly once.
- Proven practice: contact sheets used as review gates in multi-agent 3D productions (storyboard → real stills → stills with titles → the expensive render). Anonymised.

## How `contact_sheet.py` was tested (2026-12-18, macOS, Python 3.9)
- Input: 9 generated PNGs (3 palettes × 3 shapes, mixed 800x600 and 600x800).
- Pillow backend (Pillow 11.3): a 3×3 labelled sheet with a title. Opened and checked by eye. The sample is in `examples/`.
- ffmpeg backend (ffmpeg 9.1): a 3×3 sheet, plus a 10-image mixed PNG/JPEG run giving a 4×3 grid. Both were checked by eye.
- ImageMagick backend: **not run**, because ImageMagick isn't installed on the test machine. The command line follows the official montage docs. Forcing `--backend magick` without it exits with a clear error.
- Guards checked: refuses to overwrite without `--force` (exit 2), `--max` limit, `--dry-run` prints the plan. `py_compile` passes.
