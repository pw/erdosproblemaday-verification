## Referee report W1087b: Erdős #1087, submission uhearb (Wesley Wan, Zenodo 10.5281/zenodo.25028118)

Model: claude-opus-5-5 (Opus 5.5). I did not read `W1087/`, fetched nothing from erdosproblems.com, sent nothing, and launched no sub-agents. I used about 36 tool calls.

### 1. Verdict
**VERIFIED** for Theorem 1, Corollary 2 (four-point sets) and Corollary 3 (bins). The Proposition in §7 (the little-o refinement) is a correct derivation, but its input, the OpenAI weak-pinned preprint of 2026-09-23, is unrefereed and I did not check it.

I followed every step and found no gap. The cited published theorems I took as given: Lund–Petridis Thm 17, Székely's multigraph crossing lemma, Szemerédi–Trotter, polynomial partitioning, and Guth–Katz on quadruples.

Caution: the result is larger than the paper says (see §4). Theorem 1 implies a new pinned-distance exponent of 7/8. So this needs a specialist's reading before we call it established.

### 2. What I checked and how
All scratch is under `reading-2/`.

- **Versions.** The Zenodo PDF and the repo `main.pdf` are byte-identical (md5 `746064c9…`). Spot-greps confirm `main.tex` matches the PDF text, including displays (11), (13) and (14) and the 35/24, 11/64 and 4/37 values. DataCite shows one version only (25028118 belongs to concept DOI 25028117).
- **Lund–Petridis** (`lp/lp.tex`, arXiv 1810.00765, v1 only). The theorem labelled `thm:refinedRealBisEnergy` is Theorem 17 by counter order. It reads E_M = #{(a,b,c,d): (a,b)∈R_M, bis(a,b)=bis(c,d)} ≤ C(MN² + log^{1/2}N·N^{5/2}), where R_M is the set of pairs not on a line or circle with more than M points.
  - The paper's T-good pairs are exactly R_M with M=T, and it applies the theorem to Q=P_i with "carrier" defined relative to P_i. That is consistent.
  - Direction: 4Σ_ℓ u(ℓ)² ≤ E_M, because the restricted ordered pair can be taken good and the second pair can be anything. Correct.
  - I read the proof of Prop 18 (Beck's theorem after inversion at b, where the restriction on (a,b) is exactly what limits each line to ≤M of the a's) and the Guth–Katz step Σ m_r^{3/2} ≤ N^{5/2}log^{1/2}. I did not re-derive Lemma LSdZ.
- **JJMT** (`lp/jjmt/main.tex`, v1). Corollary 1.12 is point–pseudo-circle incidences O(m^{2/3}n^{2/3}+m^{6/11}n^{9/11}+m+n); the numbering is verified. It is not essential: the older Marcus–Tardos bound, with its log^{2/11} factor, only adds logs where there is polynomial or log slack.
- **Guth–Katz** (`lp/gk/main.tex`). The proposition labelled `quadbound` says |Q(P)| ≲ N³log N, as used. I did not confirm that it is numbered 2.2.
- **Exponent bookkeeping, exact rationals** (`scripts/exponents.py` → `logs/exponents.log`). I re-derived both branches from the displayed inequalities: energy F³ ≲ n⁴S⁻²E with E ≲ Tn²/S + n^{5/2}/S², and carrier F ≲ (n/m)·A(m)² with m = n/S².
  - With the paper's T, the maximum SF exponent over λ∈[1/8,2/7] is exactly 17/8, attained only at λ=1/8. The carrier branch there is 2.10577.
  - log R peaks at 3/8 (at λ=1/4), which is ≤ 1/2, so R ≤ √n holds.
  - The trivial range gives 17/8 at λ=1/8.
  - Negative control (`scripts/exponents_negctl.py`): removing the localization (D=1) gives 53/24 at λ=1/8, 67/30 at λ=1/5 and 16/7 at λ=2/7. All exceed 17/8, so the checker can say fail.
