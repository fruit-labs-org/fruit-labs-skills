# Web portals: rules that block a launch (checked 2026-12-18)

Rules change. Re-read each portal's current docs before submitting.

## itch.io (HTML5 upload)
- Zip must contain `index.html` (at root of the zip). Single-file HTML uploads can't reference other files.
- Limits: ≤ 1,000 files after extraction; ≤ 500 MB total extracted; ≤ 200 MB per file; path ≤ 240 characters; names are case-sensitive, UTF-8.
- Options: "Embed in page" (you set viewport size; optional auto fullscreen button) or "Click to launch in fullscreen". "Mobile Friendly" forces fullscreen launch on phones. "Click to Play" on by default; turning it off can leave audio muted.
- `SharedArrayBuffer` support is an embed option on itch (per community reports; not on the docs page) — prefer single-threaded builds anyway.
- Upload with the web dashboard or `butler` CLI; butler does not raise HTML size limits. Larger limits are granted by request.

## CrazyGames
- Initial download ≤ 50 MB; ≤ 20 MB to be eligible for the mobile homepage. Measured from load start until the SDK `gameplayStart` call.
- Total size ≤ 250 MB (50 MB without SDK); ≤ 1,500 files.
- SDK optional for "basic launch", mandatory for "full launch" (ads, gameplay events, data/save modules).
- Unity games are disabled on iOS by default until evaluated.
- Use their QA tool / preview before submitting.

## Poki
- Poki SDK required; it provides ads — **no other ads allowed**. Remove splash screens and outgoing links.
- File size target around 8–10 MB (guidance, not a published hard limit). Use **Poki Inspector** to see load time and size.
- Commercial breaks at natural pauses; rewarded breaks only when the player chooses. Mute and pause during any break.
- Contract-level: game must work without critical issues for ≥ 85% of users on each platform (partner deals page).

## SDK event pattern (generic)
```
init SDK → loading start → (load menu + level 1) → loading finished
on Play: gameplayStart()
on death / level end: gameplayStop() → commercialBreak() → resume on callback
on "Revive" button: rewardedBreak() → grant reward only if success callback
```
Never grant a reward before the success callback. Always pause game and audio on ad start and restore after, even if the ad fails.

## Other channels
- YouTube Playables: initial bundle under 30 MiB plus its own certification (separate program; read its requirements).
- Own site: HTTPS, PWA optional, consider COOP/COEP headers only if you need threads.
