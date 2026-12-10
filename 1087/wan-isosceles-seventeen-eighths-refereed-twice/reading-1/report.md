**Referee report, seat W1087, Erdős #1087, submission uhearb (Wesley Wan), 2026-12-10. Model: claude-opus-5-5.**

## 1. Verdict

**VERIFIED** for Theorem 1, I(P) ≪ n^{17/8}(log 2n)^{1/8}, and for Corollaries 2 and 3, which follow from it: f(n) ≪ n^{25/8}(log 2n)^{1/8}. I followed every step of the main proof and found no gap. One step is conditional: Proposition 5, the little-o refinement, depends on an OpenAI preprint that has not been refereed. The paper says so itself, and I checked its arithmetic. This is one referee seat's reading of a claimed improvement on a bound that has stood since 2002, so a specialist should confirm it.

**Version refereed.** The Zenodo PDF (record 25028118) and the GitHub `main.pdf` are byte-identical (md5 746064c9…). Their text matches `main.tex` at commit bbc3335; HEAD is 8e8dc03. All the revised passages are present in the PDF: the Acknowledgments and AI Disclosure section, the bibliography entry "April 6, 2003, §9.3", "Tangencies are covered…", and "contributes no triples". The README's statement that `main.pdf` is an earlier draft is out of date.

**Main theorem as printed.** Theorem 1: for every n-point set P in the plane, I(P) ≪ n^{17/8}(log 2n)^{1/8}, with absolute constants and no general-position hypothesis. Here I counts triples with an apex and an unordered pair of distinct endpoints equidistant from it.

## 2. What I checked and how

All files are under `reading-1/`.

**The proof, line by line.** I found every step valid:
- **Shells and arcs.** I_S ≤ SF holds. At most one arc per circle has a gap of at least π when the circle has three or more sites. The number of short arcs on a chord e is at most the number of sites on its bisector, r(e) ≤ k(ℓ_e). A circle has at most two short arcs per bisector line.
- **Light arcs.** The multigraph crossing lemma, with R tied to F, bounds them by O(cFS²/n + c^{1/3}F).
- **Rich lines.** Lines with at least √n sites cost O(n²/S). The richness budget Σ k(ℓ)² ≪ n²/R holds.
- **Zero set of the partition.** Each circle loses at most 4D arcs by Bézout, and at most D/2 circles lie inside the zero set. This handles sites on the zero set with no assumption on how many there are.
- **Bisector lines across cells.** A bisector line meets at most D+1 cells: it separates two sites of the same connected open cell, and H restricted to the line has at most D roots.
- **Cauchy–Schwarz steps.** E ≪ Tn²/D + n^{5/2}L^{1/2}/D², and G ≤ (Σk²)^{1/2}E^{1/2}.
- **Supported alternative.** The count 2B − F ≥ 4F/10 holds. The (g,h,q,p,r) count gives F ≪ Σ A_i², and the bound on A_i via rich lines and rich circles is correct.
- **Assembly.** The choice of T, the dyadic summation, and the reduction f ≪ n·I + n³L all check out.

**Cited theorems, checked against their sources:**
- **Lund–Petridis**, arXiv 1810.00765. v1 is the only version. Counting numbered environments in the TeX source gives Theorem 17 = `thm:refinedRealBisEnergy`. It bounds E_M = #{(a,b,c,d) ∈ A⁴ : (a,b) ∈ R_M, bis(a,b) = bis(c,d)} ≤ C(MN² + log^{1/2}N · N^{5/2}), where R_M is the set of pairs not on any line or circle with more than M points. This matches the paper's one-sided use exactly (E_M ≥ 4Σu(ℓ)²). I also skimmed their proof (Beck plus Guth–Katz) and found no problem.
- **Guth–Katz.** In the arXiv 1011.4105 source, `quadbound` is Proposition 2.2, |Q(P)| ≲ N³ log N, as cited.
- **Janzer–Janzer–Methuku–Tardos**, arXiv 2411.07188. The circle bound O(m^{2/3}b^{2/3} + m^{6/11}b^{9/11} + m + b) is present.
- **Weak pinned theorem** (OpenAI, 2026-09-23). Theorem 1.1, F_n(s) → 0, matches the paper's paraphrase.
- **Previous exponent.** The Pach–Sharir survey states (11−3α)/(5−α) with α < 1/e originally, extended to α < (10−3e)/(24−7e) after Katz–Tardos. Exactly: α = 1/e gives 2.136464617; α = (10−3e)/(24−7e) = 0.3711070837 gives 2.135862490. The paper's 2.135862 is correct. The brief's reading of α as a "point–circle incidence exponent" is not right: α is tied to the Tardos/Katz–Tardos entropy exponent. The Pach–Tardos PDF itself is font-encoded and I could not extract its text, so this check rests on the survey and the exact computation.