- **Brute-force lemma checks** (`scripts/brute.py` → `logs/brute_real.log`). Exact integer arithmetic on lattices 5×5, 7×7 and 6×9; rings x²+y²∈{25,50,65}; the 24-point ring at 325 plus centre; 13 collinear points plus a circle; 29 random points. All of the following hold in every case:
  - I = Σ_ℓ w(ℓ)k(ℓ); a deliberately wrong identity was correctly rejected.
  - I_S ≤ SF for every dyadic class S.
  - At most one gap of π or more per circle.
  - r(e) ≤ k(ℓ_e).
  - At most 2 short arcs per circle per bisector, and the value 2 is attained.
  - Supported vertex positions V ≤ 2A²+A for T=2, 3, 4.
  - Controls for the last check: the wrong bound V ≤ A fails (lattice 5×5, T=4: V=268 > A=212; lattice 7×7: 1344 > 1200). The diagonal g=h case is tight: on the 325-ring with T=3, V = A = 24.
- **By hand:**
  - Bézout localization: if every site lay on Z(H), every class circle would have to lie in Z(H), and there are at most D/2 of those, so the bound is consistent.
  - A bisector with u_i>0 meets the connected cell Ω_i, so it is not inside Z(H) and meets at most D+1 cells.
  - Cauchy–Schwarz over cells, the richness budget, the crossing-lemma algebra (light arcs ≤ c·FS²/n + c^{1/3}F), the dyadic sums and logs (only S is summed dyadically, so no log² appears), the corollary counting, the converse (n−3)I ≤ 12f, the §7 derivation and the §8 arithmetic (ζ=1/23 gives b=7/60 and a bin exponent of exactly 29/20).
- **Constants.** 3 − KT = 2.1358624897 matches the paper's 2.135862. Pach–Tardos's own formula (11e−3)/(5e−1) = 2.1364646.

### 3. Objections, quoted and graded
1. **COSMETIC/FIXABLE** — "a loopless graph drawn with $n$ vertices, maximum edge multiplicity at most $R$ … has $O(Rn+(Rn^2X)^{1/3})$ edges". The form is correct, but the paper should quote Székely's exact lemma (e > 5mn implies cr ≥ e³/(100mn²)). I did not fetch Székely's paper; I checked this from the standard statement.
2. **COSMETIC** — "A drawing in general position with $O(C^2)$ crossings can be obtained by local perturbations". It should state X ≤ 2·binom(C,2) outright: arcs of one circle have disjoint interiors, two circles meet at most twice, and tangencies need no crossing.
3. **GAP (conditional, §7 only)** — "Using the uniform qualitative conclusion just stated…". This rests on an unrefereed preprint. Theorem 1 is unaffected.
4. **COSMETIC** — "The point–circle incidence theorem of Janzer, Janzer, Methuku and Tardos". Worth adding that Marcus–Tardos (2006) suffices, so the result does not depend on a 2024 preprint.
5. **COSMETIC** — "The set of carriers is finite for $T\ge3$". It is already finite for T=2.
6. **COSMETIC** — The README calls `main.pdf` an "earlier compiled draft", but it is identical to the Zenodo PDF.
7. **FIXABLE (omission)** — The paper never states that Theorem 1 plus Cauchy–Schwarz gives a point with ≫ n^{7/8}L^{−1/8} distinct distances. That beats Katz–Tardos (0.864138, best pre-2026). It should be stated, both as a headline and as the strongest sanity flag.

