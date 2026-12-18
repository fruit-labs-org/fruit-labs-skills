#!/usr/bin/env bash
# Pull-queue worker: claim chunks from a shared queue folder and run a command per chunk.
#
# usage: queue_worker.sh <worker-name> <queue-dir> '<command with {s} and {e}>'
#   queue-dir/todo/<id>.chunk holds "START END" (one line).
#   A worker claims a chunk with an atomic mv into doing/, then moves it to done/ or failed/.
#   The command MUST skip items whose output already exists, so re-queuing is safe.
#
# make chunks:  queue_worker.sh --make <queue-dir> <first> <last> <chunk-size>
# example:      queue_worker.sh gpu-box /share/job1/queue 'render.sh {s} {e}'
#
# Runs nothing outside the command you give it. Deletes nothing.
set -euo pipefail

if [ "${1:-}" = "--make" ]; then
  q=$2; first=$3; last=$4; size=$5
  mkdir -p "$q/todo"
  n=0
  for ((s = first; s <= last; s += size)); do
    e=$((s + size - 1)); [ "$e" -gt "$last" ] && e=$last
    printf '%s %s\n' "$s" "$e" > "$q/todo/$(printf '%06d' "$s").chunk"
    n=$((n + 1))
  done
  echo "made $n chunks in $q/todo"
  exit 0
fi

[ $# -eq 3 ] || { sed -n '2,13p' "$0"; exit 2; }
name=$1; q=$2; template=$3
[ -d "$q/todo" ] || { echo "no $q/todo" >&2; exit 2; }
mkdir -p "$q/doing" "$q/done" "$q/failed" "$q/logs"

ok=0; bad=0
while true; do
  c=$(ls "$q/todo" 2>/dev/null | head -n 1 || true)
  [ -z "$c" ] && break
  claim="$q/doing/$name.$c"
  mv "$q/todo/$c" "$claim" 2>/dev/null || continue   # another worker claimed it
  read -r s e < "$claim"
  cmd=${template//\{s\}/$s}; cmd=${cmd//\{e\}/$e}
  echo "$(date +%T) $name start $c ($s-$e)"
  if bash -c "$cmd" > "$q/logs/$name.$c.log" 2>&1; then
    mv "$claim" "$q/done/$c"; ok=$((ok + 1))
  else
    mv "$claim" "$q/failed/$c"; bad=$((bad + 1))
    echo "$(date +%T) $name FAILED $c (log: $q/logs/$name.$c.log)" >&2
  fi
done
echo "$name finished: $ok ok, $bad failed"
[ "$bad" -eq 0 ]
