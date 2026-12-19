#!/bin/bash
cd ~/MathDyad/subs-1218/F_new/e690
export PATH=$HOME/.elan/bin:$PATH
until grep -q BUILD_DONE ~/MathDyad/subs-1218/F_new/build690.log; do sleep 60; done
grep -E "error:|Build completed" ~/MathDyad/subs-1218/F_new/build690.log | head
B=~/MathDyad/subs-1218/F_new/bridge690
for f in Bridge690 Tamper690; do echo "== $f"; lake env lean $B/$f.lean 2>&1 | grep -v "^warning" | head -30; echo "rc=${PIPESTATUS[0]}"; done
echo "== repo test"; lake env lean test/lean/UnconditionalClassification.lean 2>&1 | grep -E "axioms|error" | head; 
echo "== trust grep"; grep -rnE "sorry|^\s*axiom |native_decide|implemented_by|@\[extern|unsafe|skipKernelTC|ofReduceBool|trustCompiler" --include=*.lean PrimeFactorUnimodality PrimeNumberTheoremAnd VendorPrimeNumberTheoremAnd Solution.lean | grep -v "^\S*:\s*--" | head -15
echo POST690_DONE