### 4. Novelty and world
I searched on 2026-12-10, by object:
- arXiv API, newest first: "isosceles triangles", ti:isosceles, "isosceles triples", "bisector energy", "pinned distance", "Pach and Tardos", Erdős+Purdy.
- DataCite: "isosceles"; "Erdős Problem 1087".
- GitHub repo search; Formal Conjectures issues and PRs for 1087 (#5859, #7484, #1287, #8602: formalisation and Palomar links only).
- MathOverflow API; Tao's blog search.

I found no prior or competing proof of an isosceles exponent below 3−KT. Related items:
- OpenAI, "The weak pinned planar distance theorem" (github openai/math, 2026-09-23, unrefereed) claims F_n(s)→0, which gives pins with n^{1−ε} distances. For pinned distances it would supersede 7/8 if correct, but it gives no isosceles power bound, as the paper itself says.
- Zenodo 24715044 (2026-12-01) is about the concyclic maximum for #1087, a different question.
- arXiv 2611.32669 (bisector energy for k-stars) and 2606.17487 (grid subsets with no isosceles triangle) are different problems.

Credit:
- The submitter's: localizing short consecutive arcs into a degree-c₀S partition, then splitting each cell into Lund–Petridis "good" pairs and pairs on rich lines or circles.
- Prior work: the Pach–Tardos/Székely crossing-lemma framework, Lund–Petridis energy, Guth–Katz.
- What we add: the independent check, the 7/8 pinned corollary, and the note that the result survives without JJMT.

**Most fragile steps** (all correct as far as I can tell):
1. Localization: with D=⌊c₀S⌋, Bézout loses only O(c₀F) arcs, and the D+1-cells-per-line Cauchy–Schwarz turns m^{5/2} into n^{5/2}/S². The entire gain comes from here; the negative control shows that.
2. The light/heavy split: the threshold R ≍ cFS²/n² is set from F itself, uses the multigraph crossing lemma with X=O(C²), and needs R ≤ √n. For S > n^{1/4} that last condition relies on the crude circle-richness bound.
3. Applying Lund–Petridis Thm 17 per cell with M=T, together with the supported-pair count F ≲ Σ(2A_i²+A_i), including the g=h case, which is tight.

**Unchecked:** the internals of Lund–Petridis Lemma 5 and the T₁/T₂ step; the text of Székely, partitioning and Szemerédi–Trotter; the OpenAI preprint; the JJMT proof; the Guth–Katz proposition number; the Pach–Tardos/Katz–Tardos chronology.

### 5. Reply draft to the submitter
Dear Wesley, thank you for sending this. We read main.tex (the same text as the Zenodo PDF) step by step and could not find a gap in Theorem 1 or its two corollaries. The localization of short arcs into a degree-c₀S partition, the crossing-lemma split, the per-cell use of Lund–Petridis Theorem 17 (we checked its statement and direction in the arXiv source) and the supported-pair count all hold. We also recomputed the exponent optimisation exactly: 17/8 at S=n^{1/8}, with slack elsewhere. One consequence you do not state is that Theorem 1, by Cauchy–Schwarz, gives every n-point set a point with ≫ n^{7/8}(log n)^{−1/8} distinct distances, beyond the Katz–Tardos exponent 0.8641. That makes the claim bigger than the paper presents it, and it should be said plainly. The little-o refinement is a correct derivation but depends on the OpenAI weak-pinned preprint, which we did not verify. Small fixes: quote Székely's multigraph lemma exactly, state the crossing count X ≤ 2·binom(C,2), note that the Marcus–Tardos circle bound would suffice in place of JJMT, and correct the README's description of main.pdf. The step that would move this furthest is a specialist in incidence geometry checking the localization step and the Lund–Petridis application; posting it on arXiv with the pinned corollary stated would invite exactly that reading.

### 6. Public review paragraph
Wesley Wan's manuscript (Zenodo 10.5281/zenodo.25028118, 9 December 2026) claims that n points in the plane span O(n^{17/8}(log n)^{1/8}) isosceles triples (an apex plus an unordered pair of points at equal distance from it). The best previous exponent was 2.13586…, from the Pach–Tardos method combined with the Katz–Tardos pinned-distance estimate. As a consequence, the number of four-point subsets with a repeated distance would be O(n^{25/8}(log n)^{1/8}).

The new idea is this. On pinned circles carrying about S points, neighbouring points are joined by short arcs. A polynomial partition of degree a small multiple of S cuts only a small fraction of those arcs. Inside each cell the paper applies Lund and Petridis's restricted bisector-energy bound, and it counts the excluded pairs (those on lines or circles rich within the cell) directly.

Our second referee followed every step. They checked the cited Lund–Petridis and incidence theorems in their arXiv sources, recomputed the exponent optimisation in exact arithmetic (with a control showing the bound fails without the partition step), and brute-forced the elementary counting lemmas on small lattice and ring configurations. They found no gap. Two further points:
- The bound implies something the paper does not state: some point is at ≫ n^{7/8}(log n)^{−1/8} distinct distances from the others, past the Katz–Tardos exponent. That makes the result significant enough to want a specialist's reading before it is treated as settled.
- The little-o refinement depends on an unrefereed 2026 preprint and is conditional.

Searches of arXiv, DataCite, GitHub, MathOverflow and the Formal Conjectures tracker on 10 December 2026 found no earlier proof of the 17/8 bound.