---
name: html5-web-game
description: Builds and ships an original HTML5/browser game that loads fast and runs well on low-end phones, then packages it for itch.io, CrazyGames, Poki or your own site. Covers engine choice (Phaser, PixiJS, Three.js, Babylon.js, Godot web export), a fixed-timestep loop, touch/keyboard/gamepad input, audio unlock, asset budgets, PWA/offline and portal SDK rules. Use when the user asks for a web game, browser game, HTML5 game, "make a game that runs in the browser", a game jam entry, or to publish a game on itch.io, Poki or CrazyGames.
license: MIT
metadata:
  author: Fruit Labs
  domain: game-developer
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# HTML5 / web game

You get a playable, original browser game: a build folder with `index.html`, a fixed-timestep game loop, input that works on touch, keyboard and gamepad, audio that starts after the first tap, and a first-play download small enough for portals (target ≤ 10 MB, hard ceiling 20 MB for mobile-homepage eligibility on CrazyGames). The result runs at a steady 60 fps on a mid-range phone and passes the portal's technical checklist.

**Original IP only.** Never clone an existing game, its name, characters, art, audio, UI or level layouts. Use only original assets or properly licensed ones (CC0, or bought with the licence file stored in `assets/LICENSES.md`).

## Intake

1. **Genre and core verb** (jump, match, shoot, merge…)? Default: a one-screen arcade game with one core verb, sessions of 1–3 minutes.
2. **Target**: own site, itch.io, CrazyGames or Poki? Default: itch.io first (no SDK), portal SDK added later.
3. **2D or 3D?** Default: 2D with Phaser 4. 3D → Three.js (code-first) or Babylon.js (batteries-included).
4. **Orientation and devices**: Default: landscape 16:9 that letterboxes, mobile-first, playable with one thumb.
5. **Monetisation**: Default: none. On Poki/CrazyGames only their SDK ads are allowed; never add another ad network.
6. **Save data**: Default: `localStorage` for settings and best score; no accounts.

## Output levels

- **quick**: a single-file prototype (`index.html` + inline JS), placeholder shapes, one level.
- **standard** (default): Vite + TypeScript project, engine of choice, title/play/game-over loop, audio, settings, build under budget, itch.io zip.
- **detailed**: standard + portal SDK integration (loading/gameplay events, ads, cloud save), PWA, analytics events, 3 difficulty tiers.
- **expert**: detailed + performance profiling report on a low-end Android, texture atlases/compressed textures, multiple portal builds from one codebase, CI build.
- **Audience**: `beginner` = commented code and a "how to change things" README; `pro` = terse code, architecture notes; `client-ready` = build + store page copy + screenshots + licence list.

## Workflow

