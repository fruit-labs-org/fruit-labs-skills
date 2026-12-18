---
name: ar-filter
description: Plans and builds a social AR filter or lens (face effect, world effect, try-on, brand game) on a platform that still accepts third-party creators, and prepares it for review. Covers Snapchat Lens Studio, TikTok Effect House, and in-app SDK options, and notes that Meta Spark is closed. Use when the user asks for an Instagram filter, Snapchat lens, TikTok effect, face filter, branded AR effect or 'make us an AR filter'.
license: MIT
metadata:
  author: Fruit Labs
  domain: 3d-artist
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# AR filter / lens

You get a platform choice that is actually open to creators today, a design brief, an asset kit within size limits, and a submission checklist. The standard: the effect loads fast, works on mid-range phones and passes the platform's content rules.

## Current platforms (checked 2026-12-18)

| Platform | Status | Use when |
|---|---|---|
| Snapchat (Lens Studio) | Active; desktop, plus iOS and web apps from 2025 | Audience is on Snapchat; need full control, ML, 3D |
| TikTok (Effect House) | Active; paid Branded Effects exist | Short-video campaigns, trends |
| Instagram / Facebook (Meta Spark) | **Closed**: third-party effects stopped working after 14 Jan 2025; only Meta-made effects remain | Never promise a custom Instagram filter; offer a Snapchat or TikTok effect, or an in-app SDK |
| In-app (Camera Kit, face-AR SDKs) | Active, vendor SDKs | The filter must live inside the client's own app or site |

Re-check before quoting: platforms change quickly. See `references/sources.md`.

## Intake

| Question | Default |
|---|---|
| Platform the audience uses? | Snapchat if undecided |
| Effect type (face, world, try-on, game)? | Face effect |
| Brand assets available (logo, 3D, colours)? | Ask; no logo means colour and shape only |
| Goal (awareness, product try-on, event)? | Awareness |
| Deadline incl. review time? | Add buffer for platform review |

## Output levels

## Output levels

- **quick**: platform choice and a one-paragraph effect concept.
- **standard** (default): concept, storyboard, asset list within limits, build steps and submission checklist.
- **detailed**: standard plus the built project, test on devices and an A/B variant.
- **expert**: detailed plus ML or tracking tuning, performance profile and campaign measurement plan.
- **Audience:** `beginner` gets plain-language steps; `pro` gets settings and numbers; `client-ready` gets a short summary with preview images and the delivery files.

## Workflow

1. **Choose the platform** from the table; state why Instagram is not offered.
2. **Concept and storyboard:** what the user does (blink, open mouth, tap), what appears, the first 2 seconds hook. One idea per effect.
3. **Asset kit:** meshes, textures, audio, with limits. Snapchat guidance: exported Lens at most 8 MB (aim 2 MB), textures at most 2048 px, meshes under 100k triangles (60k if skinned). For TikTok, read the current Effect House size and submission pages before building.
4. **Build** in the platform tool: face tracking template, your assets, scripted triggers. Keep tracking simple.
5. **Test** on a low-end and a high-end phone, dark and bright light, glasses, different skin tones and face shapes.
6. **Submit** following the platform's content rules; never use copyrighted music or logos you lack rights to; never bypass review.
7. **Record** a demo clip for the client.

## Quality bar

- [ ] Platform is one that accepts third-party effects today (verified this session).
- [ ] Package within the platform's size limit.
- [ ] Hook visible within 2 seconds; one clear call to action.
- [ ] Works across skin tones, glasses and lighting (tested, not assumed).
- [ ] No third-party IP, music or logos without rights.
- [ ] Meets the platform's submission guidelines checklist.
- [ ] Face-data privacy: no storing or uploading camera data.

## Common mistakes

- **Promising an Instagram filter.** The third-party platform is closed; confirm what is possible now.
- **Heavy 3D.** Over-limit packages are rejected or lag; compress textures.
- **Tested only on a flagship.** Mid-range phones drop frames.
- **Biased tracking assumptions.** Test on diverse faces.
- **Ignoring review time.** Reviews take days; plan the launch around them.

## Verify before done

1. Show the exported package size against the limit.
2. Show a screen recording or screenshots from at least two devices, or state clearly they were not available.
3. Tick the submission checklist item by item.

## Handover

- Project file, exported package, concept board, demo clip, test notes, submission checklist and rights notes.

## Examples

1. "Make an Instagram filter for our launch." Explains the closure, offers Snapchat/TikTok effects or an in-app option, proceeds with the choice.
2. "Snapchat lens that puts our sunglasses on faces." Try-on brief, asset kit within limits, test plan.
3. "A TikTok effect with a mini game." Concept, scripting plan, review checklist.

## References

- `references/sources.md`: Lens Studio guidelines, Meta Spark closure notice, TikTok Effect House.
- No scripts: nothing here was built or run on a platform in this session.
