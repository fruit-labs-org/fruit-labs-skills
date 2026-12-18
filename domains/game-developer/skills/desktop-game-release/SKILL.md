---
name: desktop-game-release
description: Ships an original PC game for Windows, macOS and Linux with full controller support, mainly through Steam. Covers builds per OS, Steamworks depots and branches, Steam Deck / Steam Machine Verified criteria, Steam Input vs XInput/SDL3 gamepad, button-prompt glyphs, rebinding, Windows code signing and SmartScreen, Apple Developer ID signing and notarization, Linux native vs Proton, save-file locations, settings menus and accessibility. Use when the user asks to release a PC game, put a game on Steam, add controller or gamepad support, make it Steam Deck Verified, notarize a Mac game, or build for Linux.
license: MIT
metadata:
  author: Fruit Labs
  domain: game-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Desktop game release (Windows, macOS, Linux + controller)

You get release-ready builds for all three desktop platforms, playable start to finish on keyboard/mouse **and** a controller, with correct button prompts, rebindable controls, saves in the right OS folder, a settings menu that persists, signed/notarized binaries, and a Steamworks setup that can pass the Steam Deck Verified review (and so Steam Machine Verified). Store rules are followed as written; nothing bypasses Gatekeeper, SmartScreen or review.

**Original IP only.** Never clone an existing game, its name, characters, art, audio, UI or level layouts. Use only original or properly licensed assets (licence files kept in `assets/LICENSES.md`), including fonts and controller glyph images.

## Intake

1. **Engine?** Default: whatever the project uses (Godot 4, Unity 6, Unreal 5, custom SDL3). Changes only the export steps.
2. **Stores?** Default: Steam first; itch.io as a DRM-free secondary. Each extra store means another SDK and build pipeline.
3. **Linux: native build or Proton?** Default: test Proton on Steam Deck first; ship native Linux only if you can test and support it.
4. **Controller model?** Default: Steam Input API on Steam (one code path, all controllers, Steam glyphs); SDL3 gamepad for non-Steam builds.
5. **Mac distribution?** Default: Steam + Developer ID signed and notarized app; Mac App Store only if asked (different sandbox and review).
6. **Minimum spec?** Default: 30 fps at 1280×800 on Steam Deck class hardware, 60 fps at 1080p on a mid-range PC.

## Output levels

- **quick**: one platform build with controller support and a settings screen.
- **standard** (default): Windows + macOS (universal) + Linux/Proton builds, Steam Input, glyphs, rebinding, save locations, signing/notarization, Steamworks depots and a beta branch.
- **detailed**: standard + Steam Cloud, achievements, rich presence, Deck review prep, accessibility pass against Game Accessibility Guidelines basic tier, crash reporting.
- **expert**: detailed + CI build/upload pipeline (SteamPipe from CI), automated smoke tests per OS, Xbox Accessibility Guidelines review, localisation, telemetry on settings use.
- **Audience**: `beginner` walks the Steamworks partner site step by step; `pro` gives commands and checklists; `client-ready` adds a release checklist and platform test matrix.

## Workflow

1. **Input layer first** (see `references/input-and-controllers.md`): actions, not keys. Separate gameplay and menu action sets. Simultaneous mouse + gamepad allowed. Last-used device decides prompts.
2. **Controller**:
   - Steam: Steam Input API with an In-Game Actions file `game_actions_<AppID>.vdf`, a default config published as "Custom Configuration (Bundled with Game)", glyphs from `GetGlyphForActionOrigin` refreshed when origins change; opt in "Any Future Devices".
   - Non-Steam: SDL3 gamepad API + `SDL_AddGamepadMappingsFromFile` with SDL_GameControllerDB; use `SDL_GetGamepadButtonLabel` to show A/B/X/Y vs Cross/Circle correctly.
   - Text entry: Steam on-screen keyboard API (`ShowFloatingGamepadTextInput`) or a controller-usable keyboard.
3. **UI**: everything reachable by controller including launcher, first-run EULA, settings, and quit. Smallest text ≥ 9 px at 1280×800 (aim 12 px). Support 16:10 1280×800.
4. **Settings menu**: resolution, window mode, V-sync, frame cap, quality preset, FOV (3D), master/music/SFX/voice volume, subtitles (on by default, size option), rebinding for keyboard and controller, sensitivity/deadzone/invert, camera shake and flash toggles. Save immediately; restore on launch.
5. **Saves** (see `references/platforms.md`): Windows `%APPDATA%\<Studio>\<Game>` (or Saved Games), macOS `~/Library/Application Support/<Game>`, Linux `$XDG_DATA_HOME/<game>` (default `~/.local/share/<game>`). Atomic write (write temp → fsync → rename), keep one backup slot, version the format. Steam Cloud with these paths via Auto-Cloud or the API.
6. **Builds**:
   - Windows x64; ship VC++ redistributable via Steam's redist installscript if needed.
   - macOS universal (arm64 + x86_64) app bundle, hardened runtime, minimal entitlements.
   - Linux x86_64 (Steam Linux Runtime) or rely on Proton; avoid unsupported anti-cheat/codecs.
7. **Signing**:
   - Windows: Authenticode sign exe/dlls (`signtool sign /fd SHA256 /tr <RFC3161 URL> /td SHA256`) via Microsoft Artifact Signing or an OV/EV certificate. Expect SmartScreen warnings until reputation builds; EV no longer gives instant trust.
   - macOS: `codesign --force --options runtime --timestamp --entitlements game.entitlements --sign "Developer ID Application: <Team>"` (inner frameworks/dylibs first), `ditto -c -k --keepParent Game.app Game.zip`, `xcrun notarytool submit Game.zip --keychain-profile <profile> --wait`, `xcrun stapler staple Game.app`.
