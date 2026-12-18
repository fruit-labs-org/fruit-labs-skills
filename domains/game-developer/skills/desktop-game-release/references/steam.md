# Steamworks release and Deck/Machine compatibility

## Structure
- One App ID; one **depot per OS** (Windows, macOS, Linux) plus optional shared-content depot. Set OS on each depot in the partner site.
- Launch options per OS (executable path, arguments).
- Branches: `default` (public), `beta` (password optional) for release candidates. Always set a build live on `beta`, test install on a second machine, then promote to `default`.

## Upload from CI (SteamPipe)
```
steamcmd +login "$STEAM_BUILD_USER" +run_app_build /abs/path/app_build_<AppID>.vdf +quit
```
- Use a dedicated builder account with only build permissions; Steam Guard handled per Valve's docs. Credentials in CI secrets, never in the repo.
- `app_build` VDF: `appid`, `desc` (commit hash), `buildoutput`, `setlive` (only `beta` from CI), `depots` → `depot_build_*.vdf` with `ContentRoot` and `FileMapping`.
- Exclude debug symbols/PDBs from public depots (`FileExclusion`).

## Features to wire
- Steam Cloud (Auto-Cloud for simple per-OS paths, or the Remote Storage API).
- Achievements, rich presence, overlay (test overlay doesn't break input focus).
- Steam Input (see `input-and-controllers.md`).

## Compatibility review (Steam Deck and Steam Machine)
Ratings: **Verified**, **Playable**, **Unsupported**, **Unknown**. Results don't block sales; they change how the game is presented. Deck Verified implies Machine Verified. Most failures give Playable. Reviews aim to finish within about a week; results auto-publish after about a week. Fix and request a re-review with a new build.

Shared criteria:
- **Controller support:** default controller configuration gives access to all content; no in-game setting change needed to enable the controller.
- **Glyphs:** match the active device (Deck, Steam Controller, Xbox); no mouse/keyboard glyphs when not the active input. Steam Input API recommended.
- **Text input:** Steamworks text-entry API to show the on-screen keyboard, or a controller-usable built-in keyboard.
- **Performance:** default config playable — 30 fps at 800p (Deck), 30 fps at 1080p (Machine).
- **Seamlessness:** no warnings that the OS or GPU is unsupported; launchers must meet the same controller rules (Valve strongly recommends no launcher).
- **Proton:** blocking Proton bugs → Unsupported.

Deck-only display criteria:
- Resolution 1280×800 (preferred) or 1280×720.
- Text legible at 30 cm: smallest character ≥ 9 px tall at 1280×800; recommend 12 px; offer text-size option.
