#!/bin/bash
# memguard.sh MIN_AVAIL_KB TIMEOUT_S cmd... : run cmd; kill its whole process tree if system MemAvailable drops below MIN_AVAIL_KB
# (summed RSS over-counts the Mathlib .olean files every lean process mmaps, so it is the wrong measure for lake builds) — erdos 2026-12-01
MIN=$1; TO=$2; shift 2
"$@" & P=$!
low=99999999999; t0=$SECONDS
while kill -0 $P 2>/dev/null; do
  a=$(awk '/MemAvailable/{print $2}' /proc/meminfo); [ "$a" -lt "$low" ] && low=$a
  d=$(df -k --output=avail / | tail -1)
  if [ "$d" -lt 4000000 ] || [ "$a" -lt "$MIN" ] || [ $((SECONDS-t0)) -gt "$TO" ]; then
    pids="$P"; front="$P"; while [ -n "$front" ]; do nxt=$(for q in $front; do pgrep -P $q; done); pids="$pids $nxt"; front="$nxt"; done
    kill $pids 2>/dev/null; echo "MEMGUARD KILLED pid=$P avail_kb=$a disk_kb=$d after $((SECONDS-t0))s"; wait $P; exit 137; fi
  sleep 1
done
wait $P; rc=$?; echo "MEMGUARD done rc=$rc min_avail_kb=$low wall=$((SECONDS-t0))s"; exit $rc
