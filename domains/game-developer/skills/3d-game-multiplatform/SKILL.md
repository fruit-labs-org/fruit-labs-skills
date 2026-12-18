---
name: 3d-game-multiplatform
description: Plans and builds one original 3D game that ships on Windows, macOS, Linux, Android and iOS from a single project with Unity 6, Godot 4 or Unreal Engine 5. Gives an engine decision guide (licence terms, language, team, target devices), quality tiers and scalability settings, input abstraction for mouse/keyboard, gamepad and touch, per-platform texture compression (BC7/ASTC/ETC2), performance budgets, and automated builds for all five platforms. Use when the user asks for a 3D game, a cross-platform or multiplatform game, "which engine should I use", "Unity vs Godot vs Unreal", porting a PC game to mobile, or a build pipeline for all platforms.
license: MIT
metadata:
  author: Fruit Labs
  domain: game-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# 3D game for all five platforms (Unity, Godot or Unreal)

You get an engine decision with reasons, a project set up for five targets from day one, three or four quality tiers that hit a measured frame-rate budget on a low-end phone and a mid-range PC, one input layer for mouse/keyboard, gamepad and touch, the right texture formats per platform, and a scripted build for every target. Licence terms are summarised for decision-making only; the user reads the current EULA (and a lawyer if revenue is material).

**Original IP only.** Never clone an existing game, its name, characters, models, textures, audio, UI or level layouts. Use only original or properly licensed assets (store-bought or CC0, with licence and source recorded in `assets/LICENSES.md`; check each marketplace licence allows use in a shipped game on all five platforms).

## Intake

1. **Game type, camera, scope?** Default: third-person or top-down, small levels, 5–10 hours or a replayable loop; scope cut to what a small team ships.
2. **Team skills?** Default: C# → Unity; GDScript/C++ or "free and open" → Godot; C++/Blueprints and high-end visuals → Unreal.
3. **Lowest target device?** Default: a 4-year-old mid-range Android (Vulkan or GLES 3, 4 GB RAM) at 30 fps; PC/Mac at 60 fps.
4. **Online features?** Default: none at launch (multiplayer multiplies scope and test matrix).
5. **Monetisation per platform?** Default: premium on PC/Mac/Linux; premium or free + IAP on mobile (see `mobile-2d-game` for ad/IAP rules).
6. **Consoles later?** Default: not planned; keep code free of OS-specific calls so a console port is possible (console SDKs need platform-holder approval and NDAs).

## Output levels

- **quick**: engine recommendation + project skeleton with one test level building for one desktop and one mobile target.
- **standard** (default): decision record, five platform build profiles, input layer, quality tiers, texture settings, performance budget sheet, scripted builds.
- **detailed**: standard + CI matrix building all five targets, automated smoke test per platform, profiling reports from real devices.
- **expert**: detailed + asset pipeline validation (import presets/linters), memory budgets per tier, crash reporting, release checklist per store, console-readiness notes.
- **Audience**: `beginner` explains each setting; `pro` gives tables and commands; `client-ready` adds a one-page engine decision memo and risk list.

## Workflow

