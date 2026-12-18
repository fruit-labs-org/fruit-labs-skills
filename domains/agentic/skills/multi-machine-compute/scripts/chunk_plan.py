#!/usr/bin/env python3
"""Plan chunk size and ETA for a job split across several workers.

Model: each chunk pays a fixed setup cost (load the scene/model/container,
warm caches) and then a per-item cost. Workers pull chunks from a shared
queue, so the job ends when the slowest worker finishes its last chunk.

  python3 chunk_plan.py --items 1800 --worker gpu-box:18:60 --worker laptop:35:45
  python3 chunk_plan.py --items 1800 --worker gpu-box:18:60 --chunks 5,10,30,60

--worker NAME:SECONDS_PER_ITEM:SETUP_SECONDS_PER_CHUNK (repeat per worker)
Prints a table: chunk size -> total time, overhead share, tail idle time.
Pure arithmetic: runs nothing, touches no files.
"""
import argparse
import heapq
import sys


def simulate(items, chunk, workers):
    """Greedy pull queue. Returns (makespan_s, per-worker busy seconds, setup seconds)."""
    chunks = []
    left = items
    while left > 0:
        n = min(chunk, left)
        chunks.append(n)
        left -= n
    heap = [(0.0, i) for i in range(len(workers))]
    heapq.heapify(heap)
    busy = [0.0] * len(workers)
    setup = 0.0
    for n in chunks:
        t, i = heapq.heappop(heap)
        _, per_item, per_chunk = workers[i]
        dur = per_chunk + n * per_item
        busy[i] += dur
        setup += per_chunk
        heapq.heappush(heap, (t + dur, i))
    makespan = max(t for t, _ in heap)
    return makespan, busy, setup


def fmt(sec):
    sec = int(round(sec))
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return "%d:%02d:%02d" % (h, m, s)


def parse_worker(text):
    try:
        name, per_item, per_chunk = text.split(":")
        return name, float(per_item), float(per_chunk)
    except ValueError:
        raise argparse.ArgumentTypeError("use NAME:SECONDS_PER_ITEM:SETUP_SECONDS, e.g. gpu-box:18:60")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Plan chunk size and ETA across workers.")
    ap.add_argument("--items", type=int, required=True, help="frames / test files / clips / prompts")
    ap.add_argument("--worker", type=parse_worker, action="append", required=True)
    ap.add_argument("--chunks", default="1,5,10,20,30,50,100", help="chunk sizes to compare")
    a = ap.parse_args(argv)
    sizes = sorted({int(x) for x in a.chunks.split(",") if x.strip()})

    print("items=%d workers=%s" % (a.items, ", ".join(
        "%s(%gs/item,+%gs/chunk)" % w for w in a.worker)))
    print("%6s %10s %9s %10s  %s" % ("chunk", "total", "setup%", "tail-idle", "busy per worker"))
    best = None
    for c in sizes:
        span, busy, setup = simulate(a.items, c, a.worker)
        work = sum(busy)
        idle = sum(span - b for b in busy)
        print("%6d %10s %8.0f%% %10s  %s" % (
            c, fmt(span), 100 * setup / work if work else 0, fmt(idle),
            ", ".join("%s %s" % (w[0], fmt(b)) for w, b in zip(a.worker, busy))))
        if best is None or span < best[1]:
            best = (c, span)
    print("\nfastest: chunk %d -> %s. Prefer the largest chunk within ~5%% of it: "
          "fewer reloads, but a small enough last chunk that no worker idles long."
          % (best[0], fmt(best[1])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
