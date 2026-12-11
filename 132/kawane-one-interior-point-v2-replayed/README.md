# Erdős #132: Kawane's one-interior-point theorem, version 2, enumerations replayed (11 December 2026)

Submission n54cck (Reid Ryo Kawane, Zenodo 24995129) is version 2 of 6er2pp. It proves that a set of n ≥ 5 points with exactly one point off its convex hull has two distances that each occur at most n times. On 8 December two cases were open to us: n = 7 rested on a forum computation and n = 8 on an unreleased SAT run. Version 2 replaces both with ordinal enumerations (colour the vertex pairs of a convex polygon by distance rank).

## Our replay
- `scripts/ordenum.c`: our own enumerator. It prunes with one rule only, the quadrilateral inequality in ordinal form (in a convex quadrilateral the two diagonals together are longer than either pair of opposite sides), and flags the collinear-on-a-bisector condition at each leaf (it never fired).
- Hexagons with 3 distances: 62 colourings in 12 dihedral orbits, his counts exactly. The Fishburn profile filter with µ(Δ) ≤ 5 leaves exactly his three orbits (`out/ord_6_3.txt`, `out/post132.log`).
- Heptagons with 4 distances and a unique diameter, one run per diameter gap: 0, 0 and 5 colourings, his counts exactly, and the same five colourings up to reflection; the Fishburn filter leaves his single survivor (`out/ord_7_4_g*.txt`).
- Controls: 4,000 random convex 6-, 7- and 8-gons never violate our rule; the enumerator reproduces Altman's results (`out/ord_5_2.txt`, `out/ord_6_2.txt`, `out/ord_7_3.txt`); two hand-made illegal hexagon colourings are rejected.
- `scripts/real132.py`: numerical realizability, evidence only. The two cyclic orbits are realized; a third hexagon orbit with µ(Δ) = 6 is realized and correctly excluded by his µ(Δ) ≤ 5 filter; none of the five heptagon colourings is realized (`out/real_*.log`).
- The witness file (9 sharp examples) and Remark 1 checked (`out/real_wit.log`, `out/real_rem1.log`).

Verdict: VERIFIED as partial progress (Theorems 1–3, Lemma 2), given the classical results of Altman and Fishburn as quoted in Clemen–Dumitrescu–Liu. Proposition 1 and the archive's stress tests were not checked. The ordinal method follows W. Jones's Lean formalization of the convex case (g8r-b8/erdos132-lean). #132 remains open.
