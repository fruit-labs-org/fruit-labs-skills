---
name: batch-design-variants
description: Explore a design brief as a controlled batch of variants - choose 2 to 3 axes of variation, fix seeds and parameters, name every file by its parameters, render a labelled contact sheet, pick a winner against written criteria at a review gate, then refine only the winner. Works for logos, thumbnails, UI screens, 3D stills, product shots, AI image or text generations and copy. Use when the user asks for "options", "variations", "a few directions", "explore looks", "make a contact sheet", "A/B versions", or "show me 9 versions so I can pick".
license: MIT
metadata:
  author: Fruit Labs
  domain: agentic
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Batch design variants

You get a small, deliberate set of variants, not a pile of random ones. Each variant differs on named axes. Each is reproducible from its file name (axes plus seed). All of them are shown on one labelled contact sheet, so the user can pick in a minute. The winner is then refined while everything else stays fixed. The standard: any tile on the sheet can be regenerated exactly, the pick is justified against criteria written before generating, and the refine round changes one thing at a time. Contact sheets like this served as the review gates of real multi-agent productions (storyboard → stills → stills with titles).

## Intake

1. **What is fixed, and what may vary?** Default: fix format, size, brand colours and copy. Vary at most 2–3 axes, such as palette × layout × type, or lighting × camera × material.
2. **How many variants?** Default: 9 (3×3) for round 1, and at most 4–6 in refine rounds. Never more than 24 on one sheet.
3. **What decides the winner?** Default: 3–5 criteria written down before generating. For example: legible at 64 px, on-brand colour, clear focal point, works on dark and light backgrounds, matches the brief's mood words.
4. **Which generator?** Default: whatever the project already uses, such as a render script, a design tool export, an image model or code-rendered HTML. With paid generation APIs, generate the planned batch once, with no extra "auditions".
5. **Must text be visible?** Default: yes. Show real copy or titles on the variants, because people judge type early.

## Output levels

| Level | You produce |
|---|---|
| quick | 4–6 variants and one contact sheet |
| standard (default) | A 3×3 matrix on 2 axes with a fixed seed, `variants.csv` manifest, a labelled sheet, the pick with scored criteria, and one refine round |
| detailed | standard + 3 axes (3×3×2 = 18 across 2 sheets), dark and light sheets, a 64 px legibility sheet, 2 refine rounds |
| expert | detailed + seed sweeps to test robustness, a blind pick (labels hidden), a final spec of the winner's exact parameters for production |

Audience switch: **beginner** explains the axes in words on the sheet title. **pro** puts parameter codes in labels. **client-ready** uses letter labels (A–I) and a separate key, and hides seeds and internal codes.

## Workflow

1. **Write the brief card** in `variants/README.md`: the goal, what's fixed, the axes with their levels, the criteria, the seed policy and the count. Get a nod if the axes are a guess.
2. **Pick the axes well.** Choose axes the user actually cares about and that change the result visibly. Each axis gets 2–3 levels that are clearly different (warm/cool/mono, not three shades of orange). Use a full grid for 2 axes. For 3+, use a partial set that covers each pair of levels at least once.
3. **Fix everything else.** Use the same seed across the matrix, so only the axes change. Also keep the same size, camera, copy and export settings. For generative models, a fixed seed plus fixed parameters makes a tile reproducible. Record the model and version.
4. **Name files by parameters:** `v<NN>_<axis1>_<axis2>[_<axis3>]_s<seed>.png`, for example `v05_cool_square_s1005.png`. Also write `variants/variants.csv` with columns `id, axis1, axis2, seed, generator, version, params, file`. The file name *is* the label on the sheet.
5. **Generate in one batch** (one job, or parallel agents, one per row). Save to `variants/round1/`. Never overwrite a round: new rounds go into new folders.
6. **Make the contact sheet.** The script picks ImageMagick `montage` if installed, otherwise Pillow, otherwise ffmpeg's `tile` filter. It never installs anything and never overwrites without `--force`.
   ```bash
   python3 scripts/contact_sheet.py variants/round1 -o review/round1_sheet.png --title "Round 1: palette x shape" --cols 3
   python3 scripts/contact_sheet.py variants/round1 -o review/round1_64px.png --tile 64     # legibility check
   ```
   The ffmpeg backend has no labels: it prints the tile order instead, so add a key.
