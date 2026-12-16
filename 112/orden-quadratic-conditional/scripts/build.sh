#!/bin/bash
export PATH=$HOME/.elan/bin:$PATH
T=/home/exedev/MathDyad/subs-1216/tools/leanslot.sh
cd /home/exedev/MathDyad/subs-1216/A/lean/repo
echo "== install"; $T 1800 elan toolchain install leanprover/lean4:v4.35.0
echo "== cache"; $T 1800 lake exe cache get
echo "== build"; $T 3000 lake build Erdos112Quadratic
echo "== axioms"; $T 900 lake env lean AxiomsQuadratic.lean
echo "== DONE"
