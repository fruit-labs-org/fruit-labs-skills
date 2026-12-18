# Flamenco setup for a two-machine studio farm

## Topology that worked
- Manager on the always-on Windows GPU box (it also hosts the SMB share).
- Workers: one GPU worker on the Mac, one on the Windows box. No CPU-only workers.
- Shared storage: `<share>/projects`, `<share>/render`, `<share>/archive`. Mac mounts it at `/Volumes/<Share>`; Windows sees it as a drive letter (UNC paths are not supported by Flamenco).
- Flamenco 3.9.x (3.9.3, July 2026; 3.10 in development). Same Blender version on every worker.

## Storage rules (from the Flamenco docs)
- Every machine must reach the same storage, and a written file must be visible to all workers at once (NAS-like). Dropbox/Syncthing-style sync is not supported.
- Shaman (content-addressed upload) needs symlinks; on CIFS/SMB mounts use `mfsymlinks`. It is off by default on Windows managers. With a simple share and self-contained packed files, Shaman is not needed.

## Path variables
- Use two-way variables so the same job path maps per platform, for example `{storage}` = `/Volumes/<Share>` on macOS and `R:\` on Windows; `{blender}` = the Blender executable per platform. Set them in `flamenco-manager.yaml`.

## Job settings (Simple Blender Render)
| Key | Value |
|---|---|
| `frames` | `first-last` including handles |
| `chunk_size` | 20–30 (default 1 is far too small for heavy scenes) |
| `render_output_root` | `{storage}/render/` |
| `add_path_components` | 0–1 (the film setup used a timestamp folder per submit) |
| Scene | named `Scene` in the packed file |

## Measured rates (December 2026)
| Job | Laptop Apple GPU | 4 GB RTX 3050 laptop |
|---|---|---|
| EEVEE 4K 32 spp, product scene | 10–17 s/frame | 6–12 s/frame |
| EEVEE 720p 64 spp | ~3 s/frame | ~1 s/frame |
| EEVEE 1080p 16 spp | 1.0–1.3 s | 0.8 s |
| Cycles 1440p 48 spp + GPU denoise | ~35 s | ~18 s (29 s with CPU denoise) |
| Combined overnight 4K | ~10 frames/min → 3,465 frames in ~6 h 40 min | |

## Overnight runbook
1. Pack all shots (`farm_pack.py`), submit, note job IDs in MEMORY.md.
2. `caffeinate -dimsu -t 43200 &` on the Mac; Windows power plan "never sleep" while plugged in.
3. Start `gpu_watch.sh` for one minute on each GPU; both should average > 90 %.
4. Auto-submit loop (optional) for shots waiting on another agent: poll for the ready marker, pack, submit; re-add a shot if packing failed.
5. Morning: `count_frames.py`, contact sheet, re-submit gaps.

## Remote helper machines
- Run heavy third-party tools (AI upscalers, Docker) on the GPU box over SSH, not on the main laptop.
- On Windows, SSH sessions see only the Machine PATH; put wrappers there. PowerShell `.ps1` may be blocked by execution policy: call executables directly.