8. **Steamworks** (see `references/steam.md`): app + depots per OS, `steamcmd +login <builder> +run_app_build app_build_<AppID>.vdf +quit` from CI, set live on a `beta` branch first, then default.
9. **Deck review prep**: default controller config covers all content, correct glyphs, no "unsupported OS/GPU" warnings, no launcher needed, 30 fps at 800p default settings, text legible; then request review.

## Quality bar

- [ ] Steam Deck Verified checklist: default controller config reaches all content; glyphs match active device (no keyboard glyphs when pad is active); on-screen keyboard for text; 1280×800 or 1280×720 supported; smallest font ≥ 9 px at 1280×800; 30 fps default on Deck; no device-compatibility warnings; launcher (if any) fully controller-navigable; works under Proton if no native Linux build.
- [ ] Controls rebindable on keyboard and controller; sensitivity adjustable (Game Accessibility Guidelines basic).
- [ ] Separate volume sliders for music/SFX/speech; subtitles for all important speech, presentable clearly (Game Accessibility Guidelines basic; Xbox Accessibility Guidelines).
- [ ] No essential info by colour or sound alone; flash/shake reduction option (GAG basic; XAG photosensitivity guidance).
- [ ] All settings persist; saves in per-user OS location; atomic writes; Steam Cloud tested across two machines.
- [ ] Windows binaries Authenticode-signed with timestamp; macOS `spctl -a -vvv -t install Game.app` → "accepted, source=Notarized Developer ID"; `xcrun stapler validate` passes.
- [ ] Builds launch on a clean machine/VM with no dev tools installed.
- [ ] Alt-tab, display change, controller unplug/replug and sleep/resume handled (pause on controller disconnect).
- [ ] Original IP and licensed assets, including glyph sets and fonts.

## Common mistakes

- **Keyboard prompts with a controller in hand.** Prompts tied to platform, not last input. Fix: switch glyphs on the most recent input event; on Steam query action origins.
- **Double input on Steam.** Game reads XInput while Steam Input also emulates. Fix: use Steam Input API fully, or SDL ≥ 2.0.8 / SDL3 which can ignore Steam-configured controllers; test with Steam Input on and off.
- **Nintendo-layout confusion.** Hard-coded "A = confirm" by position. Fix: confirm/cancel by label via SDL button labels or Steam origins.
- **Notarization passes, Gatekeeper still blocks.** Unsigned nested dylib/plugin, extra entitlements, or `codesign --deep` hiding problems. Fix: sign inside-out explicitly, keep entitlements minimal, check `notarytool log`.
- **"Unidentified developer" after unzip.** Ticket not stapled or archive created with a tool that strips attributes. Fix: staple the .app, zip with `ditto`.
- **Saves in the install folder.** Program Files is read-only; Steam updates overwrite. Fix: per-user data folders.
- **Deck: Playable not Verified** because of a launcher with mouse-only UI or 8 px fonts. Fix: remove launcher, scale UI at 800p.
- **Proton breaks.** Unsupported anti-cheat middleware or video codecs. Fix: enable the anti-cheat vendor's Proton support or choose middleware that has it; use widely supported codecs (verify playback on Deck).
- **SmartScreen panic.** New certificate, no reputation yet. Fix: sign consistently with the same identity; sell through Steam where the client installs the files, and expect warnings on direct (browser) downloads until reputation builds.

## Verify before done

1. Fresh VM or clean user account per OS: install, launch, play 10 minutes, quit; repeat with only a controller.
2. Controller matrix: Xbox, PlayStation, Switch Pro (or Steam Controller/Deck) — prompts correct, rebinding works, unplug pauses.
3. macOS: `spctl -a -vvv -t install Game.app` and `xcrun stapler validate Game.app` outputs shown.
4. Windows: `signtool verify /pa /v Game.exe` output shown.
5. Steam: install from the beta branch on a second machine; Steam Cloud sync round-trip; Deck (or Deck-like 1280×800 window) run at default settings shows ≥ 30 fps.
6. Walk the quality bar and attach screenshots of the settings menu and prompts per controller.

## Handover

- Builds per OS, Steamworks build scripts (`app_build_*.vdf`, `depot_build_*.vdf`), IGA file, default controller config notes.
- `docs/release-checklist.md` (quality bar filled), `docs/platform-matrix.md` (OS × input × result).
- Signing notes: which identity, where credentials live (env vars like `APPLE_NOTARY_PROFILE`, `AZURE_*`), never the keys themselves.
- Store page assets list and `assets/LICENSES.md`.

## Examples

1. "Add proper controller support to my Godot platformer and get it Steam Deck Verified." → Action map, Steam Input IGA + default config, glyph switching, 800p UI pass, review checklist.
2. "Build and notarize the Mac version of my Unity game for Steam." → Universal build, inside-out codesign, notarytool + staple commands, Gatekeeper verification output.
3. "Set up Steam depots so I can upload Windows, Mac and Linux builds from CI." → app/depot VDFs per OS, steamcmd command, beta-branch release flow.
4. "Where should my game store save files on each OS?" → Per-OS paths, atomic save code, Steam Cloud config.

## References

- `references/input-and-controllers.md`: action design, Steam Input, SDL3, glyphs, deadzones; read at steps 1–3.
- `references/platforms.md`: per-OS builds, saves, signing, notarization, Linux/Proton; read at steps 5–7.
- `references/steam.md`: Steamworks depots, branches, Deck/Machine review criteria; read at steps 8–9.
- `references/sources.md`: all URLs used.
