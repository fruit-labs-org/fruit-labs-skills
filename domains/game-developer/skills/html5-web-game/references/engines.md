# Web game engines: decision guide (checked 2026-12-18)

| Need | Pick | Why | Watch out |
|---|---|---|---|
| 2D arcade/puzzle/platformer, fast start | **Phaser 4** (4.0 released April 2026; 4.x line current) | Scenes, loader, arcade/matter physics, input, tweens, cameras built in; new WebGL renderer | Phaser 3 tutorials don't all apply; check the "Phaser 3 vs Phaser 4" notes before copying code |
| Custom 2D, max renderer speed, your own architecture | **PixiJS** | Very fast sprite batching, small API | No physics, scenes or input mapping: you build them |
| 3D, code-first, small bundle | **Three.js** | Huge ecosystem, tree-shakable | No physics or UI included; add Rapier/cannon-es and your own UI |
| 3D with physics, GUI, inspector | **Babylon.js** | Full engine in the browser, WebGPU and WebGL | Larger bundle; import only the modules you use (`@babylonjs/core/...`) |
| Team already in Godot | **Godot 4 web export** (current stable 4.8) | Same project for desktop/mobile/web | WebGL 2 / Compatibility renderer only; no C# web export in Godot 4; audio "Sample" mode lacks effects; threads need COOP/COEP |
| Unity team | Unity Web build | Reuse code | Large downloads; CrazyGames disables Unity games on iOS by default until they get enough plays |

## Rules of thumb
- Choose the engine with the smallest runtime that covers your needs. A 2D game rarely needs a 3D engine.
- Lock versions in `package.json` (exact, not `^`) for a release branch.
- TypeScript + Vite is the default toolchain: fast dev server, hashed asset names, tree-shaking.
- Never fetch engine code from a CDN at runtime for portal builds: bundle it. Portals and offline play need self-contained builds.

## Godot web export specifics (Godot docs, "Exporting for the Web")
- Default since 4.3: **single-threaded** export → no special headers, works on itch.io, Poki, CrazyGames.
- **Thread Support** on → needs `Cross-Origin-Opener-Policy: same-origin` and `Cross-Origin-Embedder-Policy: require-corp`, or the PWA service-worker workaround.
- `user://` persistence uses IndexedDB; blocked in private browsing and may need third-party cookies inside iframes.
- Fullscreen and pointer lock must be requested from an input event.
- Networking: HTTP, WebSocket, WebRTC only.
- Gamepads are detected only after a button press, and mappings can be wrong: always offer rebinding.
