# Erdős #620: f₃,₄(18) = 8, checked (11 December 2026)

Josh Feingold's submission y24ugu claims f₃,₄(18) = 8: every K4-free graph on 18 vertices has a triangle-free induced subgraph on 8 vertices, and some K4-free 18-vertex graph has none on 9. OEIS A403071 stops at n = 17.

## Upper side: his graph G18* (`scripts/f34.py`, `logs/f34.log`)
G18* is 8-regular with 72 edges, has no K4, and its largest triangle-free induced set has 8 vertices: a bitmask depth-first search and a separate SAT encoding (UNSAT at 9, SAT at 8) agree. The 21-vertex circulant Circ21(±1, ±2, ±4, ±7, ±9) has no K4 and largest triangle-free set 10, so f₃,₄(21) ≤ 10. Controls in `logs/f34_controls.log` (K3,3,3 gives 6; Paley(17) gives 8; an added edge creating a K4 is caught; destroying the triangles inside a 9-set is caught).

## Lower side: f₃,₄(15) ≥ 8, by SAT with a checked proof (`scripts/mgen.py`, `i620/`)
`mgen.py N k sb` writes a CNF for "a K4-free graph on N vertices in which every k vertices span a triangle", with the consecutive-row lex-leader symmetry breaking of Codish, Miller, Prosser and Stuckey (sound: every graph has an isomorphic copy satisfying it). Unsatisfiable means every K4-free graph on N vertices has a triangle-free induced set of size k.
- N = 15, k = 8: UNSATISFIABLE (cadical); drat-trim verifies the DRAT proof (`i620/dt15.log`: s VERIFIED, 980,514 core lemmas, 0 RAT). CNF sha256 938a9b1a5db20a26…, regenerable with `python3 scripts/mgen.py 15 8 sb`.
- Positive controls: N = 12, k = 7 and N = 14, k = 8 are SATISFIABLE (OEIS a(12) = 6, a(14) = 7); the N = 14 model decodes to a 49-edge K4-free graph whose largest triangle-free induced set has 7 vertices (`i620/cad14.log`). N = 13, k = 7 is UNSAT (a(13) = 7).

So f₃,₄(15) ≥ 8; deleting vertices gives f₃,₄(18) ≥ f₃,₄(15) ≥ 8, and G18* gives f₃,₄(18) ≤ 8. **f₃,₄(18) = 8.**

Not checked: the "(14,7) gluing" claims (162 graphs; 486 and 1,134 UNSAT pairs), which came without data.
