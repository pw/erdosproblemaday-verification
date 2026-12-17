#!/bin/bash
cd /home/exedev/MathDyad/subs-1217/F/run/Erdos592/work/blocks310
nice -n 19 bash -c 'ulimit -v 8000000; exec timeout 3600 python3 -I /home/exedev/MathDyad/subs-1217/F/scripts/ports_seatF.py' || exit 1
exec /home/exedev/MathDyad/subs-1217/F/scripts/phaseC.sh
