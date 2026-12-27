#!/bin/bash
# Reproduce the erdosproblemaday.com checks of Juan Beltran's f(6) proof (Erdős #256, submission 8vpvr9).
# Needs: git, gcc (we used gcc 13.3.0, glibc 2.39, x86-64, no -ffast-math), python3 with sympy 1.14, mpmath 1.3, numpy.
# Wall time on one core: about 5 to 12 minutes per pass of tree2.c (8 passes per radius); the Python steps take minutes.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
W=${W:-$HERE/work}; mkdir -p "$W/runs"; cd "$W"
[ -d repo ] || git clone -q https://github.com/Mandrilsquad1441/erdos-resultados repo
git -C repo checkout -q 96b67bcf45d64e8f99edcc919e528fb7449af4bc
S=repo/erdos256
sha256sum $S/codigo/tree2.c $S/codigo/g2check.py $S/codigo/sturm_bound.py $S/codigo/refine_max.py
cc -O3 -DMAXN=6 -o tree2_6 $S/codigo/tree2.c -lm                       # the repository's own compile line
patch -o tree2_inst.c $S/codigo/tree2.c < "$HERE/tree2_inst.diff"     # counters only, no decision changed
cc -O3 -DMAXN=6 -o tree2_inst_6 tree2_inst.c -lm
# validation at n = 5 (f(5)^2 = 63.2245...): 0 bad lines just below, only (1,3,4,5,7) just above
./tree2_6 5 6322 100 9 runs/val5_below_bad.txt 2> runs/val5_below.log
./tree2_6 5 6323 100 9 runs/val5_above_bad.txt 2> runs/val5_above.log
# Theorem 1 (method A, r = 57.515) and Theorem 2 (r = 57.75): 8 hash passes each, as in the repository
for P in 0 1 2 3 4 5 6 7; do
  NPASS=8 PASS=$P KCAP3=2097152 ./tree2_6 6 57515 1000 12 runs/A_bad_p$P.txt 2> runs/A_p$P.log
  NPASS=8 PASS=$P KCAP3=2097152 ./tree2_6 6 5775 100 12 runs/C_bad_p$P.txt 2> runs/C_p$P.log
  NPASS=8 PASS=$P KCAP3=2097152 ./tree2_inst_6 6 57515 1000 12 runs/IA_bad_p$P.txt 2> runs/IA_p$P.log
  # optional (not run by us on 27 December): the patched copy at r = 57.75
  # NPASS=8 PASS=$P KCAP3=2097152 ./tree2_inst_6 6 5775 100 12 runs/IC_bad_p$P.txt 2> runs/IC_p$P.log
done
# byte-for-byte comparison with the published bad-line files
for T in A C; do for P in 0 1 2 3 4 5 6 7; do cmp runs/${T}_bad_p$P.txt $S/datos/${T}_bad_p$P.txt && echo "$T p$P identical"; done; done
for T in IA; do for P in 0 1 2 3 4 5 6 7; do cmp runs/${T}_bad_p$P.txt runs/${T#I}_bad_p$P.txt && echo "$T p$P identical to uninstrumented"; done; done
python3 "$HERE/summarise_runs.py" runs $S/datos > summary.txt
# the G2 torus (method B's leftover), at both radii, and our independent route to its moments
python3 $S/codigo/g2check.py 57515 1000 > g2check_r57515.txt
python3 $S/codigo/g2check.py 5775 100 > g2check_r5775.txt
python3 "$HERE/g2_moments_quadrature.py" > g2_moments_quadrature.log
# Lemma 6: the submitter's exact enclosures, then ours (sympy root counting, 60-digit maximisation, controls)
{ echo "### refine_max a*"; python3 $S/codigo/refine_max.py 1,4,5,9,13,14 45/100 47/100 30
  echo "### refine_max b"; python3 $S/codigo/refine_max.py 3,7,10,13,16,23 7650/10000 7670/10000 20
  echo "### sturm_bound a*, hi = 57.514369024"; python3 $S/codigo/sturm_bound.py 1,4,5,9,13,14 57.514369024 45/100
  echo "### control: hi = 57.514369023 (below the max) must FAIL"; python3 $S/codigo/sturm_bound.py 1,4,5,9,13,14 57.514369023 45/100
  echo "### f(5): (1,3,4,5,7), hi = 63.22456468"; python3 $S/codigo/sturm_bound.py 1,3,4,5,7 63.22456468 0; } > cotas_rerun.txt 2>&1
python3 "$HERE/lemma6_indep.py" > lemma6_indep.log
