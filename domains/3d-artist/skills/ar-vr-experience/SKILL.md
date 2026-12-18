---
name: ar-vr-experience
description: Plans and builds an AR or VR experience from 3D assets: chooses the platform (WebXR, native ARKit/ARCore, headset app, 360 viewer), sets performance budgets, prepares assets and a test plan. Use when the user asks for an AR app, VR walkthrough, product try-on in AR, WebXR demo, headset experience, a 360 tour or 'make this 3D scene immersive'.
license: MIT
metadata:
  author: Fruit Labs
  domain: 3d-artist
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# AR / VR experience

You get a platform decision, an asset and performance budget, a working prototype path, and a device test plan. The standard: the experience runs at a stable frame rate on the lowest target device and is comfortable to use.

## Intake

| Question | Default |
|---|---|
| Goal (show a product, tour a space, train, entertain)? | Show a product |
| Where will users open it? | Phone browser, no install |
| Devices (phones, a headset model)? | Recent iOS and Android phones |
| Interaction (look, place, tap, walk)? | Place and orbit |
| Content owner supplies 3D assets? | Yes; else use `3d-product-model` first |
| Deadline and who tests on devices? | Ask; AR cannot be fully verified without a phone |

## Output levels

## Output levels

- **quick**: platform recommendation with one-line reasons.
- **standard** (default): recommendation, asset budget, prototype build and test plan.
- **detailed**: standard plus interaction design, UX comfort rules, analytics and fallback plan.
- **expert**: detailed plus a performance profile on target hardware and a store or hosting checklist.
- **Audience:** `beginner` gets plain-language steps; `pro` gets settings and numbers; `client-ready` gets a short summary with preview images and the delivery files.

## Workflow

1. **Pick the platform:**
   - Product placement on phones, no install: `web-3d-viewer-ar` (model-viewer, WebXR/Scene Viewer/Quick Look).
   - Custom interaction in the browser: WebXR with three.js or Babylon.js; needs HTTPS and a supporting browser.
   - Heavy graphics, tracking, persistence: native (ARKit on iOS, ARCore on Android) or a game engine; needs store review.
   - Headset experience: engine project built for that headset's current SDK; check the vendor docs for the version.
   - Social face effects: use `ar-filter`.
2. **Budget assets:** phones: aim under 100k triangles per scene, textures at most 2048 px, few draw calls; headsets need a stable frame rate (comfort), so budget lower and test on device.
3. **Prepare assets:** real scale in metres, baked lighting where possible, PBR materials, compressed textures, a shadow or occlusion plan.
4. **Prototype the smallest loop:** load, place, interact, exit. Test it on a real device before adding features.
5. **Comfort rules (VR):** no forced camera movement, teleport or vignette for locomotion, readable text at distance, rest points.
6. **Test plan:** device list, OS versions, lighting conditions, lost-tracking behaviour, offline behaviour, low-battery thermal throttling.

## Quality bar

- [ ] Platform choice states what the user must install or enable.
- [ ] Frame rate stable on the lowest target device (state the measured value).
- [ ] Scale is correct against a known object.
- [ ] Camera or tracking permission explained before the browser or OS prompt.
- [ ] Graceful fallback when AR is unsupported (a plain 3D view).
- [ ] Text and buttons readable and reachable (touch targets 44 px or larger, WCAG 2.2 target size).
- [ ] Store or platform rules checked when native; no bypassing review.

## Common mistakes

- **Choosing native when a link would do.** Install friction kills conversion; try WebXR or Quick Look first.
- **Desktop-quality assets.** Phones throttle; budget on the weakest device.
- **No fallback.** Many browsers lack WebXR; always show a 3D view.
- **Testing only in a simulator.** Tracking and lighting problems only appear in the real world.
- **Motion sickness.** Moving the camera without user control causes it; use teleport or fades.

## Verify before done

1. Show the measured frame rate or a clear note that it could not be measured.
2. Show the device test table with pass/fail and "not tested" marked honestly.
3. Walk the load, place, interact, exit loop once and show the result.

## Handover

- Platform decision note, asset budget sheet, prototype or build files, test plan, and known limits.

## Examples

1. "Let customers see our sofa in their living room." Recommends Quick Look/Scene Viewer via a web page, builds the page.
2. "We want a VR walkthrough of a showroom." Recommends the headset path, budgets the scene, outlines the prototype and comfort rules.
3. "Which is better, WebXR or an app?" Gives a decision table with trade-offs for the stated goal.

## References

- `references/sources.md`: WebXR, ARCore, ARKit/Quick Look and accessibility links. No scripts; nothing here was run on a device.
