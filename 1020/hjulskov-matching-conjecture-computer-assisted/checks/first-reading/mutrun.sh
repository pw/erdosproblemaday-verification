#!/bin/bash
cd /home/exedev/MathDyad/subs-1222/S39; export LEAN_PATH=$(cat leanpath.txt); S=$PWD
T=$HOME/.elan/toolchains/leanprover--lean4---v4.34.1/bin
run(){ $T/lean -j1 -M12000 -s131072 --plugin=$S/so/arithmetic.so=initialize_Erdos1020General_DyadBinary --run $S/repo/notes/chord/readback/CheckSigns.lean "$@"; }
run $S/mutdata y-small --list > mut_list.txt
f=$(head -1 mut_list.txt | awk '{print $2}'); echo "mutating $f"
python3 -I -c 'import sys; p=sys.argv[1]; b=bytearray(open(p,"rb").read()); n=len(b); b[1:]=bytes(n-1); open(p,"wb").write(b); print("zeroed",n-1,"of",n,"bytes")' mutdata/$f
run $S/mutdata y-small; echo "rc=$?"
