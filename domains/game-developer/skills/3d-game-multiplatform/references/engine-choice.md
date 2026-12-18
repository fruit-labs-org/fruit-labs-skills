# Engine choice: Unity 6 vs Godot 4 vs Unreal 5 (checked 2026-12-18)

Licence summaries are for planning only. Read the current EULA/terms before committing, and get legal advice when revenue matters. No prices here: check the vendor's page.

## At a glance
| | Unity 6 | Godot 4 | Unreal Engine 5 |
|---|---|---|---|
| Current line | 6.3 LTS (Dec 2025; 2 years support) | 4.8 stable (Dec 2026) | 5.7 (Nov 2025) — check for newer |
| Language | C# | GDScript, C# (.NET), C++ via GDExtension | C++, Blueprints |
| Licence model | Subscription plans by revenue/funding: Personal (free) below a threshold of USD 200k revenue+funding in last 12 months; Pro above; Enterprise above USD 25M. Runtime fee cancelled. Splash screen optional for Personal on Unity 6. | MIT: no fees, no royalties, keep the copyright/licence notice | Free to use; 5% royalty on gross revenue above the first USD 1M lifetime per product (exclusion conditional on notifying Epic on release); Epic Games Store revenue royalty-free. EULA update of 10 Dec 2026 moved royalty terms into the main agreement. |
| 5 desktop+mobile targets | Yes (URP across all) | Yes (C# on mobile/web has limits — check current docs; no C# web export) | Yes (iOS/macOS builds need a Mac) |
| Mobile 3D strength | Strong, mature | Good for stylised/light 3D; test Mobile renderer early | Possible, but heavy; needs aggressive scaling and mobile-specific lighting |
| High-end visuals | HDRP (desktop/console only) | Forward+ improving (SDFGI, SSR) | Best in class (Lumen, Nanite, MetaHuman, Substrate) |
| Editor on Linux | Yes | Yes | Yes |
| Source access | No (paid plans offer some) | Full | Full (GitHub, after account linking) |

## Decision guide
- **Choose Unity** when the team knows C#, the game targets mobile first or equally, and you want mature ads/IAP/analytics packages and a big asset store.
- **Choose Godot** when you want no licence obligations, a light editor, fast iteration, stylised 3D, and you accept a smaller asset/plugin ecosystem and fewer console options (consoles via third-party porting companies).
- **Choose Unreal** when visuals are the selling point on PC/console, the team has C++ or strong Blueprint skills, and mobile is secondary or a scaled-down version.
- **Avoid switching engines mid-project.** Prototype the riskiest system (e.g. large open area on the lowest phone) in the chosen engine during week 1–2.

## Questions that settle it
1. Lowest device and frame rate? (A 30 fps 3D game on a 4 GB Android rules out most Unreal high-end features.)
2. Team language today?
3. Revenue/funding expectations vs licence thresholds?
4. Need consoles? (All three can reach consoles; Unity/Unreal have first-party support paths, Godot via porting partners.)
5. Asset needs: marketplace availability for your art style?

## Godot 4.6+ notes
- 4.6 (Jan 2026) made Jolt the default 3D physics and Direct3D 12 the default renderer backend on Windows; check release notes for later changes.
- Web export: Compatibility (WebGL 2) only.
