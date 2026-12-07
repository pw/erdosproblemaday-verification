#!/bin/bash
# erdos 2026-12-06: as-is replay of bmr3/Erdos580Public @77e1c78 (Lean 4.28.0, Mathlib v4.28.0)
cd /tmp/e1206/b580
export LEAN_NUM_THREADS=6
date -u +"start %FT%TZ"
nice -n 19 /home/exedev/MathDyad/subs-1201/e424/memguard.sh 12000000 14400 bash scripts/reproduce.sh
rc=$?
date -u +"end %FT%TZ rc=$rc"
df -h / | tail -1
