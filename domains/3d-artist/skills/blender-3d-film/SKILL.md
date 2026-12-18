---
name: blender-3d-film
description: Makes a photoreal 3D product film or animation in Blender, end to end, with agents driving Blender headlessly. Covers the brief and spec scrape, a beat-synced shot list, models and studio, parallel scene agents, review gates, a two-machine render farm, optional render-low-and-upscale, HTML titles, music and SFX, a graded 4K ProRes master and YouTube/Instagram delivery. Use it when the user asks for a 3D ad, product film, product animation, commercial, launch video, "make a Blender video of this product", a 4K render, or to continue, re-edit or re-render an existing film.
license: MIT
metadata:
  author: Fruit Labs
  domain: 3d-artist
  level: proven
  version: 1.1.0
  last_verified: 2026-12-18
---

# Blender 3D product film

You get a client-grade 60–110 s product film: a 4K ProRes 422 HQ master, a 1080p social cut, thumbnails and copy. Every frame comes from scripts that can be re-run, and every claim on screen is checked against the official product page. The method was proven on paid films: a 108 s smartwatch film (13 shots, real FLIP water, 3,465 frames rendered overnight on two machines), a 60 s soundbar film built in about an hour with parallel agents, and earbud films. The bar is "real product photography", never "CG" or "toy-like".

## Intake

Ask only what changes the result. If the user says "you decide", use the default.

| Question | Default |
|---|---|
| Product page URL (the source of truth for specs and images)? | Required. Without it, no on-screen claims, only the product name |
| Length and aspect? | 60 s, 16:9 at 3840x2160, 30 fps, plus a 1080p cut |
| Music: licensed track (give it) or pick from a shortlist? | Shortlist of 3 energetic, bass-heavy tracks; the user picks by ear |
| Features to show (4–6 max)? | The 4 strongest from the official page; one idea per shot |
| Look: dark studio, lifestyle set, or abstract environment? | Dark studio, AgX Medium High Contrast, cool and warm rims |
| Render route: native 4K, or 1080p + AI x2? | Native 4K EEVEE if the farm can finish overnight, else 1080p + x2 (see `ai-upscale-4k`) |
| Titles: font and position? | Thin sans, right-aligned, one title plus one subtitle line at most |

## Output levels

- **quick**: storyboard contact sheet (one 120 px frame per shot) plus 3 real 720p stills. About 30 min.
- **standard** (default): full film at the agreed resolution, titles, music and SFX, ProRes master and 1080p cut.
- **detailed**: standard plus a detail pass on hero models (10x geometry on the close-ups), real physics (FLIP, rigid body), a 9:16 vertical cut and thumbnails.
- **expert**: detailed plus alternate cuts (15 s and 30 s), a speed variant, stems and a cue sheet, and an archived, re-renderable project.
- **Audience switch:**
  - `beginner`: explain each gate in plain words and show the stills inline
  - `pro`: terse status with file paths and s/frame numbers
  - `client-ready`: no internal jargon; claims list with sources; a delivery list the user can forward

## Workflow

0. **Project.** Copy `templates/blender-film-project/` to the project folder, fill in `AGENTS.md`, `MEMORY.md` and `docs/SHOTS.md`, and install the skills its README lists. Smoke-test Blender first:
   `blender -b --factory-startup --python scripts/example_scene.py -- /abs/out/example.blend --render /abs/out/f150.png --percent 25`
1. **Brief** (`references/pipeline.md`):
   - Save the official images and specs to `reference/`.
   - Write the spec: duration, aspect, 4–6 features.
   - Pick the music first and read its BPM.
2. **Beat grid and shot list.** Run `python3 scripts/beat_grid.py --bpm <BPM> --fps 30 --seconds <len> --bars-per-shot 4 --md` and paste the table into `docs/SHOTS.md`.
   - Cuts go on bar lines.
   - The drop lands on the hero reveal.
   - Each row has the global frame range, camera move, on-beat actions, title and SFX frames.
3. **Contract before agents.** Fill in `AGENTS.md` (units, names, axes, render settings, s/frame budget), `lib/mats.py` and `lib/assemble.py`. Agents that share these produce pieces that fit together.
4. **Gate 1: storyboard.** Make a contact sheet of blocked-out shots and get the user's OK.
5. **Build in parallel** (`references/pipeline.md`):
   - Phase A, up to 6 agents: one per hero model (skill `3d-product-model`), plus studio and look (`3d-lighting-materials`), environment, audio and edit prep.
   - Phase B, 4 agents with 2 scenes each (`3d-animation`). Each scene is its own `.blend` on global frames with 8 handle frames, built by `scenes/build_sNN.py`.
6. **Physics and contact** (`3d-physics-sim`): `scripts/check_contact.py -- --subject PRD_x_root --frames a,b,c` on every resting shot. The gap must be under 0.5 mm and nothing may intersect. Water is Mantaflow FLIP.
7. **Gate 2: real 3D stills** at 720p–1080p from both machines (first, middle and last frame per shot). Fix anything that reads as CG.
8. **Gate 3: stills with titles.** Render the titles as HTML with `scripts/render_title.sh card.html out.png` and composite them over the stills. Fonts get picked here.
9. **Gate 4: farm render**, only after an explicit "go" (`render-farm`).
   - Pack with `scripts/farm_pack.py -- --out $FARM/projects/<film>/sNN.blend [--retime K --end N]`.
   - Use chunk 20–30, GPU workers only, and caffeinate the Mac overnight.
10. **Morning QC:** count frames per shot, look at 2–3 frames per shot, and check no file is under 1 MB.
11. **Edit** (`references/edit-and-export.md`):
    - Link the frames into `edit/seq/000001.png…`.
    - Mix the audio with SFX at frame-accurate times from SHOTS.md.
    - `scripts/export_master.sh edit/seq titles.txt mix.wav master.mov 30` grades in 16-bit, adds the titles, and writes ProRes 422 HQ with BT.709 tags.
