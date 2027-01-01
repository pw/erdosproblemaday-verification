#!/bin/bash
# chunk.sh P R K : run chunk R (0 <= R < K) of the p-point catalogue with the FROZEN program (ex.py, prop.py, stage.py unchanged).
# The chunk is the class indices i >= BASE(P) with i = BASE(P) + R (mod K); BASE(14) = 410937 (indices below are already done by us),
# BASE(P) = 0 for P = 15..21. Output: chunk_P_R_K.log (stage.py's own lines, untouched) and chunk_P_R_K.head (hashes).
set -euo pipefail
P=$1; R=$2; K=$3
cd "$(dirname "$0")"
sha256sum -c hashes_frozen.txt --ignore-missing --quiet     # refuse to run a changed program
mkdir -p cat
[ -s cat/p$P.g6 ] || nauty-genbg -c -Z1 -d1:3 -D10:3 $P 10 30:30 > cat/p$P.g6 2> cat/p$P.err
grep " cat/p$P.g6\$" CATALOGUE.sha256 | sha256sum -c --quiet  # refuse a catalogue that differs from ours
BASE=0; [ "$P" = 14 ] && BASE=410937
OUT=chunk_${P}_${R}_${K}
python3 stage.py cat/p$P.g6 $((BASE + R)) $K sat > $OUT.log      # NOT python3 -I: stage.py imports ex/prop from its own folder
{ echo "chunk P=$P R=$R K=$K base=$BASE"
  sha256sum ex.py prop.py stage.py cat/p$P.g6
  echo "lines $(wc -l < $OUT.log)"
  echo "verdicts_sha256 $(sed -E 's/ [0-9]+\.[0-9]{3}( |$)/\1/' $OUT.log | sha256sum | cut -d' ' -f1)"
  echo "not_excluded $(awk '$3!="EXCL1" && $3!="EXCL2" && $3!="EXCL"' $OUT.log | wc -l)"
  python3 -c "import pysat,sys; print('pysat', pysat.__version__, 'python', sys.version.split()[0])"
  nauty-genbg --version 2>&1 | head -1 || true; } > $OUT.head
cat $OUT.head
