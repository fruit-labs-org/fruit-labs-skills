# Game developer cheatsheet (checked 2026-12-18)

## Rule zero: original IP only
- Never clone a game, its name, characters, art, audio, UI or level layouts. Genre conventions are fine; copying expression is not.
- Every third-party asset (art, audio, fonts, glyphs, code) is CC0 or licensed for shipped use on every target; record it in `assets/LICENSES.md`.
- Search your title in stores and trademark databases before you announce it.

## Design
- One-page GDD first; 3 pillars decide every feature; all numbers in one `tuning.csv`.
- Core loop: action → feedback → reward → choice. Draw it.
- Playtest with 5–8 target players per round, think-aloud, stay silent; tag notes bug / usability / design / opinion; rank by severity × players.

## Game loop and input
- Fixed timestep with accumulator; clamp frame time (0.25 s); cap steps per frame; interpolate rendering.
- Map input to actions, never to keys. Prompts follow the last-used device.
- Rebindable controls, adjustable sensitivity and deadzone, toggle instead of hold.

## Web
- Audio: create/resume `AudioContext` inside the first click.
- First download ≤ 10 MB target; ≤ 20 MB for CrazyGames mobile homepage; ≤ 50 MB CrazyGames initial.
- itch.io zip: `index.html` at root, ≤ 1,000 files, ≤ 500 MB extracted, ≤ 200 MB per file.
- Poki: their SDK ads only; no splash screens or outgoing links.
- Godot web: single-threaded export (default since 4.3), WebGL 2, no C# web export.

## Mobile (Dec 2026)
- Google Play: target API 36; AAB; Play Billing Library 8+; acknowledge/consume purchases.
- Apple: build with Xcode 26 / iOS 26 SDK; privacy manifest; StoreKit 2 + server JWS verification; Restore Purchases.
- EEA/UK/CH: Google-certified TCF CMP (e.g. UMP) before any personalised ad request.
- iOS tracking needs ATT permission (guideline 5.1.2).
- Paid random items: show odds per item type before purchase (Apple 3.1.1, Google Play). Loot-box laws vary: legal review.
- Kids in audience: Families self-certified ad SDKs only (Play); no third-party analytics/ads in Apple Kids Category.
- Data safety / App Privacy answers must include every third-party SDK.
- Rewarded = opt-in, grant on reward callback. Interstitials only at breaks, frequency-capped.

## Desktop and Steam
- Saves: `%APPDATA%` (Win), `~/Library/Application Support` (mac), `$XDG_DATA_HOME` (Linux). Atomic write + backup.
- macOS: hardened runtime + timestamp, sign inside-out, `notarytool submit --wait`, `stapler staple`, check `spctl`.
- Windows: Authenticode + timestamp; EV no longer skips SmartScreen reputation.
- Steam Deck Verified: default controller config reaches everything; correct glyphs; on-screen keyboard; 1280×800; text ≥ 9 px (aim 12); 30 fps default; no launcher.
- Steam: one depot per OS; set builds live on `beta` first.

## 3D multiplatform
- Unity 6 (URP everywhere), Godot 4 (Mobile/Compatibility for phones), Unreal 5 (scalability + mobile renderer).
- Licences: read current terms (Unity plan thresholds; Unreal royalty above a revenue exclusion; Godot MIT).
- Textures: desktop BC7/BC6H; iOS ASTC; Android ASTC + ETC2 fallback.
- Build the lowest phone from week one; measure 10-minute sessions for thermal throttling.

## Accessibility (Game Accessibility Guidelines, basic tier)
- Remap controls; subtitles for important speech; separate music/SFX/speech volume.
- No essential info by colour or sound alone; readable default text; high contrast.
- Difficulty options; avoid flicker; settings saved.

## Done means proven
- Real device runs, profiler numbers, store validators (Poki Inspector, Play pre-launch report, `spctl`), build reports, playtest summary.