7. **Look at the sheet yourself first.** Open the image. Reject any broken tiles (artefacts, cut-off text, wrong size) and regenerate them with the same parameters. Never show the user a sheet you haven't looked at.
8. **Review gate.** Show the sheet with the criteria. Ask for a pick, or offer your recommended pick with scores (criteria × variants, 1–3 each). Record the pick and the reason in MEMORY.md.
9. **Refine the winner.** Hold the winner's parameters fixed and vary one new axis, such as weight, spacing, light intensity or crop, with 4–6 variants. Make a new sheet and pick again. Stop when the change between rounds no longer affects the criteria.
10. **Lock it.** Write the winner's exact parameters (seed, model and version, settings, file) into the spec, so production renders match the approved tile.

## Quality bar

- [ ] Criteria were written before generating (the README timestamp is earlier than round1)
- [ ] There are at most 3 axes, each with visibly different levels, and everything else is fixed (same seed and settings)
- [ ] Every file is named by its parameters, and `variants.csv` lists all of them
- [ ] Any tile can be regenerated from its row in the manifest (spot-check 1)
- [ ] The sheet is labelled, has 24 tiles or fewer, uses a readable tile size (≥ 200 px), and was looked at by the agent before sharing
- [ ] Real copy or text is visible where the final has text
- [ ] The pick is recorded with scores against the criteria
- [ ] Each refine round changed exactly one axis
- [ ] No round overwrote another round's files

## Common mistakes

| Mistake | Why it happens | Fix |
|---|---|---|
| 40 random variants | "More options = better" | Choice paralysis, and nothing is learned. Use 2–3 axes and 9 tiles. |
| Changing the seed and the axis at once | Default random seeds | Fix the seed. Otherwise you can't tell whether the axis or the noise made the difference. |
| Unlabelled sheets | A quick montage | Name files by parameters. The label is the record. Use letter keys for clients. |
| Variants that differ only subtly | Levels too close | Make the levels obviously different in round 1. Subtle changes belong in refine rounds. |
| Text added only at the end | Text is seen as polish | Users judge type first. Put real copy on round 1. |
| Paid generations "auditioned" repeatedly | Trying to find a good one by luck | Plan the batch, generate once, and pick from the sheet. |
| Overwriting round 1 while refining | The same output folder | Use `round1/`, `round2/`. The script refuses to overwrite a sheet. |
| Sharing a sheet with broken tiles | Not looking before sending | Open the image yourself and regenerate broken tiles with the same parameters. |
| Refine round changes three things | Impatience | Change one axis per round, so you know what improved it. |

## Verify before done

1. Paste `head -5 variants/variants.csv` and the count. The count must equal the number of tiles.
2. Open the contact sheet image and describe what you see (every tile present and labelled, text legible).
3. Regenerate one tile from its manifest row and confirm it matches (for deterministic generators, compare checksums; otherwise compare visually).
4. Show the criteria score table and the recorded pick.
5. For refine rounds, show that only one parameter differs from the winner (diff the manifest rows).

## Handover

- `review/round<N>_sheet.png` for each round, plus `variants/variants.csv` and `variants/README.md` (the brief card)
- The winner's files at full resolution, and the locked parameter spec
- A pick note: the winner, its scores, the runner-up, and why the others lost
- Client-ready: a lettered sheet plus a key. Seeds and internal codes stay in the project.

## Examples

1. "Give me logo directions for a coffee brand." → A 3×3 grid (palette × mark shape) with the brand name set in each, a labelled sheet, a 64 px legibility sheet, a recommended pick with scores.
2. "Try a few lighting setups for this product render." → 3 key-light angles × 3 colour temperatures, same camera and seed, a sheet with the title on, then a refine round on light intensity.
3. "Make 6 YouTube thumbnail options and let me choose." → 3 layouts × 2 colour schemes with real title text, a sheet at full size and one at 160 px, a pick, then a refine round.
4. "A/B the hero section copy." → 3 headlines × 2 layouts rendered as screenshots, a lettered client-ready sheet with a key.

## References

- `scripts/contact_sheet.py`: labelled contact sheet (ImageMagick → Pillow → ffmpeg). Tested on 9 sample images. Sample output: `examples/contact_sheet.sample.jpg`.
- `references/variant-matrix.md`: axis libraries per discipline, partial designs for 3+ axes, scoring sheet, manifest format.
- `references/sources.md`: sources and test notes.
