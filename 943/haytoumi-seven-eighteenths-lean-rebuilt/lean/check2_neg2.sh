#!/bin/bash
# run inside a copy of the submitter's repository (commit 29f6743), after `lake exe cache get && lake build`,
# with Check2.lean and Neg2.lean copied into the repository root.
export PATH=$HOME/.elan/bin:$PATH
lake env lean Check2.lean > ../check2.log 2>&1; echo "CHECK2 rc=$?" >> ../check2.log
lake env lean Neg2.lean   > ../neg2.log   2>&1; echo "NEG2 rc=$?"   >> ../neg2.log
