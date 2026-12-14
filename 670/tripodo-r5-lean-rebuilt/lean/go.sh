set -x
export PATH=$HOME/.elan/bin:/home/exedev/.local/share/fnm/aliases/default/bin:$PATH
export ELAN_TOOLCHAIN=leanprover/lean4:v4.31.0-rc1
elan toolchain install leanprover/lean4:v4.31.0-rc1 || true
lean --version
M=/home/exedev/MathDyad/subs-1214/T/lean/670/mathlib4
if [ ! -d $M/.git ]; then git init -q $M; git -C $M remote add origin https://github.com/leanprover-community/mathlib4.git; fi
git -C $M fetch -q --depth 1 origin 0ed37c9258f123a2c76a2175596f75c2bd50f941; git -C $M checkout -q --detach FETCH_HEAD
cmp $M/lake-manifest.json src/MATHLIB-PINNED-MANIFEST.json && echo MANIFEST_OK
mapfile -t imps < src/MATHLIB-IMPORTS.txt
(cd $M && lake exe cache get "${imps[@]}")
(cd src && sha256sum -c SOURCE-SHA256SUMS.txt | tail -3)
bash run_verify.sh $M
echo GO_DONE
