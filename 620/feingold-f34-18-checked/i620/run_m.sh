#!/bin/bash
cd ~/MathDyad/subs-1211/R159/i620
one(){ python3 ../scripts/mgen.py $1 $2 $3 > m_$1_$2_$3.cnf; /usr/bin/time -f "%e s" bash -c "ulimit -v 8000000; exec timeout $4 nice -n 19 cadical -q m_$1_$2_$3.cnf" 2>&1 | grep -E "^s |s$" | tr '\n' ' ' | sed "s/^/N=$1 k=$2 $3: /" >> m.log; echo >> m.log; rm -f m_$1_$2_$3.cnf; }
one 12 7 sb 300 & one 13 7 nosb 1500 & one 13 7 sb 1500 & wait
one 14 8 sb 1500 & one 15 8 sb 2400 & wait
echo DONE >> m.log