1. **Pick the engine** (see `references/engines.md`):
   - Phaser 4 for most 2D (scenes, physics, loader, input built in).
   - PixiJS when you only need a fast 2D renderer and will write game logic yourself.
   - Three.js / Babylon.js for 3D; Babylon if you want physics, GUI and inspector included.
   - Godot 4 web export when the team already uses Godot. Use GDScript (C# projects cannot export to web in Godot 4), Compatibility renderer (WebGL 2 only).
2. **Scaffold**: `npm create vite@latest <game> -- --template vanilla-ts`, then add the engine package. Keep `src/scenes/`, `src/systems/`, `public/assets/`.
3. **Game loop**: fixed simulation step with an accumulator and render interpolation (Gaffer "Fix Your Timestep"): `dt = 1/60`, clamp frame time to 0.25 s, cap steps per frame (e.g. 5). Never tie speed to frame rate; 120 Hz phones run twice as fast otherwise.
4. **Input layer**: map raw input to actions (`jump`, `left`, `pause`).
   - Pointer Events (`pointerdown/up/move`) cover mouse, touch and pen; set `touch-action: none` on the canvas.
   - Gamepad API: poll `navigator.getGamepads()` each frame; gamepads appear only after a button press.
   - On-screen controls ≥ 44×44 CSS px with spacing; never rely on hover.
5. **Audio**: create or `resume()` the `AudioContext` inside the first `click`/`pointerup` handler ("Tap to start" screen). Separate music and SFX volumes; mute when `document.hidden`.
6. **Assets** (see `references/performance.md`): pack sprites into atlases (≤ 2048×2048 for old phones), use WebP/AVIF for big images, OGG + M4A or a single AAC/Opus where supported, lazy-load later levels after `gameplayStart`.
7. **Scaling**: render at a logical resolution, scale to fit with letterboxing, cap `devicePixelRatio` at 2 on mobile.
8. **Pause rules**: pause on `visibilitychange`, on blur, and whenever a portal ad starts; restore audio state after.
9. **Saves**: wrap `localStorage` in try/catch (it throws in some private modes and sandboxed iframes); version the save schema.
10. **Portal SDK** (see `references/portals.md`): call loading-start/finish, gameplay start/stop, show ads only at natural breaks, rewarded ads only on player opt-in.
11. **PWA (own site only)**: manifest + service worker cache for offline play; skip on portals (they host and cache for you).
12. **Build**: `npm run build`, then run `python3 scripts/check_web_build.py dist` to check size, file count, `index.html` and the largest files against itch.io/CrazyGames limits.

## Quality bar

- [ ] First-play download ≤ 20 MB (CrazyGames mobile-homepage limit); target ≤ 10 MB (Poki guidance 8–10 MB); total ≤ 50 MB initial for CrazyGames.
- [ ] itch.io zip: `index.html` at root, ≤ 1,000 files, ≤ 500 MB extracted, no file > 200 MB, paths ≤ 240 chars, case-correct.
- [ ] Simulation uses a fixed timestep; game speed identical at 30, 60 and 120 Hz.
- [ ] Playable with touch only, keyboard only and (if declared) gamepad only.
- [ ] No sound before the first user gesture; music/SFX volume controls; muted when tab hidden.
- [ ] Stable 60 fps (or locked 30) on a mid-range Android in Chrome; no GC spikes > 1 frame in a 60 s profile.
- [ ] Pauses on tab hide and during ads; resumes correctly.
- [ ] No external links, splash screens or third-party ads when on Poki (portal rule).
- [ ] Text ≥ 16 CSS px on mobile, contrast ≥ 4.5:1 (WCAG 2.2 AA for UI text), no essential info by colour alone, no flashing > 3 per second (WCAG 2.3.1).
- [ ] Every asset is original or licensed, listed in `assets/LICENSES.md`; game name checked for clashes.
- [ ] Works served over HTTPS from a subfolder and inside an iframe.

## Common mistakes

- **Speed depends on frame rate.** `x += speed` per `requestAnimationFrame` runs 2× on 120 Hz screens. Fix: fixed step + accumulator.
- **"Spiral of death" after a tab switch.** Huge `dt` on return triggers hundreds of steps. Fix: clamp frame time and cap steps per frame.
- **Silent game on iOS.** AudioContext created at load stays `suspended`. Fix: resume inside the first tap handler and check `ctx.state`.
- **Godot web export breaks on itch.io.** Threaded export needs COOP/COEP headers for `SharedArrayBuffer`. Fix: use the default single-threaded export (Godot 4.3+), or enable PWA headers workaround on your own host.
- **Huge first load.** All levels and music loaded upfront. Fix: preload only the menu and level 1; stream the rest after gameplay starts. CrazyGames measures size until `gameplayStart`.
- **Blurry or slow on retina phones.** Rendering at DPR 3. Fix: cap DPR at 2, use a logical resolution.
- **Lost saves.** `localStorage` blocked in an iframe or private mode crashes the game. Fix: try/catch and in-memory fallback; use the portal's data module where provided.
- **Page scrolls or zooms while playing.** Fix: `touch-action: none`, prevent default on game keys (space, arrows), `user-scalable=no` only inside the game page.
- **Ads during gameplay.** Portals reject it. Fix: commercial breaks only between rounds; rewarded only on a button the player presses.

## Verify before done

1. Run `python3 scripts/check_web_build.py dist` and show the output (sizes, counts, warnings).
2. Serve the build (`npx vite preview` or `python3 -m http.server -d dist`) and play a full loop: title → play → lose → retry.
3. Chrome DevTools: Network tab with "Fast 4G" + cache disabled; record time to first interactive frame. Performance tab: 60 s recording, no long frames.
4. Toggle the display to 120 Hz (or throttle CPU 4×) and confirm game speed is unchanged.
5. Test on one real phone (touch, audio unlock, rotate, background/foreground).
6. For portals, run their QA tool (Poki Inspector, CrazyGames SDK QA tool) and fix every warning.
7. Re-read the intake answers and confirm each one is met.

## Handover

- `dist/` build and the upload zip; source repo with README (run, build, where to change levels/tuning).
- `assets/LICENSES.md` (every third-party asset, licence, source URL).
- `docs/portal-checklist.md` with the filled quality bar and size report.
- Store page copy: title, short description, controls, 3–5 screenshots at the portal's sizes, a GIF.

## Examples

1. "Make me a one-button endless runner for the browser that works on phones." → Phaser 4 + Vite project, tap-to-jump, fixed step, audio unlock, ≤ 5 MB build, itch.io zip.
2. "Port my Godot 4 puzzle game to the web and put it on itch.io." → Single-threaded web export, Compatibility renderer check, audio/save fixes, itch upload settings, size report.
3. "Get my HTML5 game ready for CrazyGames with rewarded ads." → SDK integration (loading, gameplay events, rewarded ad on a 'revive' button, pause on ad), size under 20 MB initial, QA tool run.
4. "Build a small 3D marble game in the browser." → Three.js or Babylon.js scene, physics, gyro/touch/keyboard input, compressed textures, performance profile on a phone.

## References

- `references/engines.md`: engine decision guide and versions; read at step 1.
- `references/performance.md`: loop code, asset budgets, mobile profiling; read at steps 3–7 and when it stutters.
- `references/portals.md`: itch.io, CrazyGames, Poki rules and SDK events; read before publishing.
- `references/sources.md`: all URLs used.
- `scripts/check_web_build.py`: size and file-count checker for a build folder.
