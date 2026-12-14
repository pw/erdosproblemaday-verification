#!/bin/bash
# replace deterministic worker $1 (pgid $2) with random-order worker r$1 once its current d4 case ($3) is logged
cd /home/exedev/MathDyad/subs-1214/C
until grep -q "\"d\": 4, \"h\": $3," logs/run_w$1.jsonl 2>/dev/null; do sleep 15; done
kill -- -$2; sleep 2; rm -f proofs/*.drat.tmp
setsid nohup nice -n 19 bash -c "ulimit -v 8000000; exec python3 -I scripts/driver2.py $1 3" > logs/driver_r$1.out 2>&1 < /dev/null &
echo "swapped w$1 -> r$1 at $(date)" >> logs/swap.log
