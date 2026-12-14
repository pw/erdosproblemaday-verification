# Erdős #620: f_{3,4}(19) = 9 (so M(8) = 18) and f_{3,4}(21) ≤ 10, checked (14 December 2026)

Submission hxxvay (Josh Feingold), https://erdosproblemaday.com/submission/hxxvay . Extends our 11 December check of
f_{3,4}(18) = 8 (bundle `620/feingold-f34-18-checked`, submission y24ugu).

**Claim.** f_{3,4}(n) is the least possible size of the largest triangle-free induced subgraph of a K4-free graph on n
vertices. f_{3,4}(19) = 9, so 18 is the largest n with f_{3,4}(n) ≤ 8; a 21-vertex circulant gives f_{3,4}(21) ≤ 10.

**What we checked.**
- The case split: a vertex of minimum degree δ has 4 ≤ δ ≤ 8; the lower bound needs f_{3,4}(15) ≥ 8, which we certified
  with a DRAT proof on the author's encoding and on one of our own (`scripts/myenc.py`). Its neighbourhood is one of 576
  triangle-free graphs on 4–8 vertices; we compared that list with nauty's geng (`scripts/audit*.py`, `scripts/hcheck.py`).
- The symmetry breaking agrees with an unbroken encoding on 154 small cases (`scripts/sbcheck.py`).
- All 576 formulas solved with CaDiCaL 1.7.3, each with a DRAT proof checked by drat-trim: 576/576 UNSAT,
  "s VERIFIED" (`logs/run_*.jsonl`, drivers `scripts/driver*.py`; about 7,150 s solving). One extra record (rc-15) is an
  earlier aborted duplicate of a case solved and verified in another run.
- Checker controls (`controls/`): a real proof verifies; the same proof cut in half and the full proof against a
  satisfiable formula are both rejected.
- The circulant on 21 vertices checks (`scripts/witness.py`).

**Not included.** The DRAT proofs themselves (hundreds of MB; regenerate with the drivers). Our run used the author's
generator script, so the formulas are his; the encoding and case-split checks above are ours.

**Context.** Finite values only. The growth rate of f_{3,4} was settled separately by Morris, Sahasrabudhe and Verstraëte
(arXiv:2607.16118).
