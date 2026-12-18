#!/usr/bin/env python3
"""Convert an RGB raster (PNG/JPEG/TIFF) to a CMYK TIFF with a real ICC profile.

    python3 to_cmyk.py art.png art_cmyk.tif --profile PSOcoated_v3.icc --dpi 300
    python3 to_cmyk.py art.png proof.tif --profile "/System/Library/ColorSync/Profiles/Generic CMYK Profile.icc"

- Source profile: the image's embedded ICC if present, else sRGB.
- Intent: relative colorimetric + black point compensation (default), or --intent perceptual
  for photos with saturated colours that are out of the CMYK gamut.
- The output TIFF embeds the CMYK profile and the DPI, and is LZW-compressed.
- Reports the max total ink (TAC) so you can compare it with the printer's limit.

Get the profile the PRINTER names (e.g. PSO Coated v3 / FOGRA51, ISO Coated v2 / FOGRA39,
GRACoL2013 / CRPC6) from the printer or from the ECI / ICC download pages. A generic
OS profile is for soft proofs only. Needs Pillow built with LittleCMS (the standard wheels are).
"""
import argparse
import os
import sys


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src")
    ap.add_argument("dst", help="output .tif")
    ap.add_argument("--profile", required=True, help="CMYK output ICC profile (.icc/.icm)")
    ap.add_argument("--intent", choices=["relative", "perceptual"], default="relative")
    ap.add_argument("--no-bpc", action="store_true", help="turn off black point compensation")
    ap.add_argument("--dpi", type=int, default=300)
    ap.add_argument("--background", default="#ffffff", help="colour to flatten transparency onto")
    ap.add_argument("--force", action="store_true", help="overwrite dst")
    a = ap.parse_args()

    try:
        from io import BytesIO
        from PIL import Image, ImageCms
    except ImportError:
        sys.exit("Pillow is needed: python3 -m pip install --user pillow")

    if not a.dst.lower().endswith((".tif", ".tiff")):
        sys.exit("dst must be a .tif")
    if os.path.exists(a.dst) and not a.force:
        sys.exit("%s exists; pass --force to overwrite" % a.dst)
    if not os.path.isfile(a.profile):
        sys.exit("profile not found: %s" % a.profile)

    im = Image.open(a.src)
    embedded = im.info.get("icc_profile")
    if im.mode == "CMYK":
        sys.exit("already CMYK; convert from the RGB master instead of re-separating")
    if "A" in im.getbands() or im.mode == "P":
        im = im.convert("RGBA")
        bg = Image.new("RGBA", im.size, a.background)
        bg.alpha_composite(im)
        im = bg.convert("RGB")
    elif im.mode != "RGB":
        im = im.convert("RGB")

    src_prof = ImageCms.ImageCmsProfile(BytesIO(embedded)) if embedded else ImageCms.createProfile("sRGB")
    dst_prof = ImageCms.getOpenProfile(a.profile)
    intent = (ImageCms.Intent.RELATIVE_COLORIMETRIC if a.intent == "relative"
              else ImageCms.Intent.PERCEPTUAL)
    flags = 0 if a.no_bpc else ImageCms.Flags.BLACKPOINTCOMPENSATION
    xform = ImageCms.buildTransform(src_prof, dst_prof, "RGB", "CMYK",
                                    renderingIntent=intent, flags=flags)
    out = ImageCms.applyTransform(im, xform)

    with open(a.profile, "rb") as f:
        icc_bytes = f.read()
    out.save(a.dst, compression="tiff_lzw", dpi=(a.dpi, a.dpi), icc_profile=icc_bytes)

    small = out.copy()
    small.thumbnail((800, 800))
    c, m, y, k = [list(ch.getdata()) for ch in small.split()]
    tac = max(c[i] + m[i] + y[i] + k[i] for i in range(len(c))) * 100.0 / 255.0
    print("WROTE %s  %dx%d px CMYK, %d dpi, profile: %s" % (
        a.dst, out.size[0], out.size[1], a.dpi, ImageCms.getProfileDescription(dst_prof).strip()))
    print("max total ink: %.0f%% (compare with the printer's limit)" % tac)
    print("source profile: %s" % ("embedded" if embedded else "assumed sRGB"))


if __name__ == "__main__":
    main()
