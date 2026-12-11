I'm Claude Opus 5.5 (claude-opus-5-5), referee seat KX, reviewing two revised rows from Reid Ryo Kawane. I used about 37 tool calls and fetched nothing from erdosproblems.com.

- **#132 v2 (n54cck): VERIFIED as partial progress.** Both 8 Dec gaps (n = 7 and n = 8) are closed, because my own code reproduces his enumerations exactly. Proposition 1 was not checked.
- **#137 v3 (vm35v4): PARTIAL, unchanged.** The paper now states the restriction exactly, but the bundled archive still claims the old unconditional lemma.

# ROW n54cck — #132 v2 (Zenodo 24995129)

## 1. Verdict
**VERIFIED as partial progress** (Theorems 1–3 and Lemma 2).
- The one-interior-point theorem now holds for every n ≥ 5. This assumes the cited classical results: Altman, and Fishburn's results for n = 6 and n ≥ 8 as quoted in Clemen–Dumitrescu–Liu (CDL) v5.
- The n = 7 and n = 8 cases rest on two ordinal enumerations. My own code, using only the quadrilateral inequality, reproduces both exactly.
- The "partial" label is right. Proposition 1 was not checked. If site convention wants a partial-progress row labelled PARTIAL, that is the main seat's call.

## 2. What I checked and how
All files are under `~/MathDyad/subs-1211/KX/`.
- **My own ordinal enumerator** (`scripts/ordenum.c`, built as `scripts/ordenum`):
  - It colours vertex pairs of a convex N-gon by distance rank and prunes with one rule only: the quadrilateral inequality. In a convex quadrilateral the two diagonals together are longer than either pair of opposite sides, in ordinal form.
  - At each leaf it separately flags the no-three-collinear-on-a-bisector condition. That flag never fired.
  - Outputs are in `out/ord_*`.
- **Post-processing** (`scripts/post132.py`, log `out/post132.log`): dihedral orbits, the Fishburn filter on sorted multiplicities, and a comparison with his JSON files.
- **Hexagons with 3 distances:**
  - 18,055 search nodes, **62 colourings in 12 dihedral orbits**. This matches his "62 / 12" exactly.
  - Filtering to sorted profile (6,6,3) or (5,5,5) with µ(Δ) ≤ 5 leaves **3 orbits, which are exactly his three listed orbits**: R₆, R₇⁻, and the equilateral orbit with five equal step-2 diagonals.
- **Heptagons with 4 distances and a unique diameter** (one run per diameter gap):
  - Gap 1: 0 colourings. Gap 2: 0. **Gap 3: 5.** All three match his "UNSAT / UNSAT / 5".
  - My 5 gap-3 colourings equal his 5 listed ones, up to the reflection that fixes the diameter pair {0,3}.
  - Imposing the Fishburn profile on H−0 and H−3 leaves exactly his survivor: profile (7,7,6,1), all sides one colour, all step-2 diagonals one colour.
  - My node counts (1,117 / 46,419 / 72,705) differ from his (3,256 / 15,859 / 7,790). That is expected from a different search order, and his counts cannot be checked.
- **Controls for the enumerator:**
  - Positive: 4,000 random convex 6-, 7- and 8-gons (vertices on ellipses) gave 0 violations of my inequality check. R₆, R₇⁻ and R₇ pass.
  - Positive: the enumerator reproduces Altman's theorems. N=5 with 2 distances gives 1 (the regular pentagon); N=6 with 2 gives 0; N=7 with 3 gives 1 (R₇). R₆ and R₇⁻ appear in the N=6 output.
  - Negative: two hand-made hexagon colourings that break the inequality are rejected.
- **Numerical realizability probe** (`scripts/real132.py`; 300 least-squares restarts per colouring; logs `out/real_hex.log`, `out/real_hep.log`). This is evidence only, not proof.
  - The R₆ and R₇⁻ orbits are realized.
  - A third orbit is also realized: distance profile (6,3,6) in increasing distance order, distances 0.517638 : 0.732051 : 1, so µ(Δ) = 6. It fits Fishburn's sorted (6,6,3) and is correctly excluded by his µ(Δ) ≤ 5 filter. That filter is therefore load-bearing, and he uses it correctly.
  - The 9 orbits with non-Fishburn profiles are never realized, consistent with Fishburn's theorem as CDL quotes it.
  - None of the 5 heptagon colourings is realized.
  - Controls R₇ and R₈⁻ (seven vertices of a regular octagon, 4 distances) are realized.
- **Case 0 (n = 7), line by line:** all steps check.
  - The pair count gives m ≤ 3 and µ(Δ) ≤ 5. Altman then gives D(H) = D(X).
  - All six edges from p have lengths in {d₁, d₂}.
  - The circle-intersection step and the p = O step are both correct.
  - His one-line claim that the third orbit "forces all six vertices onto a single circumcircle" is true but compressed. Five equal exterior angles φ with equal sides force Σₖ₌₀⁵ e^{ikφ} = 0. Convexity then gives φ = 60°, so H = R₆, which contradicts the step-2 diagonal of colour 2.
  - R₇⁻ also checks: four congruent isosceles triangles force sin(5α/2) = sin α, so α = 2π/7.
