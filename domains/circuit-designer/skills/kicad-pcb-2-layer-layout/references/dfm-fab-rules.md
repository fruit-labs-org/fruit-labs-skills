# DFM: fab limits and recommended 2-layer rules

Fab capability pages change. Re-read the page on order day; the values below were read on 2026-12-18 for **standard 2-layer FR-4, 1 oz outer copper**.

## Published minimums (absolute, not recommended)
| Item | Fab A (JLCPCB capabilities page) | Fab B (PCBWay capabilities page) |
|---|---|---|
| Min trace / space | 0.10 / 0.10 mm (4/4 mil) | 0.1 / 0.1 mm (4/4 mil) |
| Min mechanical drill | 0.15 mm (page also mentions 0.1 mm at extra cost; confirm) | 0.15 mm (max 6.0 mm) |
| Min via hole / via pad | 0.15 / 0.25 mm | not listed separately |
| PTH annular ring | recommended ≥ 0.25 mm, absolute min 0.18 mm | min 0.15 mm (6 mil) |
| Via hole-to-hole | 0.2 mm; pad hole-to-hole 0.45 mm | — |
| Copper to routed edge | ≥ 0.2 mm | 0.25 mm normal / 0.20 mm advanced (CNC) |
| Silkscreen line / text height | ≥ 0.15 mm / ≥ 1.0 mm | ≥ 0.15 mm / ≥ 0.8 mm |
| Pad to silkscreen | 0.15 mm | — |
| Solder mask bridge (1 oz) | 0.10 mm green etc., 0.13 mm black/white | 4 mil green (advanced table) |
| Min board size | 3 × 3 mm | — |

## Recommended design rules (yield margin, cheap tier)
Designing **at** the minimum works, but sits on the edge of yield and sometimes triggers a higher price tier. Defaults:
- Track / space: **0.2 / 0.2 mm** signals (0.15 mm only to escape fine-pitch parts).
- Via: **0.3 mm drill / 0.6 mm pad** (annular ring 0.15 mm); power vias 0.4/0.8 mm.
- PTH component holes: lead diameter + 0.2–0.3 mm; pad ≥ hole + 0.5 mm.
- Copper to edge: **0.3 mm**; to V-score centre line: ≥ 0.4 mm (check fab).
- Silk: 0.15 mm line, 1.0 mm text min (1.2 mm safer), 0.15 mm from pads.
- Solder mask expansion: 0 or as fab advises (KiCad default 0; the fab adjusts). Need a mask web between fine-pitch pads: pad gap ≥ 2 × expansion + mask bridge.

## Physical and electrical defaults for a standard order
- 1.6 mm FR-4 (standard Tg; ask for high-Tg only for hot or lead-free-reflow-heavy builds), 1 oz outer copper. 2 oz only for currents a wider trace or pour can't handle (and check minimum space rises).
- Surface finish: HASL lead-free for general use; **ENIG** for fine pitch (≤ 0.5 mm), QFN/BGA, or edge contacts (flatter pads).
- Green mask, white silk (cheapest, best contrast, smallest mask bridge).

## Assembly DFM
- All SMD on one side when possible; second side doubles setup.
- Keep ≥ 0.5 mm part-to-part (courtyard) for rework; ≥ 3–5 mm from board edge or add rails for conveyor (assembler-specific).
- 3 global fiducials in an asymmetric triangle when machine-assembled (common practice: 1 mm copper dot, 2–3 mm mask/keep-out), unless the assembler says otherwise.
- Paste on SMD pads only; large thermal pads: windowed paste (paste-aperture segmentation) to avoid floating/voids, thermal vias tented or plugged.
- Polarity marks visible after the part is placed (not under the body).

## Pre-order DFM checklist
- [ ] Board Setup rules ≥ fab minimums; DRC clean
- [ ] Outline closed on Edge.Cuts, single contour + internal cutouts
- [ ] No copper within edge clearance; no copper under V-score
- [ ] Annular rings ≥ recommended; no drills below fab min
- [ ] Silk legible, not on pads; board name, revision, date on silk
- [ ] Mask bridges possible between fine-pitch pads (or mask-opening merged intentionally)
- [ ] Fiducials / tooling holes as required by assembler
- [ ] Gerbers + drill checked in a viewer; DFM report from fab reviewed