12. **Gate 5: master review** in the user's chosen player. Then deliver (`references/delivery.md`).
13. **Archive:** `ARCHIVE_DELETE=0 scripts/archive_verify.sh $FARM/archive /path/to/project`. It copies and checksum-verifies. Local deletes need an explicit "yes".

Update `MEMORY.md` after every step. Save a numbered `.blend` copy after every change.

## Quality bar

- [ ] Every on-screen claim matches the official product page; the source is saved in `reference/` and listed in SHOTS.md.
- [ ] Shot cuts sit on bar lines; the drop and the hero reveal are on the same frame (± 0 f).
- [ ] Product fills 40–70 % of the frame in feature shots; titles never overlap the product.
- [ ] No floating or intersecting objects: `check_contact.py` passes on the first, middle and last frame of each resting shot.
- [ ] Glass, chrome and screens show reflections (softbox strips present); no black glass.
- [ ] Hard edges bevelled (visible highlight line at 100 % crop of a 4K frame).
- [ ] Motion blur on; camera moves eased (no linear keys); at most 1–2 designed transitions per 10 s.
- [ ] 0 missing frames, no frame under 1 MB, frame count = film length.
- [ ] Master: ProRes 422 HQ, 10-bit 4:2:2, 3840x2160, BT.709 tagged, PCM 24-bit 48 kHz, exact duration.
- [ ] Music sits under the SFX; no tonal chime, bell or shimmer SFX unless asked. Loudness for web upload near −14 LUFS integrated, true peak ≤ −1 dBTP.
- [ ] Every review gate was approved by the user before the next spend of render hours.

## Common mistakes

- **Rendering before the user saw titled stills.** The client judges fonts and layout first, so a farm render without gate 3 gets redone. Always composite titles over 3D stills.
- **Retiming with `frame_map_old/new`.** It also remaps image-sequence lookups, so screens go magenta. Scale keyframes and handles at pack time (`farm_pack.py --retime`).
- **"Roblox" look.** This comes from uniform roughness, no bevels, floating objects and flat light. Bevel every edge, vary roughness, add micro-texture, check contact, and light with strips and rims.
- **Black glass in EEVEE.** Set `use_raytrace_refraction` and give the glass something bright to refract.
- **Six agents rendering proofs on one laptop.** Load passed 100 and everything stalled. Send heavy proofs to the second machine.
- **Appended models create `MAT_*.001` duplicates.** Run `assemble.dedupe_materials()` after every append.
- **The farm rendered the wrong scene.** The job renders the scene named `Scene`; `farm_pack.py` checks this.
- **Splash SFX on the planned frame, not the real one.** After a FLIP bake, find the frame where the water really hits and move the cue there.
- **Exporting the master from 16-bit 4K PNGs over SMB** runs at about 1 fps. Copy the frames locally first.

## Verify before done

1. Run `scripts/example_scene.py` with `--render` and look at the still (proves Blender, EEVEE and the fonts work).
2. For each shot, look at the proof stills at first, middle and last frame, and show the contact sheet to the user.
3. Show the `check_contact.py` output for the resting shots, with exit code 0.
4. Show the frame count per shot after the farm render (`render-farm/scripts/count_frames.py`).
5. Show `ffprobe` of the master (codec, profile, size, pix_fmt, duration, audio), and play it in the user's player.
6. Proofread the titles against the claims table in SHOTS.md.

## Handover

- `<Film>_4K_ProRes.mov` (master), `<Film>_1080p.mp4`, optional `<Film>_9x16.mp4`.
- Thumbnails: 1920x1080, 1080x1350 and 1080x1920.
- Title, description, music credit, hashtags.
- `docs/SHOTS.md` with the claims table, the music licence note, and `MEMORY.md` with the render log.
- Archived project (scripts, `.blend` files, frames) on the share, checksum-verified.

## Examples

1. "Make a 60 second 4K product film of this smartwatch: <url>. Dark studio, energetic music." The agent scrapes the specs, proposes a 120 BPM shot list of 8 shots, and stops at the storyboard gate.
2. "Continue the soundbar film: the user approved the stills, start the farm." The agent reads MEMORY.md, packs each scene, submits with chunk 30, and posts the progress and ETA.
3. "The client wants the film 13 % slower to fit the new music at 100 BPM." The agent retimes the keyframes at pack time (K = 1.2), re-renders only the affected shots, and re-times the SFX cues.
4. "Re-export the master with the new title font, no re-render." The agent re-renders the HTML titles and reruns `export_master.sh` from the existing frames.
5. "Quick preview of an earbud ad before we commit." Quick level: a storyboard sheet and 3 real 720p stills.

## References

- `references/pipeline.md`: brief, contract, agent split, review gates, timings. Read it at the start.
- `references/look-and-materials.md`: studio, materials table, realism checklist, water. Read it before building.
- `references/render-farm.md`: two-machine Flamenco setup and the overnight checklist. Full skill: `render-farm`.
- `references/upscale.md`: measured 720p→4K test. Full skill: `ai-upscale-4k`.
- `references/edit-and-export.md`: frame sequence, titles, grade, audio, master.
- `references/delivery.md`: files, copy and posting rules.
- `references/storage.md`: sizes, archive and cleanup.
- `references/sources.md`: official docs behind the settings.
- Scripts: `example_scene.py`, `beat_grid.py`, `check_contact.py`, `farm_pack.py`, `render_title.sh`, `export_master.sh`, `upscale_remote.sh`, `archive_verify.sh`.
