#!/bin/bash
# rsscap.sh LIMIT_KB TIMEOUT_S cmd... : run cmd, kill it (by PID) if its RSS exceeds LIMIT_KB or it outlives TIMEOUT_S.
LIM=$1; TO=$2; shift 2
"$@" & P=$!
peak=0; t0=$SECONDS
while kill -0 $P 2>/dev/null; do
  # sum RSS over P and all its descendants (P is /usr/bin/time; lean is its child) — 2026-11-27 fix: the old line read only P
  pids="$P"; front="$P"; while [ -n "$front" ]; do nxt=$(for q in $front; do pgrep -P $q; done); pids="$pids $nxt"; front="$nxt"; done
  r=0; for q in $pids; do v=$(awk '/VmRSS/{print $2}' /proc/$q/status 2>/dev/null); r=$((r+${v:-0})); done
  [ "$r" -gt "$peak" ] && peak=$r
  if [ "$r" -gt "$LIM" ]; then kill $pids 2>/dev/null; echo "RSSCAP KILLED pid=$P rss_kb=$r after $((SECONDS-t0))s"; wait $P; exit 137; fi
  if [ $((SECONDS-t0)) -gt "$TO" ]; then kill $pids 2>/dev/null; echo "RSSCAP TIMEOUT pid=$P after $TO s peak_kb=$peak"; wait $P; exit 124; fi
  sleep 0.5
done
wait $P; rc=$?; echo "RSSCAP done rc=$rc peak_kb=$peak wall=$((SECONDS-t0))s"; exit $rc
