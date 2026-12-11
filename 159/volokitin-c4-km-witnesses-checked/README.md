# Erdős #159: Eugene Volokitin's four C4-free graphs, checked (11 December 2026)

Submission ceahpk (Eugene Volokitin, repository jeckside/ramsey-c4-kn-records, tag v1.0.0 = 9fa67f1) gives four graphs with no 4-cycle and small independence number, claiming R(C4,K12) ≥ 44, R(C4,K14) ≥ 53, R(C4,K16) ≥ 64 and R(C4,K17) ≥ 67.

## Checks
- `scripts/g6.py`, `scripts/drive.py`: our own graph6 decoder and encoder. The four `.g6` files (in `witnesses/`, from his release) decode to his 0/1 matrices and re-encode byte-identically. `circulant_specs.json` rebuilds G52 and G63 with identical labelling.
- `scripts/mis.c` (`logs/mis_*.log`): C4-freeness (every pair of vertices has at most one common neighbour, bitsets) and the exact independence number by maximum clique in the complement.
- `scripts/sat.py` (`logs/sat.log`): a second exact method. Independent set of size ≥ k as a CNF (edge clauses plus a sequential counter) in cadical: UNSAT at m and SAT at m − 1 for all four, the SAT model decoded and checked.
- `scripts/controls.py` (`logs/controls.log`): Petersen, C63, 21 disjoint triangles, the Lange–Livinsky–Radziszowski 35-vertex graph, and Erdős–Rényi polarity graphs ER4 and ER5 against networkx; plus negative controls on each witness (one added edge that closes a 4-cycle is caught; removing edges from a maximum independent set raises α and the SAT check turns SAT).
- `scripts/er.py`, `scripts/iso.py` (`logs/er.log`, `logs/iso63.log`): G63 is isomorphic to the polarity graph ER8 with the closed neighbourhood of the nucleus removed (the nucleus and the nine absolute points).
- `scripts/g66.py` (`logs/g66.log`): G66 is not G63 plus a triangle, but G63 plus a disjoint triangle is also C4-free with α = 16, so the m = 17 bound follows from G63.

| graph | n | edges | max common nbrs | α | bound |
|---|---|---|---|---|---|
| G43 | 43 | 141 | 1 | 11 | R(C4,K12) ≥ 44 |
| G52 | 52 | 182 | 1 | 13 | R(C4,K14) ≥ 53 |
| G63 | 63 | 252 | 1 | 15 | R(C4,K16) ≥ 64 |
| G66 | 66 | 262 | 1 | 16 | R(C4,K17) ≥ 67 |

## Prior work
A graph isomorphic to G43 is in Noam Marom's repository github.com/NoamMarom1/ramsey-lower-bounds, file `witnesses/R_C4K12_K43_graph.txt`, commit 81e0d99, 3 December 2026; we checked the isomorphism. So R(C4,K12) ≥ 44 is Marom's. Radziszowski's survey (revision #18) tabulates R(C4,K_m) only up to m = 12.

Verdict: PARTIAL. All four graphs are correct. New, as far as we found: R(C4,K14) ≥ 53 (G52) and the first statement of R(C4,K16) ≥ 64 (G63, a classical graph). m = 12 is prior work; m = 17 follows from G63.
