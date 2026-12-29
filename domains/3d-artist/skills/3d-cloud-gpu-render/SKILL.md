---
name: 3d-cloud-gpu-render
description: Renders Blender films on a rented cloud GPU without wasting paid minutes. Covers a tested render package before renting, on-demand machine choice, a test of every shot, time and cost estimates from measured seconds per frame, several Blender processes per GPU, live monitoring, checksum verification and destroying the instance. Use it when the user says render on a cloud GPU, rent a GPU, Vast.ai, RTX 5090 rental, "how long will the render take", "what will it cost", "my cloud render is slow or stuck", or has no fast enough GPU at home.
license: MIT
metadata:
  author: Fruit Labs
  domain: 3d-artist
  level: proven
  version: 1.0.0
  last_verified: 2026-12-29
---

# Cloud GPU render (rented machine, pay per minute)

You get approved shots rendered on rented GPUs, checked at home and the machine gone. The standard: nothing is built or debugged on paid time, nothing is rendered twice without the user's yes, and no instance is left billing. Proven on paid films with EEVEE and Cycles on 1 to 16 rented GPUs, using Vast.ai; the method applies to any provider. For machines the user owns, use `render-farm`.

## Intake

| Question | Default |
|---|---|
| Which shots, engine, resolution, samples, motion blur? | The settings the user approved in a preview |
| Has the user approved the pictures and sound? | No render, not even paid stills, until yes |
| Deadline or cheapest? | Cheapest: one machine, films one after another; two machines only if urgent |
| Provider and account ready, with credit? | The user signs up, rents, pays and destroys; the agent does the rest |
| Where do finished frames go? | Straight home over SSH; object storage first if the home line is slow |

## Output levels

- **quick**: an estimate (minutes, cost if the user gives the hourly figure) and the machine to pick.
- **standard** (default): package, local dry run, rent, shot test, full render, verify, destroy.
- **detailed**: standard plus a live progress page, a samples comparison and a timing log for next time.
- **expert**: detailed plus several machines or films, object storage in between, flicker check over all frames.
- **Audience:** `beginner` explains renting and billing; `pro` gets rates and commands; `client-ready` gets the finish time and the cost.

## Workflow

### Before renting (free)
1. **Verify three times**, over the whole film: (a) numbers (contact, overlaps, jumps between frames), (b) live or viewport pictures of every shot, (c) sound against picture. Any fault restarts the count. Then the user watches and says yes.
2. **Build one package**: self-contained `.blend` files (textures and fonts packed, libraries local, relative paths; see `render-farm/scripts/farm_pack.py`), a setup script that downloads Blender and checks its published checksum, a render script that skips frames already done, and one command that chains upload, setup, test, render and copy back. See `references/package.md`.
3. **Dry run** the chain at home with fake or tiny frames. Keep titles, grade and sound out of the 3D render, so changing them never needs a new one.
4. **Estimate** and say it: `python3 scripts/render_estimate.py --frames N --sec-per-frame S --gpus G --procs-per-gpu P [--price-per-hour X]`. With no measurement yet, say the number is rough; heavy moving meshes can be 10 times slower than you expect.

### Renting (the user clicks)
5. Pick: **on-demand, never interruptible**; verified host; reliability 99 %+; x86; enough GPU memory; a new many-core CPU for EEVEE or moving geometry; upload **and** download speed that suits your location. Disk: 30 GB is enough if frames go to RAM, else frames × size plus 20 %. Set disk size and SSH key **before** renting. Details in `references/choosing-a-machine.md`.
6. Start the moment the SSH line arrives. Run the job in `tmux`. Keep the home computer awake (`caffeinate -i` on macOS).

### On paid time
7. **Test every shot first**: at least 3 frames of each at final settings, including hidden or see-through parts. Look at them. Recompute the estimate from these times and tell the user before the full render.
8. **Run several Blender processes per GPU**, starting around 3–4, and watch total frames per minute, not load. See `references/monitoring.md`.
9. **Monitor** with a progress page: frames done, newest picture, speed, time left. Fix errors at once without asking for small decisions. A new version or re-render of a film needs the user's yes.
10. **Copy home while rendering**, in several parallel streams on long-distance links.

### End
11. **Verify**: `frame_manifest.py make` on the machine, `verify --expect N` at home; then a flicker and black-frame check over all frames and a look at frames from every shot. Do this while the machine still exists, so a bad frame can be redone.
12. **Destroy**, then confirm the instance list is empty. Stopping or pausing still bills storage.

## Quality bar

- [ ] User approved the preview; three clean verification rounds done before renting.
- [ ] One command ran end to end in a dry run.
- [ ] Instance is on-demand; SSH key and disk size set before renting.
- [ ] Every shot had test frames that were looked at before the full render.
- [ ] Estimate and a stop limit (2× estimate) were told to the user.
- [ ] `frame_manifest.py verify` exit 0 with the expected count.
- [ ] No black frames, flicker or missing parts.
- [ ] Instance destroyed; list empty; timing logged (frames, settings, GPUs, minutes).

## Common mistakes

- **Building the kit while the meter runs.** Test it at home first.
- **Interruptible to save money.** Outbid instances lose the disk and pay setup again.
- **A speed test of a few easy frames.** Hidden parts render black and you redo hundreds of frames; the quoted speed can be far above the real average.
- **More processes is faster.** Past a point the driver queues and total speed collapses.
- **A cheap host with a slow line.** Minutes spent moving files cost more than the saving.
- **Stopping instead of destroying.** Storage keeps billing.
- **Shadow buffer overflow** in EEVEE at higher resolution: search the logs of one full-size frame per scene for "Shadow buffer full".
- **Flicker found after the machine is gone.** Check all frames first.

## Verify before done

1. Show the estimate, then the real minutes.
2. Show the test frames of every shot.
3. Show `frame_manifest.py verify` output (exit 0).
4. Show a contact sheet from every shot.
5. Show that no instance remains (user's screenshot or the provider's list command).

## Handover

- Frames or encoded film at home, the manifest, the render settings, a timing line for the next estimate, confirmation the instance is destroyed.

## Examples

1. "Render my 60-second film on a rented GPU." Package, dry run, estimate, machine choice, shot test, render, checksums, destroy.
2. "How long and how much for 5,400 frames at 1440p?" Runs the estimator with measured or clearly-rough seconds per frame and the hourly figure the user reads from the offer.
3. "The cloud render got slower and the GPUs show 0 %." Reduces processes per GPU, checks for a driver jam and heavy moving meshes.

## References

- `references/package.md`: package contents and commands.
- `references/choosing-a-machine.md`: machine choice and one-versus-many.
- `references/monitoring.md`: processes per GPU, jams, measured speeds, fixes.
- `references/sources.md`: official docs.
- Scripts (plain Python, tested): `render_estimate.py`, `frame_manifest.py`.
