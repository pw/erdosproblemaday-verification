#!/bin/bash
export PATH=$HOME/.elan/bin:$PATH
cd /home/exedev/MathDyad/subs-1224/T3/erdos-617-proof/Lean
echo "CHAIN start $(date -u)"
/home/exedev/MathDyad/subs-1224/tools/leanslot_big.sh 10800 bash -c '/usr/bin/time -v lake build Erdos617 2>&1; echo "BUILD_RC=${PIPESTATUS[0]}"' > /home/exedev/MathDyad/subs-1224/T3/build.log 2>&1
echo "BUILD lane exit $? $(date -u)"; grep -E "BUILD_RC|LEANBIG|error" /home/exedev/MathDyad/subs-1224/T3/build.log | head
if grep -q "BUILD_RC=0" /home/exedev/MathDyad/subs-1224/T3/build.log; then
  /home/exedev/MathDyad/subs-1224/tools/leanslot_big.sh 10800 /home/exedev/MathDyad/subs-1224/T3/postbuild.sh > /home/exedev/MathDyad/subs-1224/T3/postbuild.log 2>&1
  echo "POST lane exit $? $(date -u)"
fi
echo "CHAIN end $(date -u)"
