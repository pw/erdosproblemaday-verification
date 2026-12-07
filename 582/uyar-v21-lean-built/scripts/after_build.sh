#!/bin/bash
# Seat U: after the Folkman lake build, run the audit, our statement file, the tamper controls, then leanchecker.
export PATH=$HOME/.elan/bin:$PATH LEAN_NUM_THREADS=3
LOG=~/MathDyad/subs-1207/U/logs; S=~/MathDyad/subs-1207/U/scripts; G=/home/exedev/MathDyad/subs-1201/e424/memguard.sh
cd ~/MathDyad/subs-1207/U/repos/edge-folkman-652/lean
until grep -qE "MEMGUARD|Build completed|error:" $LOG/lake_build_582.log; do sleep 20; done
grep -q "Build completed" $LOG/lake_build_582.log || { echo "BUILD FAILED" > $LOG/after_build.status; exit 1; }
for f in Verify.lean $S/check582.lean $S/group_good.lean $S/group_bad.lean; do
  b=$(basename $f .lean); s=$SECONDS
  nice -n 19 $G 6000000 3600 lake env lean $f > $LOG/run_$b.log 2>&1; echo "rc=$? secs=$((SECONDS-s))" >> $LOG/run_$b.log
done
s=$SECONDS
nice -n 19 $G 6000000 10800 lake env leanchecker Folkman Verify > $LOG/leanchecker.log 2>&1; echo "rc=$? secs=$((SECONDS-s))" >> $LOG/leanchecker.log
# leanchecker control: a module that does not exist must fail
lake env leanchecker Folkman.NoSuchModule > $LOG/leanchecker_ctl.log 2>&1; echo "rc=$?" >> $LOG/leanchecker_ctl.log
du -sh .lake > $LOG/lake_size.txt
echo DONE > $LOG/after_build.status
