# Referee report (#620 part)

## ITEM 2: y24ugu, #620, Josh Feingold

### 1. Verdict
**PARTIAL, with the headline VERIFIED.**
- f_{3,4}(18) = 8 holds by our own computation on both sides.
- f_{3,4}(21) ≤ 10 is verified.
- The "(14,7) gluing" results (162 graphs; 486 and 1,134 UNSAT pairs) are unchecked, and no data for them was supplied.

### 2. What I checked and how
**Witnesses** (`scripts/f34.py`, logs `logs/f34.log` and `logs/f34_controls.log`):
- Clique number by networkx `find_cliques`.
- Largest triangle-free induced set by two methods of my own: a bitmask depth-first search, and a SAT encoding (one clause per triangle plus a cardinality counter, solved by cadical).

| Graph | Vertices | Edges | Degrees | ω | Triangles | Largest triangle-free set |
|---|---|---|---|---|---|---|
| G18* | 18 | 72 | 8-regular | 3 | 66 | 8 (SAT: ≥9 UNSAT, ≥8 SAT) |
| Circ21(±1,±2,±4,±7,±9) | 21 | 105 | 10-regular | 3 | 91 | 10 (≥11 UNSAT) |
| Circ21 minus a vertex | 20 | — | — | — | — | 10 |
| G18* plus K1 | 19 | — | — | — | — | 9 |

**Controls:**
- K_{3,3,3}: 6, as expected.
- Paley(17): 8. The upper bound follows from R(3,4) = 9, and an 8-set is attained.
- Negative: adding the missing edge of a K4-minus-an-edge in G18* gives clique number 4.
- Negative: breaking every triangle inside a 9-set gives a set of 10, and SAT at 9.

**Lower side** (`scripts/mgen.py`, `i620/run_m.sh`, `i620/m.log`):
- The CNF says "N vertices, K4-free, and every k-set contains a triangle". UNSAT means f(N) ≥ k.
- It includes sound symmetry breaking in the style of Codish–Miller–Prosser–Stuckey: lex order of consecutive adjacency rows, with the two swapped columns excluded.

| N, k | Result | Time | Meaning | OEIS |
|---|---|---|---|---|
| 12, 7 | SAT | 0.10 s | — | a(12) = 6 |
| 13, 7 | UNSAT | 0.49 s | f(13) ≥ 7 | a(13) = 7 |
| 14, 8 | SAT | 2.41 s | — | a(14) = 7 |
| 15, 8 | **UNSAT** | **115.8 s** | **f(15) ≥ 8** | a(15) = 8 |

- The SAT rows at N = 12 and N = 14 are positive controls for the symmetry breaking.
- With f(15) ≥ 8, monotonicity (deleting a vertex) gives f(18) ≥ 8, and G18* gives f(18) ≤ 8. So **f_{3,4}(18) = 8**.
- Caveats: no DRAT proof was produced or checked. A cross-check at N = 13 without symmetry breaking was stopped by me after about 9 minutes with no verdict.

### 3. Objections
1. **GAP, now closed by us; please supply a source.** He writes: "Monotonicity … and the known value f_{3,4}(17) = 8 give f_{3,4}(18) ≥ 8". The lower side rests on OEIS a(15) = 8, which the entry states with no proof or program. We re-derived it by SAT.
2. **COSMETIC.** "f_{3,4}(20) ≤ f_{3,4}(21) ≤ 10": f(20) ≤ 10 already follows from f(18) = 8 and a(n) ≤ a(n−1) + 1. Only f(21) ≤ 10 improves on the trivial bound of 11.
3. **COSMETIC.** "Immediate Narrowing f(19) ∈ {8, 9}" is immediate from the OEIS formula.
4. **GAP (unverifiable as submitted).** "Exhaustive SAT gluing against all 162 graphs … 486 pairs UNSAT … 1,134 pairs UNSAT": no catalogue, CNFs or code were supplied, and I did not check it. The deduction δ ≥ n − 15 from M(7) = 14 is logically fine.
5. **COSMETIC.** "(and Wolfovitz 2013 / folkloric small-Ramsey–Turán tables) exact values were published through n = 17": the only source we found for the values is the OEIS entry, created 2026-12-02 by Seiichi Manyama. Wolfovitz 2013 is asymptotic.
6. **Unchecked:** the 2,370 Paley(17) extensions, the "asymmetric" claim for G18*, and "neighborhood 408/410".

### 4. World and novelty (2026-12-11)
- **OEIS A403071** (curl with a Mozilla user agent worked, both the b-file and the text format): entry rev. #11, Dec 02 2026. Data runs a(1..17) = 1,2,2,3,4,4,4,5,5,6,6,6,7,7,8,8,8, with keywords "hard,more,new". **a(18) is not in OEIS.**
- **arXiv 2607.16118:** v1 is the only version (API checked). Its abstract proves the asymptotic result f_{s,s+1}(n) = Θ(√(n log n)) and gives no small values. I read the abstract only, not the full text.
- **Not done:** an arXiv or GitHub search by object for small f_{3,4} values, because of budget.
- **Credit:** the value and witnesses are the submitter's. What we add is an independent check of f(15) ≥ 8 (hence f(18) ≥ 8) by our own SAT run, and two-method checks of both witnesses.

### 6. Public review paragraph
The submission finds an 18-vertex graph with no K4 in which every 9 vertices span a triangle. This gives the first new value past the OEIS table A403071: f_{3,4}(18) = 8. We checked the graph with two methods of our own, with controls. The matching lower bound needs f_{3,4}(15) = 8, which the OEIS entry lists without a proof; our own SAT search confirms it. The 21-vertex circulant also checks, giving f_{3,4}(21) ≤ 10. The bound f_{3,4}(20) ≤ 10 already followed from the new value. The claimed exhaustive gluing results against 162 fourteen-vertex graphs were not supplied with data, and we did not check them. Partial: the main value is verified (checked 2026-12-11).
