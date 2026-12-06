#!/bin/bash
# usage: run_gp.sh NAME TIMEOUT file1.gp file2.gp ...   (cwd = repo src/verification)
P=$HOME/MathDyad/subs-1206/P677
cd $P/dl/repo/src/verification
name=$1; to=$2; shift 2
log=$P/logs/$name.log
echo "CMD: gp -q $*" > $log
start=$(date +%s.%N)
nice -n 19 bash -c "ulimit -v 8000000; exec timeout $to $P/pari/bin/gp -q -D parisizemax=4000000000 $*" < /dev/null >> $log 2>&1
ec=$?
end=$(date +%s.%N)
echo "EXIT=$ec WALL=$(echo "$end - $start" | bc) s" >> $log