**Final exponent, derived independently** (`scripts/exponents.py`, sympy, log `logs_exponents.txt`):
- Good case: SF exponent max(2+τ/3, 13/6−λ/3).
- Supported case: 4−5λ−4τ, 6−9λ−9τ, 2−λ.
- The balancing values of τ come out as 6/13−15λ/13 and 3/7−27λ/28.
- The carrier terms fall below the energy term by −2λ/39−1/78 and λ/84−1/42. These are −1/52 and −5/224 at λ = 1/8.
- The trivial bound 2+λ meets 13/6−λ/3 at λ* = 1/8, giving exponent **17/8**. An exact sweep over 2001 rational values of λ gives a maximum of 17/8.
- His `check_exponents.py` passes all its assertions.

**Brute-force controls** (`scripts/controls.py`, `scripts/controls2.py`; logs `logs_controls_1e-9.txt`, `logs_controls2.txt`):
- **Identity I(P) = Σ w(ℓ)k(ℓ).** Computed two ways (apex count and bisector-line count), it agrees on all 16 configurations: grid3–7, two triangular-lattice sections, 12/20/31-gon plus centre, two concentric-ring sets, 15 collinear points, 30 random points, a square, a pentagon. For example, grid7 gives I = 2488 and the 31-gon plus centre gives 930. A mutated formula, w(k+1), fails every time, so this check can fail.
- **f bound and its converse.** The exact count f4 of degenerate 4-sets satisfies f4 ≤ n·I + (pairs of equal disjoint segments) everywhere; for example grid7 gives 112580 ≤ 157672. The converse (n−3)I ≤ 12·f4 also holds everywhere. Positive control: the square gives f4 = 1 and the pentagon f4 = 5. Negative control: random points give 0.
- **Arc lemmas.** I_S ≤ SF, the large-gap claim, r(e) ≤ k(ℓ_e) and the two-arcs-per-line claim show 0 violations. Keeping long arcs as a mutation produces violations: 2 for the square, 24 for grid4, 18 for the 12-gon plus centre.
- **Lattice growth.** For grids k = 5…30 (up to n = 900), I/(n² log n) rises from 0.2565 to 0.2833, so log I / log n = 2.0965 at n = 900. Nothing contradicts 17/8.
- **Tolerance caveat.** At a looser tolerance (1e-7), my point-on-line test misfired on the random set (I_bis = 2 against 0). That is a flaw in my checker. The structured configurations gave identical results at both tolerances.

## 3. Objections, quoted and graded

1. "as discussed in the survey of Pach and Sharir [PS] … §9.3". In the cited PDF (dated April 6, 2003) the isosceles discussion is §7.3, "Equal-area, equal-perimeter, and isosceles triangles". **COSMETIC.**
2. "[JJMT, Corollary 1.12] … Corollary 1.12 in version 1". arXiv is now at v3. Counting numbered environments in both the v1 and v3 sources puts the corollary at 1.11; I did not check this against the rendered PDF. The bound is also not needed: the carrier terms have polynomial slack of at least n^{1/52}, so the published Marcus–Tardos bound, which carries a log factor, gives the same exponent. **COSMETIC.**
3. "A drawing in general position with O(C²) crossings can be obtained by local perturbations…". This is correct but only sketched. It would be clearer to say that crossings are at most 2·C(C,2), since arcs sharing both endpoints never cross. **COSMETIC.**
4. "Choose c small, A large, and finally n large." The constant c₀ from §4 also needs a place in this ordering. It is correct but should be written out. **COSMETIC.**
5. §6, "the additional input from the OpenAI preprint". Proposition 5 rests on an unrefereed preprint. The paper already flags this; it is a note, not an objection.

There are no FATAL objections and no GAPs.

## 4. Novelty and the state of the field

