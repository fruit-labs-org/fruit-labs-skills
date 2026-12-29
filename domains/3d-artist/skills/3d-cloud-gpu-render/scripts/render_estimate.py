#!/usr/bin/env python3
"""Estimate rented-GPU time (and cost) from measured seconds per frame.

  render_estimate.py --frames 1800 --sec-per-frame 6 --gpus 4 --procs-per-gpu 3

--sec-per-frame is the time ONE process takes for one frame while its neighbours are also
running (read it from the test on the rented machine, at final settings).
--price-per-hour is optional: type the figure shown in the offer you are looking at.
"""
import argparse

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--frames", type=int, required=True)
ap.add_argument("--sec-per-frame", type=float, required=True)
ap.add_argument("--gpus", type=int, default=1)
ap.add_argument("--procs-per-gpu", type=int, default=1)
ap.add_argument("--setup-min", type=float, default=3.0, help="install, upload, warm-up, test frames")
ap.add_argument("--tail-min", type=float, default=3.0, help="encode, copy home, checks")
ap.add_argument("--margin", type=float, default=0.3, help="0.3 = plus 30%% on render time")
ap.add_argument("--price-per-hour", type=float)
a = ap.parse_args()
if min(a.frames, a.sec_per_frame, a.gpus, a.procs_per_gpu) <= 0:
    ap.error("frames, sec-per-frame, gpus and procs-per-gpu must be positive")

render = a.frames * a.sec_per_frame / (a.gpus * a.procs_per_gpu) / 60
billed = a.setup_min + render * (1 + a.margin) + a.tail_min
print(f"frames per minute : {a.frames / render:.0f}")
print(f"render            : {render:.1f} min (with margin {render * (1 + a.margin):.1f})")
print(f"billed, estimate  : {billed:.1f} min")
print(f"stop limit        : {2 * billed:.0f} min (look again if it is still running)")
if a.price_per_hour is not None:
    print(f"cost, estimate    : {billed / 60 * a.price_per_hour:.2f} (plus storage and bandwidth)")
