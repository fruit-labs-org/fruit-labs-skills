# Rendering tiers, textures and budgets

## Quality tiers (starting template — tune with real profiling)
| Setting | Low (phone) | Medium (Deck/old laptop) | High (mid PC) |
|---|---|---|---|
| Target fps | 30 | 30–60 | 60 |
| Render scale | 0.7–0.85 + upscale | 0.85–1.0 | 1.0 |
| Shadows | 1 cascade, short distance, low res | 2 cascades | 3–4 cascades |
| Lighting | Baked lightmaps + light probes | Baked + few real-time | Real-time GI where engine supports |
| Post | Tonemap + colour only | + bloom | + SSAO, SSR, motion blur (toggle) |
| LOD bias | Aggressive | Normal | Quality |
| Texture mip limit | Half resolution | Full | Full |
| Particles | 25–50% | 75% | 100% |

Engine mapping:
- **Unity URP:** one URP Asset + Renderer per tier assigned in Quality settings; SRP Batcher on; GPU Resident Drawer / instancing where supported.
- **Godot:** Project Settings per-platform overrides (`.mobile` feature tag), Mobile renderer for phones; LOD and visibility ranges; baked LightmapGI for mobile.
- **Unreal:** Scalability groups (`sg.*` cvars) per tier via `DefaultScalability.ini` / Device Profiles for Android/iOS; Mobile renderer with baked lighting; Lumen/Nanite off on mobile tier.

## Texture compression by platform (Unity 6.3 docs; same principles in other engines)
| Platform | RGB | RGBA | HDR | Notes |
|---|---|---|---|---|
| Desktop | DXT1 (BC1) | BC7 (quality) or DXT5 (BC3, faster) | BC6H | BC7/BC6H unsupported on DX10-class GPUs (very old) |
| iOS | ASTC (A8+ chips) | ASTC | ASTC HDR | Block 4×4 (8 bpp) to 12×12 (0.89 bpp) |
| Android | ASTC (most GLES 3.1/Vulkan GPUs) | ASTC | ASTC HDR only compressed HDR option | ETC2 fallback for older GLES 3.0 GPUs; unsupported ASTC decompresses to RGBA32 (memory spike). Use texture-compression targeting on Google Play. |

ASTC block guide: 4×4 for UI/hero textures, 6×6 general albedo, 8×8 for large terrain/background; normal maps 4×4–5×5.

## Budget sheet (`docs/budgets.md`) — fill per tier with measured numbers
| Metric | Low target | How to measure |
|---|---|---|
| Frame time p95 | ≤ 33.3 ms | Engine profiler on device, 10-min session |
| CPU main thread | ≤ ~20 ms | Profiler |
| Draw calls / batches | set per game after first profile | Frame debugger / RenderDoc / Unreal `stat rhi` |
| Triangles in view | set per game | Profiler stats |
| Texture memory | fits device tier RAM with headroom | Memory profiler |
| App size | store download limits & user tolerance | Build report |

Numbers marked "set per game" have no universal value; derive them from the first device profile rather than copying someone else's.

## Mobile thermal rule
Measure after 10 minutes, not 1. Cap fps at 30 on Low, reduce render scale before cutting gameplay features, and avoid continuous 100% GPU.
