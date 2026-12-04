#!/bin/bash
# keep at most 3 'arrow' processes running; SIGSTOP the rest, SIGCONT as slots free up
while true; do
  pids=$(pgrep -x arrow)
  [ -z "$pids" ] && { sleep 20; pgrep -x arrow >/dev/null || exit 0; continue; }
  run=0; stopped=""
  for p in $pids; do
    st=$(ps -o stat= -p $p | cut -c1); 
    if [ "$st" = "T" ]; then stopped="$stopped $p"; else run=$((run+1)); fi
  done
  if [ $run -gt 3 ]; then
    extra=$((run-3))
    for p in $pids; do [ $extra -le 0 ] && break; st=$(ps -o stat= -p $p | cut -c1); [ "$st" != "T" ] && { kill -STOP $p; extra=$((extra-1)); }; done
  elif [ $run -lt 3 ]; then
    need=$((3-run)); for p in $stopped; do [ $need -le 0 ] && break; kill -CONT $p; need=$((need-1)); done
  fi
  sleep 3
done
