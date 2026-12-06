#!/bin/bash
# Runs each ratio's lattice python (untrusted repo code) with python -I via runpy, cwd = repo verification dir.
P=$HOME/MathDyad/subs-1206/P677
V=$P/dl/repo/src/verification
cd "$V"
for r in two three_halves four six twelve; do
  log=$P/logs/lattice-$r-python.log
  start=$(date +%s.%N)
  nice -n 19 bash -c "ulimit -v 8000000; exec timeout 3000 $P/venv/bin/python -I -c '
import sys, runpy
sys.path[:0] = [\"$V/cusp_bounds\", \"$V\"]
sys.argv = [\"cusp_bounds/verify_677_ratio_${r}_lattice.py\", \"--workers\", \"3\", \"--matrix-out\", \"$P/logs/ratio-$r-lattice.gp\"]
runpy.run_path(\"cusp_bounds/verify_677_ratio_${r}_lattice.py\", run_name=\"__main__\")
'" > "$log" 2>&1
  ec=$?
  end=$(date +%s.%N)
  echo "EXIT=$ec WALL=$(echo "$end - $start" | bc) s" >> "$log"
done
echo ALLDONE > $P/logs/lattice-py.done