1. **Decide the engine** with `references/engine-choice.md`. Write `docs/decisions/0001-engine.md` (choice, version, licence summary, reasons, what would make you switch).
2. **Pin versions**: Unity 6 LTS stream (6.3 LTS current at last check), Godot 4.x stable (4.8 at last check), Unreal 5.x (5.7 released Nov 2025; check for newer). Record exact version; upgrade only between milestones.
3. **Renderer and tiers** (see `references/rendering-and-budgets.md`):
   - Unity: URP for all five targets (HDRP doesn't target mobile). One URP asset per tier.
   - Godot: Forward+ for desktop, Mobile renderer for phones (or Compatibility for the widest support); test both early.
   - Unreal: desktop renderer with scalability groups; mobile renderer for iOS/Android (Lumen/Nanite are desktop-class features — plan baked lighting or fallbacks on mobile).
   - Tiers: Low (phones), Medium (Deck/older laptops), High (mid PC), Ultra (optional). Auto-detect on first run, user can override.
4. **Input layer**: Unity Input System action maps; Godot InputMap actions; Unreal Enhanced Input with mapping contexts per device. Touch: virtual sticks/buttons ≥ 44 pt (iOS) / 48 dp (Android), camera drag zone, optional gyro. Prompts follow the last-used device.
5. **Textures per platform**: desktop BC7 (BC6H for HDR, BC5 for normal maps in most engines); iOS ASTC; Android ASTC with ETC2 fallback (Play texture-compression targeting for multiple formats). Set per-platform overrides in import presets, not by hand per asset.
6. **Budgets**: frame time (33.3 ms mobile, 16.6 ms desktop), draw calls/batches, triangles in view, texture memory, total RAM per tier. Track them in `docs/budgets.md` and check each milestone on real devices.
7. **Platform specifics** (see `references/platforms-and-builds.md`): safe areas and notches, app lifecycle pause/resume, thermal throttling on phones, Retina scaling on Mac, Vulkan/GL on Linux, file paths via engine APIs only.
8. **Build automation**: one command per target, CI matrix on hosted runners (macOS runner required for iOS/macOS builds and signing). Output naming `<game>-<platform>-<version>-<commit>`.
9. **Release**: per-store steps (Steam etc.: see `desktop-game-release`; Play/App Store: see `mobile-2d-game`).

## Quality bar

- [ ] Engine decision recorded with current licence terms cited (Unity plan thresholds, Unreal royalty terms, Godot MIT).
- [ ] All five targets build from the same commit via scripts/CI; no manual editor steps.
- [ ] Low tier holds 30 fps (frame time ≤ 33.3 ms, p95) on the lowest target phone for a 10-minute session without thermal collapse below 25 fps; desktop High tier ≥ 60 fps on target PC.
- [ ] Mobile textures use ASTC (ETC2 fallback where needed); desktop BC formats; no uncompressed textures except UI where justified.
- [ ] Playable with mouse/keyboard, gamepad, and touch; prompts correct per device; rebinding on desktop.
- [ ] Respects notches/safe areas; pauses on app background; handles controller disconnect.
- [ ] Settings persist across launches; quality tier override works.
- [ ] Accessibility: Game Accessibility Guidelines basic tier (remap, subtitles, separate volumes, no info by colour alone, adjustable sensitivity, appropriate default FOV, camera-shake toggle).
- [ ] Mobile store rules met (target API 36, Xcode 26 SDK) and desktop rules met (signing/notarization) when shipping.
- [ ] Original IP; all assets licensed for shipped use on every target.

## Common mistakes

- **Building for mobile in the last month.** Desktop-only shaders, real-time GI and 4K textures don't fit. Fix: build to the lowest phone from week one; every milestone runs there.
- **Wrong renderer locked in.** Unity HDRP or Godot Forward+-only features block mobile. Fix: URP / Godot Mobile or Compatibility for phones; test the mobile path early.
- **Uncompressed or wrong-format textures on Android.** Unsupported formats decompress to RGBA32 at load, multiplying memory. Fix: ASTC default, ETC2 fallback, check build report.
- **Thermal throttling ignored.** 60 fps for 2 minutes, then 20. Fix: target 30 fps on phones, measure 10-minute sessions, offer a frame-cap option.
- **Input written per device.** Touch hacks scattered through gameplay. Fix: one action layer; touch controls emit the same actions.
- **Licence surprise.** Revenue passes a plan threshold (Unity) or royalty threshold (Unreal) and nobody tracked it. Fix: decision record lists thresholds and the reporting duty (Epic's FAQ ties the royalty-free revenue exclusion to notifying Epic on release).
- **iOS/macOS builds impossible on CI.** No macOS runner or signing setup. Fix: macOS runner + signing via CI secrets from the start.
- **Marketplace asset licences assumed.** Some licences exclude redistribution of source files or specific engines. Fix: read and record each licence.

## Verify before done

1. Run the build scripts (or CI) for all five targets from a clean checkout; list the artefacts with sizes.
2. Install on the lowest Android, an iPhone, a Mac, a Windows PC, and Linux/Steam Deck; play 10 minutes each with that platform's main input; record average and p95 frame time from the engine profiler.
3. Check texture formats in the build report (Unity Build Report / Godot export import settings / Unreal Size Map).
4. Background/foreground the mobile app mid-level; unplug the controller on desktop.
5. Compare results with `docs/budgets.md` and the intake answers; list any misses with a fix plan.

## Handover

- Repo with `docs/decisions/0001-engine.md`, `docs/budgets.md`, `docs/platform-matrix.md`, build scripts and CI config.
- Builds for each platform; profiling captures/screenshots per device.
- `assets/LICENSES.md`, settings/quality-tier table, known issues list.

## Examples

1. "Unity, Godot or Unreal for a small 3D adventure that must run on phones and PC?" → Decision memo with team/skill/licence/mobile trade-offs and a recommended engine + version.
2. "Set up my Godot 4 3D game to build for Windows, Mac, Linux, Android and iOS from GitHub Actions." → Export presets, CI matrix, signing secrets list, artefact naming.
3. "My Unity 3D game runs at 15 fps on Android." → Profiling plan, URP mobile tier settings, ASTC overrides, draw-call/batching fixes, 30 fps cap and thermal test.
4. "Add touch controls to my Unreal game without breaking gamepad." → Enhanced Input contexts per device, virtual joystick widget, prompt switching.

## References

- `references/engine-choice.md`: Unity vs Godot vs Unreal decision guide with licence notes; read at step 1.
- `references/rendering-and-budgets.md`: tiers, texture formats, budgets; read at steps 3–6.
- `references/platforms-and-builds.md`: per-platform gotchas and CI build commands; read at steps 7–8.
- `references/sources.md`: all URLs used.
