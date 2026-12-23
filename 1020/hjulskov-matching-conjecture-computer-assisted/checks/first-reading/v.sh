#!/bin/bash
# compile their arithmetic modules as compiled.sh does, then run CheckSigns on all 30 groups, 4 at a time
S=/home/exedev/MathDyad/subs-1222/S39; cd $S; export PATH=$HOME/.elan/bin:$PATH
T=$HOME/.elan/toolchains/leanprover--lean4---v4.34.1/bin; export LEAN_PATH=$(cat leanpath.txt)
ulimit -S -s 65520 2>/dev/null
mkdir -p so/Erdos1020General vlog; obj=()
for n in SymbolOrder SymbolSparse SymbolData SymbolTurn SymbolRoute SymbolBundle DyadCore DyadOps DyadChain DyadGram DyadSign DyadMake DyadSeries DyadSpot DyadBinary; do
  LEAN_PATH="$S/so:$LEAN_PATH" $T/lean -j1 -M12000 -s131072 -R repo/src -o so/Erdos1020General/$n.olean -c so/$n.c repo/src/Erdos1020General/$n.lean || exit 1
  $T/leanc -c -O3 -DLEAN_EXPORTING -fPIC -o so/$n.o so/$n.c || exit 1; obj+=(so/$n.o)
done
$T/leanc -shared -o so/arithmetic.so "${obj[@]}" || exit 1
for a in four grid x y corner; do for z in low middle far small medium large; do echo $a-$z; done; done |
  xargs -P 6 -I{} sh -c "$T/lean -j1 -M12000 -s131072 --plugin=$S/so/arithmetic.so=initialize_Erdos1020General_DyadBinary --run $S/repo/notes/chord/readback/CheckSigns.lean $S/data {} > vlog/{}.out 2> vlog/{}.err; echo {} rc=\$?"
echo VERIFY-DONE
