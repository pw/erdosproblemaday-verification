#!/bin/bash
# erdos main seat 12-07: if seat U's first #582 build is cut off (memguard 3 h cap), resume it and run the same checks.
export PATH=$HOME/.elan/bin:$PATH LEAN_NUM_THREADS=4
LOG=~/MathDyad/subs-1207/U/logs; S=~/MathDyad/subs-1207/U/scripts; G=/home/exedev/MathDyad/subs-1201/e424/memguard.sh
while kill -0 177009 2>/dev/null; do sleep 30; done
grep -q DONE $LOG/after_build.status 2>/dev/null && { echo "first driver finished; nothing to do" > $LOG/after_build2.status; exit 0; }
cd ~/MathDyad/subs-1207/U/repos/edge-folkman-652/lean
echo "resuming build $(date -u +%FT%TZ)" > $LOG/after_build2.status
nice -n 19 $G 8000000 21600 lake build > $LOG/lake_build_582b.log 2>&1; echo "rc=$?" >> $LOG/lake_build_582b.log
grep -q "Build completed" $LOG/lake_build_582b.log || { echo "BUILD FAILED AGAIN $(date -u +%FT%TZ)" >> $LOG/after_build2.status; exit 1; }
for f in Verify.lean $S/check582.lean $S/group_good.lean $S/group_bad.lean; do
  b=$(basename $f .lean); s=$SECONDS
  nice -n 19 $G 6000000 3600 lake env lean $f > $LOG/run_$b.log 2>&1; echo "rc=$? secs=$((SECONDS-s))" >> $LOG/run_$b.log
done
s=$SECONDS
nice -n 19 $G 6000000 10800 lake env leanchecker Folkman Verify > $LOG/leanchecker.log 2>&1; echo "rc=$? secs=$((SECONDS-s))" >> $LOG/leanchecker.log
lake env leanchecker Folkman.NoSuchModule > $LOG/leanchecker_ctl.log 2>&1; echo "rc=$?" >> $LOG/leanchecker_ctl.log
du -sh .lake > $LOG/lake_size.txt
echo "DONE $(date -u +%FT%TZ)" >> $LOG/after_build2.status
