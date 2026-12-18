# Banner specs

## Google Ads uploaded image ads
Formats GIF, JPG, PNG; max 150 KB; animated GIF ≤ 30 s and slower than 5 fps.
| Class | Sizes |
|---|---|
| Square and rectangle | 200×200, 240×400, 250×250, 250×360, 300×250, 336×280, 580×400 |
| Skyscraper | 120×600, 160×600, 300×600, 300×1050 |
| Leaderboard | 468×60, 728×90, 930×180, 970×90, 970×250, 980×120 |
| Mobile | 300×50, 320×50, 320×100 |
Core set that covers most inventory: 300×250, 336×280, 728×90, 300×600, 160×600, 320×50, 320×100, 970×250. Other networks (programmatic, retail media) publish their own specs and often accept HTML5 with an initial-load size limit; get the spec sheet.

## Layout per size class
| Class | Layout | Type size at 1× |
|---|---|---|
| Strip (320×50, 468×60, 728×90, 970×90) | one row: logo, headline, CTA | 14–24 px headline |
| Box (250–336 wide) | visual top or background, headline, CTA bottom-right | 18–28 px |
| Tall (120–300 wide × 600+) | stacked: logo, visual, headline, CTA | 18–32 px |
| Billboard (970×250) | visual left/right, big headline | 28–40 px |

## Weight tactics (in order)
1. Flat graphics: PNG-8 with ≤ 64 colours (`pngquant` if installed, or Pillow `quantize(64)`).
2. Photos: JPEG quality 70–85, `subsampling=0` only if red text looks fuzzy.
3. Crop the photo tighter, simplify gradients, and drop textures.
4. GIF: fewer frames, fewer colours, and static areas kept identical between frames.

## Roll-up / pull-up stands (check the template)
- Common visible sizes: 800×2000, 850×2000, 1000×2000, 1200×2000 mm.
- Hidden zone at the base: often 80–150 mm. Top clamp: 10–20 mm. Some printers add bleed only at the sides and top.
- Eye-level band: 1300–1700 mm from the floor. Put the logo and headline there or above.

## Vinyl / PVC / mesh
- Hems: 20–40 mm folded and welded or stitched. Eyelets every 300–500 mm, ~25 mm in from the edge.
- Pole pockets: 50–75 mm, depending on the pole. Keep art clear.
- Effective resolution at full size: 100–150 ppi up close (< 2 m); 50–100 ppi for 5 m+; 20–50 ppi for billboards viewed from the road.

## Text size by distance (rule of thumb)
- Letter height ≈ 25 mm per metre of best-read distance (sign-industry rule; the max-read distance is much further).
- Example: a headline read at 4 m needs a cap height of ~100 mm.

## Scale workflow
| Final size | Build at | ppi in document |
|---|---|---|
| 850×2000 mm | 1:1 | 100–150 |
| 850×2000 mm | 1:4 (212.5×500 mm) | 400–600 |
| 6×3 m backdrop | 1:10 (600×300 mm) | 500–1000 |
Write the scale in the file name and the printer note.
