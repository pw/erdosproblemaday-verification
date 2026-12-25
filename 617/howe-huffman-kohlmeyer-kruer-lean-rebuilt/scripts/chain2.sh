#!/bin/bash
# follow-on: resume the build if the first lane job timed out, then run postbuild once
export PATH=$HOME/.elan/bin:$PATH
T=/home/exedev/MathDyad/subs-1224/T3
cd $T/erdos-617-proof/Lean
echo "CHAIN2 start $(date -u); waiting for chain PID 2731734"
while kill -0 2731734 2>/dev/null; do sleep 60; done
if [ -s $T/postbuild.log ]; then echo "CHAIN2: chain already ran postbuild; nothing to do $(date -u)"; exit 0; fi
for i in 2 3 4; do
  if grep -q "BUILD_RC=0" $T/build*.log 2>/dev/null; then break; fi
  echo "CHAIN2 resume attempt $i $(date -u)"
  /home/exedev/MathDyad/subs-1224/tools/leanslot_big.sh 10800 bash -c '/usr/bin/time -v lake build Erdos617 2>&1; echo "BUILD_RC=${PIPESTATUS[0]}"' > $T/build$i.log 2>&1
  grep -E "BUILD_RC|LEANBIG" $T/build$i.log
done
if grep -q "BUILD_RC=0" $T/build*.log; then
  /home/exedev/MathDyad/subs-1224/tools/leanslot_big.sh 10800 $T/postbuild.sh > $T/postbuild.log 2>&1
  echo "CHAIN2 POST lane exit $? $(date -u)"
fi
echo "CHAIN2 end $(date -u)"
