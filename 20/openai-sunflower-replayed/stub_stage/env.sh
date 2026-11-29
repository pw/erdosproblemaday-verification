export PATH=/home/exedev/.elan/toolchains/leanprover--lean4---v4.34.1/bin:/usr/local/bin:/usr/bin:/bin
ML=/tmp/erdos0300/lean/mathlib4
LP=/tmp/e1125/sunflower/stub/out:$ML/.lake/build/lib/lean
for p in $ML/.lake/packages/*; do LP=$LP:$p/.lake/build/lib/lean; done
export LEAN_PATH=$LP
