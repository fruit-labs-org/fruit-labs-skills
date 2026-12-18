# Loop, input, audio and performance

## Fixed-timestep loop (after Gaffer on Games, "Fix Your Timestep")
```ts
const DT = 1 / 60;           // simulation step (s)
const MAX_FRAME = 0.25;      // clamp after tab switch / hitch
const MAX_STEPS = 5;         // avoid spiral of death
let acc = 0, last = performance.now() / 1000;

function frame(nowMs: number) {
  const now = nowMs / 1000;
  let ft = Math.min(now - last, MAX_FRAME); last = now;
  acc += ft;
  let steps = 0;
  while (acc >= DT && steps < MAX_STEPS) { savePrevState(); update(DT); acc -= DT; steps++; }
  if (steps === MAX_STEPS) acc = 0;           // drop the backlog rather than freeze
  render(acc / DT);                           // alpha: blend prev → current
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
```
Phaser and Babylon have their own loops; still keep gameplay in fixed steps (Phaser: physics `fps` config; Babylon: `scene.onBeforeRenderObservable` with your accumulator, or the physics engine's fixed step).

## Audio unlock
```ts
let ctx: AudioContext | undefined;
startButton.addEventListener('click', async () => {
  ctx ??= new AudioContext();
  if (ctx.state !== 'running') await ctx.resume();
  startGame();
}, { once: true });
document.addEventListener('visibilitychange', () => document.hidden ? ctx?.suspend() : ctx?.resume());
```
- Chrome: a context created before a user gesture starts `suspended`; `resume()` after a click. Use `click` as the activation event; other events are not consistent across browsers.
- iOS: the hardware silent switch can mute Web Audio; tell players in settings/help.

## Input
- Pointer Events for mouse/touch/pen; `setPointerCapture` for drags; `touch-action: none` on the canvas.
- Keyboard: use `event.code` (layout-independent physical key, e.g. `KeyW`) for movement, `event.key` for text.
- Gamepad: `navigator.getGamepads()` each frame; use `mapping === "standard"` layout indices; apply a radial deadzone (~0.15–0.2) and let players change it.
- Show prompts for the last-used device (keyboard vs touch vs pad).

## Asset budgets (starting points, tune per game)
| Item | Budget |
|---|---|
| First-play download | ≤ 10 MB target, ≤ 20 MB hard (CrazyGames mobile homepage) |
| Texture atlas | ≤ 2048×2048 per page on mobile |
| Music | 1 loop for menu + 1 for play at first load, ~96–128 kbps |
| SFX | short, mono, preloaded |
| Draw calls (2D) | batch into few atlases; avoid per-sprite textures |
| JS bundle | engine + game, gzip/brotli served; check with `vite build` report |

Image formats: WebP for most, AVIF if you test decode speed on low-end phones, PNG for pixel art (lossless). Audio: Opus/OGG is not supported everywhere on older Safari; ship AAC/M4A as a fallback or test target browsers.

## Profiling on low-end mobile
1. Android phone + `chrome://inspect` remote debugging; record Performance for 60 s of play.
2. Look for: long frames (> 16.7 ms), GC sawtooth (allocations in `update` — pool bullets/particles), layout thrash (DOM UI updated every frame).
3. Reduce: DPR cap 2, fewer particles, smaller render target, object pools, no `new` in hot loops, avoid `filter`/blur shaders on mobile.
4. Memory: watch the JS heap and GPU textures; WebGL context loss can happen on low-memory phones — listen for `webglcontextlost` and show a reload prompt.

## PWA (own site)
- `manifest.webmanifest` (name, icons 192/512, `display: fullscreen` or `standalone`, `orientation`).
- Service worker caches the hashed build files (e.g. Workbox or a small hand-written cache-first worker). Bump the cache name each release.
- Don't add a PWA to portal builds; portals host the files.