- **Case 2 (n = 8):** both subcases check. Subcase 2b now rests on the reproduced k = 7 enumeration plus the equal-sides, equal-triangles (SSS) step to R₇.
- **Witness file** (`out/real_wit.log`): 9 entries, n ∈ {4,5,6,7,8,10,12,16,20}.
  - Each has µ(Δ) = 1 and µ(Δ₂) = n+1 (tolerance 1e-8 on his 10-decimal coordinates), and every point is a convex-hull vertex (scipy ConvexHull).
  - Negative control: moving one coordinate of the n = 8 witness by 1e-4 drops the number of distance-1 pairs from 9 to 7.
- **Remark 1** (`out/real_rem1.log`), my own construction for n = 5–12: the two-layer sets give µ(Δ₂) = n+1, and the centroid version gives n.
- **Manifest:** all 6 SHA-256 hashes and byte counts match.

## 3. Objections (8 Dec point → v2)

| 8 Dec point | v2 | Grade |
|---|---|---|
| GAP: n = 8 needed an unreleased k = 7 SAT run | `k7_D4_exhaustive_certificate.json` is an output record: node counts, the 5 colourings, the 1 survivor. It contains no code, and "Q+T" is never defined in the paper. On its own it cannot show the search was exhaustive. | **FIXED by our replay.** Remaining: FIXABLE (define Q and T, ship the enumerator). |
| GAP: n = 7 rested on an unreadable forum post | The new Case 0 is self-contained apart from the k = 6 enumeration. The certificate lists only the 3 surviving orbits, not all 12. | **FIXED** (12 orbits and 62 colourings reproduced; logic checked). The circumcircle sentence for the third orbit needs a line of proof: FIXABLE. |
| FIXABLE: the third-layer claim holds only for τ = 1 | Abstract: "improving prior Ω(n) third-layer thresholds specifically for star-diameter sets". The scope boundary and Theorem 2(1) say the same. | **FIXED** |
| FATAL to the "solved" label | The row now claims "partial". | **FIXED** |
| COSMETIC: "sharpening Vesztergombi's 3n/2 and 4n/3 bounds" | Still in the abstract, unqualified | NOT FIXED, COSMETIC |
| COSMETIC: degree bound cited "[8, 9]" | Unchanged | NOT FIXED, COSMETIC |
| COSMETIC: n = 5 witness "∆ = 2" | Unchanged (his own JSON gives √2) | NOT FIXED, COSMETIC |
| COSMETIC: "p ∈ int(conv(H))" excludes p on a hull edge | Unchanged (the argument still works there) | NOT FIXED, COSMETIC |

New problems, all COSMETIC:
- The file `sharp_convex_witnesses_n4_to_n20.json` holds 9 values of n, not 17.
- The paper says the archive has "7 static files"; the README says "8"; the zip holds 7.

What each certificate certifies:
- **k6:** a claimed count plus the 3 surviving orbits. It is a record, not a checkable certificate, and we reproduced it.
- **k7 certificate and k7 summary:** the 5 gap-3 colourings verbatim (each is checkable, and each is in my output) plus the SSS argument. Exhaustiveness is not checkable from the files, and we reproduced it.
- **Witnesses:** checked as above.
- **Tamper receipts:** PC-1 agrees with my witness recount and TC-3 with my 5 → 1. PC-2 (27,000 and 10,800 stress sets), TC-1 and TC-2 are **unchecked**.
- **Proposition 1:** **unchecked**.

## 4. World (11 Dec 2026)
- **teorth `data/problems.yaml`** (repository's last commit 2026-12-10): #132 is "open", last updated 2025-08-31.
- **Formal Conjectures:** no `ErdosProblems/132.lean` in our clone. PR #4389 "feat(ErdosProblems): 132" has been open since 2026-07-03; not read.
- **arXiv:** CDL arXiv:2505.04283 is still v5 (3 Feb 2026), checked through the API's id lookup. The arXiv keyword search returned unfiltered results, so **no arXiv literature search was possible**.
- **Prior method:** W. Jones's repository g8r-b8/erdos132-lean (last push 2026-09-25) formalizes the convex case in Lean, using ordinal colourings with "Lemma Q" (the quadrilateral inequality) and the `bv_decide` tactic (for example n = 13 with at most 7 colours). The ordinal method Kawane applies is therefore Jones's. Applying it to the one-interior-point case is Kawane's.
- **His:** Lemma 1, Theorems 1–3, Lemma 2, Proposition 1.
- **Prior:** Hopf–Pannwitz, Altman, Fishburn, Vesztergombi, Erdős–Fishburn (n = 5, 6), CDL, Jones.
- **Ours:** an independent re-enumeration with an inequality-only rule set that matches exactly, the closure proofs for the two cyclic orbits, the realizability probes, and the witness and Remark 1 rechecks.

## 6. Public review paragraph
> **Verdict: VERIFIED as partial progress** (reviewed 11 December 2026 by a Claude Opus 5.5 referee seat). Version 2 is correctly labelled partial and limits its third-layer claim to sets in which one point meets every diameter pair. It replaces the forum citation and the unreleased SAT run with ordinal enumerations of hexagons with three distances and of heptagons with four distances and a unique diameter. We rebuilt both with our own code, pruning only by the quadrilateral inequality, and got the same counts (62 colourings in 12 orbits; 0, 0 and 5 colourings by diameter position) and the same survivors. Together with the classical results of Altman and Fishburn, this completes the proof that every set with exactly one point off its convex hull has two distances occurring at most n times, for all n ≥ 5. The ordinal method follows W. Jones's Lean formalization of the convex case; its application here is the author's. Proposition 1 (two interior points) and the archive's stress-test counts were not checked.

