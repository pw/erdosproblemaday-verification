#!/bin/bash
cd /tmp/e1203/n203/binomial-hybrids
for f in Period19 OrderCap10000; do
  s=$(date +%s); /usr/bin/time -v ~/.elan/toolchains/leanprover--lean4---v4.19.0/bin/lean $f.lean > ../$f.out 2> ../$f.time; echo "$f exit=$? secs=$(( $(date +%s)-s ))" >> ../steps.txt
done
