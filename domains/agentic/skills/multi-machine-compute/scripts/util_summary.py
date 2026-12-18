#!/usr/bin/env python3
"""Summarise per-second GPU samples so "the GPU is busy" is a measured fact.

Collect samples on the GPU machine for the WHOLE job (not one snapshot):
  ssh gpu-box "nvidia-smi --query-gpu=timestamp,index,utilization.gpu,memory.used,temperature.gpu,power.draw --format=csv,noheader,nounits -l 1" > gpu_samples.csv
(stop with Ctrl-C when the job ends; confirm field names with
 `nvidia-smi --help-query-gpu` on that machine.)

Then:
  python3 util_summary.py gpu_samples.csv [--busy 60]

Output per GPU index: sample count, mean/median util, share of seconds below
the busy threshold, longest idle streak (seconds), peak memory and temperature.
Reads one file, writes nothing.
"""
import argparse
import csv
import statistics
import sys


def num(text):
    try:
        return float(text.strip().split()[0])
    except (ValueError, IndexError):
        return None


def main(argv=None):
    ap = argparse.ArgumentParser(description="Summarise nvidia-smi CSV samples.")
    ap.add_argument("csv", help="file from nvidia-smi ... --format=csv,noheader,nounits -l 1")
    ap.add_argument("--busy", type=float, default=60.0, help="util %% that counts as busy (default 60)")
    a = ap.parse_args(argv)

    gpus = {}
    with open(a.csv, newline="", encoding="utf-8", errors="replace") as fh:
        for row in csv.reader(fh):
            if len(row) < 3 or row[0].strip().lower().startswith("timestamp"):
                continue
            idx = row[1].strip()
            util = num(row[2])
            if util is None:
                continue
            g = gpus.setdefault(idx, {"util": [], "mem": [], "temp": []})
            g["util"].append(util)
            if len(row) > 3 and num(row[3]) is not None:
                g["mem"].append(num(row[3]))
            if len(row) > 4 and num(row[4]) is not None:
                g["temp"].append(num(row[4]))
    if not gpus:
        print("no samples parsed; expected csv,noheader,nounits rows: timestamp, index, util, ...")
        return 2

    verdict = 0
    for idx, g in sorted(gpus.items()):
        u = g["util"]
        low = [x < a.busy for x in u]
        streak = best = 0
        for flag in low:
            streak = streak + 1 if flag else 0
            best = max(best, streak)
        share_low = 100.0 * sum(low) / len(u)
        print("GPU %s: %d samples (~%d s), util mean %.0f%% median %.0f%%, "
              "below %.0f%% for %.0f%% of seconds, longest low streak %d s, "
              "peak mem %s MiB, peak temp %s C" % (
                  idx, len(u), len(u), statistics.mean(u), statistics.median(u),
                  a.busy, share_low, best,
                  int(max(g["mem"])) if g["mem"] else "?",
                  int(max(g["temp"])) if g["temp"] else "?"))
        if share_low > 20:
            verdict = 1
            print("  -> underused: look for CPU-side stalls (scene load per chunk, "
                  "CPU denoise/encode, disk or network reads) and fix before scaling out")
    return verdict


if __name__ == "__main__":
    sys.exit(main())