All searches were run on 2026-12-10.
- **Experts' own statements.** Clemen–Führer–Roche-Newton (arXiv 2606.05841v1, 4 June 2026, the only version) write that the best known isosceles bound is O(n^{2.137}) by Pach–Tardos, and that they would not be surprised by a construction with n^{2+c} triangles. Bennett–Kovač–Nakamura–Oliveira (arXiv 2606.30178v1, 29 June 2026) and Jánosik (arXiv 2601.14465v2, 19 February 2026) also treat Pach–Tardos as the state of the art.
- **Citation search.** OpenAlex lists 31 works citing Pach–Tardos. None has a title suggesting an improvement.
- **arXiv full-site search** for "isosceles triangles", sorted by date through 3 December 2026: no improvement. The sources of Lund–Sheffer–de Zeeuw (1411.6868), Lund (1604.02059) and Lund–Petridis contain no real-plane isosceles bound. The 1908.04618 paper bounds isosceles triangles by n^{7/3} over finite fields only.
- **DataCite:** only Wan's own records (10.5281/zenodo.25028117 and 25028118, created 2026-12-10), plus Yi Yu's concyclic-only records for #1087 dated 2026-12-01.
- **GitHub:** only Wan's repository.
- **MathOverflow:** nothing relevant.
- **Formal Conjectures** issues and PRs (#7484, #8602): nothing on isosceles bounds.
- **OpenAI's math release:** none of its preprints is about isosceles triangles.
- **Not searched:** Google Scholar was not reachable.

**Credit split.** The ingredients are prior work: Pach–Tardos (the light/heavy split), Lund–Petridis's restricted bisector energy (2018/2020), polynomial partitioning, and Székely's crossing lemma. Combining them to get 17/8 appears to be Wan's (with AI assistance, as he discloses), and as far as these searches reach it is new. Our contribution is the independent exponent derivation, the source checks of the cited statements, the brute-force controls, and the citation corrections. The paper credits Pach–Tardos, Katz–Tardos and Lund–Petridis correctly in substance.

## 5. Reply draft to the submitter

Wesley, we refereed the December 9 version; the Zenodo PDF is byte-identical to `main.pdf` and matches `main.tex`. On correctness: we followed the proof of Theorem 1 step by step and found no gap. The zero-set step via Bézout, the D+1 cells per bisector argument, and the supported-pair count all hold. Our own symbolic derivation of the final exponent gives 17/8 at λ* = 1/8, and brute-force checks on lattices, polygons with centres and concentric rings confirm the identity I = Σ w(ℓ)k(ℓ) and the 4-set reduction. On cited theorems: Lund–Petridis Theorem 17 (arXiv v1) says exactly what you use, and Guth–Katz Proposition 2.2 is right. Two citation numbers need fixing: the survey's isosceles section is §7.3 in the PDF you link, not §9.3, and our count of the JJMT source puts the circle bound at Corollary 1.11 (arXiv is now at v3). You do not actually need JJMT, since the published Marcus–Tardos bound gives the same exponent through the polynomial slack in the carrier terms. Proposition 5 rests on the unrefereed OpenAI preprint, as you say. On originality: papers from June 2026, including Clemen–Führer–Roche-Newton, still call Pach–Tardos the best known bound, and we found nothing at 17/8 or better on arXiv, DataCite, GitHub or MathOverflow. The step that would move this furthest is a reading by a specialist in incidence geometry, for example by posting it to arXiv, after fixing those two citations and spelling out the order of the constants c, c₀, A, n.

## 6. Public review paragraph

The manuscript bounds the number of isosceles triples (an apex plus two equidistant points) in any n-point planar set by O(n^{17/8}(log n)^{1/8}). The best previously stated bound was any exponent above about 2.1359 (Pach–Tardos 2002, refined using Katz–Tardos). Through the standard reduction, the paper bounds the number of 4-point subsets with a repeated distance by O(n^{25/8}(log n)^{1/8}). The method splits pinned circles into short consecutive arcs. Arcs on chords with few repeats are handled by the crossing lemma, and the rest are localised with polynomial partitioning. Inside each cell, pairs not on rich lines or circles are handled by Lund and Petridis's restricted bisector-energy theorem, and the remaining pairs by counting rich lines and circles. We checked every step and found no gap. We confirmed the exact statement of the Lund–Petridis theorem in its source, re-derived the 17/8 exponent independently, and tested the counting identities by brute force on lattices and polygon configurations. Two citation numbers are off, and the little-o refinement depends on an unrefereed preprint. Recent papers (June 2026) still describe Pach–Tardos as the best known bound, and we found no earlier 17/8 result. This is our reading, and an expert check is the natural next step.