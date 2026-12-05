I'm seat D, on Opus 5.5 (`claude-opus-5-5`).

**Result: both claims hold.** Dhir's 483 and Uyar's 652 each passed our own exact check, built from the papers and written separately from the authors' programs. 483 is now the best checked upper bound for F_e(3,3;4). Dhir's 480 cannot be checked because no certificate has been published.

---

## A. Sukrit Dhir, "F_e(3,3;4) is at most 483" (Zenodo 10.5281/zenodo.24491467, 24 Nov 2026)

**1. Verdict: VERIFIED.** The graph W is K4-free and every red/blue colouring of its edges has a monochromatic triangle, so F_e(3,3;4) ≤ 483.

**The theorem the certificate relies on (Lemma 3).**
- Define the matrix A by A_ee = 2d_e and A_ef = 3w_T when edges e and f share triangle T. If A is positive definite on the edges of G and Σ_{e∈J} d_e ≤ 3·Σ_{T∈T(G)} w_T, then G → (3,3).
- I re-derived the proof. A colouring with no monochromatic triangle makes each triangle contribute −1, so yᵀAy = 2Σd − 6Σw ≤ 0, which contradicts positive definiteness. The direction is right.
- The weights may have either sign. This is the same criterion as Mattioni's Lemma 2 (Σγ − Nλ < 2Σw), up to normalisation, plus a step for induced subgraphs. It is not the plain Dudek–Rödl max-cut test.

**The graph, exactly.**
- Q(277,6) is Mathon's antipodal distance-regular cover. Its vertices are the nonzero vectors of F_277² modulo H, where H is the 46 sixth powers mod 277. Two classes are adjacent when det(x,y) ∈ H.
- W is the subgraph induced on the classes [x] with x1·x2 ≠ 0 and (ind₅(x1x2) mod 12, ind₅(x1) mod 2) ∈ {(3,0), (4,0), (4,1), (5,1), (9,0), (10,1), (11,1)}.
- That set is seven orbits, of 69 vertices each, of τ₁₄₄: [(x1,x2)] ↦ [(144·x1, 144⁻¹·x2)].
- It is not a Cayley graph and nothing else is deleted.
- The certificate file's SHA-256 is 0e97cd9f…d028, matching the paper's Table 5.

**2. What I checked** (scripts in `~/MathDyad/subs-1205/D582/ours/`: `q483.py`, `fblock.py`, `controls.py`)

*Graph and counts* (log `logs/combi483.log`):
- I built Q(277,6) from Definition 7 with my own class enumeration and my own base-5 discrete log. H is sum-free.
- The labels i ↦ [θ^i] (ν = 2, θ = 1 + 3t) are a bijection onto the 1668 classes.
- The certificate's vertex set (the complement of `removed`) equals the W I computed from Theorem 2(b).
- The file's matrix (144, 0, 0, 252) equals τ₁₄₄, which has order 69.
- **|V| = 483, |E| = 21,666, 118,933 triangles**, degrees {85, 87, 91, 92, 94}.
- Edges fall into 314 orbits, all of length 69.
- Triangles fall into 1,723 orbits of length 69 and two orbits of length 23. The short orbits are exactly {v, π²³v, π⁴⁶v} and carry weight 0.
- An exhaustive search finds no K4. Positive control: adding the edge 19–651 makes it find the K4 {5, 523, 19, 651}.

*Certificate expansion:*
- Every listed triple and every π-image of it is a triangle of W. The orbits are pairwise disjoint.
- The D-lines cover all 21,666 edges.
- Two triangle orbits have negative weight. The weights range from −0.0408 to 0.7126, and d from 3.3826 to 8.0.

*Condition (ii), exact:* Σd = 6050602242585783/5·10¹⁰ = **121,012.04485171566** ≤ 3Σw = **121,012.165863881919**. The slack is 0.1210122 (ratio 0.999999). Both numbers match Proposition 14 exactly.

*Positive definiteness, my own route* (log `logs/blocks483_all.log`):
- I built the 35 Fourier blocks (Hermitian, 314×314) from my own triangle enumeration, not from the authors' block formulas.
- An exact check confirms that the full sum equals 69 × the representative-row sum, which proves A is π-invariant.
- Cos and sin come from mpmath interval arithmetic and are rounded to rationals with error under 3.8e-37.
- For each block: a float Cholesky of B_r − σI, rounded to dyadics, then an exact integer residual with ‖R‖_F plus the trig bound required to be under σ.
- **35/35 blocks are proved positive definite.** The smallest float eigenvalue is 0.0191221, at r = 3. I proved λ_min(A) ≥ 9.561e-3, with ‖R‖_F/σ ≈ 3e-12.

*Controls* (logs `controls.log`, `blocks483_d0997.log`, `blocks483_perturb.log`, `combi483_d1001.log`):

| Control | Expected | Result |
|---|---|---|
| K7, uniform weights | λ_min = 4, accept | 4.0, accepted |
| K9, uniform weights | λ_min = 8, accept | 8.0, accepted |
| K5 (does not arrow) | λ_min = 0, reject | 0.0, rejected |
| K7 with d halved | λ_min = −1, reject | −1.0, rejected |
| Real certificate, d × 0.997 | reject | 0/35 blocks (min eigenvalue −0.01403), rejected |
| Real certificate, d × 1.001 | (ii) fails | 121,133.06 > 121,012.17, rejected |
| Cholesky entry perturbed by 1e-2 | reject | ‖R‖/σ ≈ 5, 0/3 blocks, rejected |

**Corrections to my own work along the way:**
- My first block assembly over-counted every entry by the orbit length 69. The K7 control caught it (it gave 28 instead of 4); I fixed it before the real run.
- The first d × 0.997 run failed on a scale assertion, so it never actually tested anything. I reran it with the right scale.
- One early run used about 5 cores because numpy's BLAS was multithreading. I stopped it and pinned each worker to one thread.

**Not checked:** Theorem 2(a) for Q(97,6) at 588; the six further certificates (489–556); Table 1; the "fails by 5.2 per cent with equal weights" figure; the Lean file; the authors' own two programs (not run); and a Fourier-free float Lanczos cross-check.

**3. Objections, graded**
- README: *"a certificate for a graph on 480 vertices … passes both verification programs … which gives F_e(3,3;4) ≤ 480."* **GAP.** No certificate is public, so this cannot be checked. It must not be quoted as a bound.
- README: *"Update 2: this method hits a wall at 466."* **GAP/COSMETIC.** It is unclear whether certificates exist down to 466 (unpublished) or whether 466 is where the method failed.
- The paper's slack figure of "at least 1.29 × 10⁻³" depends on the rounded scaling numbers k_a, and the paper flags this itself. **COSMETIC**, not load-bearing.
- No human expert has reviewed the paper (the authors say so). This is not a mathematical objection; our check is the first outside one we know of.

**4. Novelty and world**
- The graph family, the per-triangle weights on Q(p,e), and the certificate are the submitter's. The underlying lemma is the per-triangle-multiplier strengthening of the SDP relaxation Lange–Radziszowski–Xu used for 786.
- It was posted before Mattioni's 754 (4 Dec) and Uyar's 652 (3 Dec), and neither of them cites it.
- What we add: an independent exact re-verification with controls.

**5. Reply draft to Sukrit Dhir**
Dear Sukrit, we checked your F_e(3,3;4) ≤ 483 certificate independently and it holds. We rebuilt Q(277,6) from Definition 7 with our own class enumeration and discrete logarithm. The graph W from Theorem 2(b) is exactly the vertex set in your certificate file: 483 vertices, 21,666 edges, 118,933 triangles and no K4. Condition (ii) holds exactly, 121,012.04485171566 ≤ 121,012.165863881919. We proved all 35 Fourier blocks positive definite by our own route: interval trigonometry plus an exact Cholesky residual. That check accepts K7 and K9, rejects K5, and rejects your certificate with d scaled by 0.997 or 1.001 and with a perturbed factor. Lemma 3 reads correctly to us, and the sign-free triangle weights are justified. The one thing that would move this further is to publish the 480-vertex certificate, and anything below it, with a sentence saying what "a wall at 466" means; until then 480 cannot be cited. It would also help to send the preprint to Radziszowski, whose survey records these bounds.

**6. Public review paragraph**
Dhir's preprint gives an explicit K4-free graph on 483 vertices in which every red/blue colouring of the edges has a monochromatic triangle, so F_e(3,3;4) ≤ 483. The graph is a union of seven orbits of a diagonal automorphism inside one of Mathon's antipodal covers of K₂₇₈ (vectors over F₂₇₇ modulo sixth powers, adjacent when their determinant is a sixth power). The proof is a semidefinite dual certificate with one weight per triangle, made rigorous by splitting the matrix into 35 small Hermitian blocks. We rebuilt the graph from the paper's definitions, recomputed every count and the linear inequality exactly, and proved all blocks positive definite by our own interval-arithmetic and exact-residual check. That check accepted known good cases and rejected known bad ones. We find the bound correct. It improves the published 786 (Lange–Radziszowski–Xu, 2012), and it is below the later 754 and 652 preprints. The author's stated 480 has no public certificate and was not checked.

---

## B. Ali Uyar, "F_e(3,3;4) ≤ 652" (Zenodo 10.5281/zenodo.24765044 / .24765043, 3 Dec 2026)

**1. Verdict: VERIFIED.** Every load-bearing step was rechecked by our own route. It is weaker than 483 and does not set a record.

**The theorem the certificate relies on.** This is a different argument from Lemma 3.
- H = Σ_t w_t·(3(Σx)² − Σx²) vanishes on every colouring with no monochromatic triangle.
- If Q = H + 2I − 49Δ is positive semidefinite (Δ is the Laplacian of the ten residue-class-pair classes, each class a complete graph), then any such colouring is constant on each class.
- Then 1,024 colour patterns are checked at the apex.
- I re-derived the dispersion step. Over ordered pairs, the minimum of Σ_{g,h∈C}(x_g − x_h)² subject to x_e − x_f fixed is |C|(x_e − x_f)², so the paper's inequality is correct. With 49·4160 = 203,840 ≥ 200,000 and 4N = 168,220 < 800,000, the edges in each class are forced to be equal.

**2. What I checked** (script `ours/u652.py`; logs `logs/u652_combi.log`, `logs/u652_prove.log`)

*Graph:*
- Built from the paper's Section 2: L(785,53), deleting {53^(12i+e) + 157j} for e ∈ {0,4} and the vertices {0, 157, 314, 471}.
- The apex neighbourhood is the 60-vertex set from the author's `candidates.py`, used without translation. I did not compare it with the LRX paper text; that does not matter for the bound, since the graph is explicit.
- Base: **651 vertices, 42,055 edges, 244,257 triangles.** Apex degree 48 with 172 apex triangles. **Total: 652 vertices, 42,103 edges, 244,429 triangles.**
- No K4 in the whole graph including the apex. Positive control: adding the edge 521–514 makes the search find the K4 (2, 513, 514, 521).
- The multiplier a = 53¹² has order 13 and a ≡ 1 mod 5. There are 3,235 edge orbits and 18,789 triangle orbits, all of length 13.
- The weights file has 18,789 integers, 7 of them negative. Class sizes are 13 × {320, 320, 320, 321, 323, 325, 325, 325, 328, 328}.
- xᵀHx = 0 exactly on all 12 Hamilton-cycle templates.

*Q is positive definite, my own route:*
- **Frequencies r = 1…6:** each 3235×3235 complex block was proved positive definite. I used integer trig with error ≤ 1 at scale 2⁴⁰, a float Cholesky, and an exact integer residual computed through exact 20-bit-limb BLAS products, with the ∞-norm bound (row sums about 920 against σ ≥ 3.8e6). Float minima run from 7.68e6 to 1.11e7 in Q units, which is 7.68e-4 or more in the paper's /10¹⁰ units, consistent with its "> 4.14e-4". Proved lower bounds run from 3.84e6 to 5.55e6.
- **Frequency 0 (different method from the author's congruence):** B₀ has exactly 5 eigenvalues near 2 (1.92–2.11), which is the template span (rank 5, not 12). The next eigenvalue is 1.33e7. I combined three facts:
  - B₀ + 10⁸·V₅V₅ᵀ ≥ 6.66e6 on the complement of the template span (exact residual);
  - tᵀB₀t ≥ 1.9055|t|² on the template span (exact 5×5 LDLᵀ);
  - ‖B₀t‖² ≤ 16.62|t|² (exact).
  Since β² = 16.62 < τμ ≈ 1.27e7, B₀ is positive definite.

*Apex:*
- 1,012 of the 1,024 patterns already contain a monochromatic base triangle.
- For the remaining 12 (the templates), the apex edge colouring is an unsatisfiable 2-SAT instance.
- Negative control: dropping the edges among the apex's neighbours makes all 12 satisfiable.

*Correction to my own run:* my first assembly of Q had the Laplacian sign flipped. It checked H + 2I + 49Δ, which is the wrong and weaker matrix. I caught this by re-reading the author's code before reporting, reran with the correct sign, and every block still passed. The wrong run is kept as `logs/u652_prove_WRONGSIGN.log`.

**Not checked:** the Lean development; the author's checker and its approximate-phase error argument (not run); the other punctured certificates (781 down to 653); Section 4.

**3. Objections, graded**
- *"Lowers the upper bound … from 786 (2012) to 652."* **GAP (context).** Dhir's 483 had been public on Zenodo since 24 Nov. Cite it and present 652 as an independent bound.
- *"lifting the 12-dimensional template near-kernel"* **COSMETIC.** The 12 templates are closed under negation and span only 5 dimensions, and B₀ has exactly 5 near-zero eigenvalues. The proof is unaffected.
- The block-positivity claim rests on a non-standard transform with approximate integer phases and frame/shift error bounds. **Not an error**; I did not audit it, and our standard route confirms the conclusion.
- The apex neighbourhood is cited to LRX §3.3 and taken from code. **COSMETIC**, not load-bearing.

**4. Novelty and world**
- The punctured construction, the rigidity argument through Q, and the apex step are the submitter's.
- It was posted after Dhir's 483.
- What we add: an independent exact proof of the matrix premise (the one step that sits outside Lean), with a different treatment of the frequency-0 near-kernel, and an independent check of the apex step.

**5. Reply draft to Ali Uyar**
Dear Ali, we checked F_e(3,3;4) ≤ 652 independently and it holds. We rebuilt G652 from Section 2 of your paper (652 vertices, 42,103 edges, 244,429 triangles, no K4) and read your weights through your orbit convention. We confirmed that xᵀHx vanishes on all 12 templates. We then proved Q = H + 2I − 49Δ positive definite by our own route: an exact integer residual on all seven Fourier blocks, with the frequency-0 near-kernel handled by a separate exact argument on the template span. We also re-derived the dispersion inequality and redid the apex step as 2-SAT: 1,012 patterns have a monochromatic base triangle and the other 12 are unsatisfiable. So the matrix premise you left outside Lean is confirmed by a second, independent check. One correction to the paper's context: Sukrit Dhir posted F_e(3,3;4) ≤ 483 on Zenodo on 24 Nov (10.5281/zenodo.24491467), and we have also verified it, so 652 should be presented as an independent bound rather than an improvement on the record. A small fix: the template near-kernel is 5-dimensional, not 12.

**6. Public review paragraph**
Uyar's preprint removes 134 structured vertices from the 786-vertex Lange–Radziszowski–Xu graph and proves that the remaining K4-free graph on 652 vertices arrows triangles. The proof first shows that every colouring of the base with no monochromatic triangle is constant on the ten residue-class pairs mod 5, using an exact positive-definiteness bound on a weighted triangle matrix. It then rules out all 1,024 such patterns at the apex vertex. A Lean development covers everything except the matrix bound. We rebuilt the graph and every count, proved the matrix bound ourselves by exact arithmetic with a separate treatment of its five-dimensional near-kernel, and redid the apex step as a 2-SAT check, with positive and negative controls. We find F_e(3,3;4) ≤ 652 correct. It is weaker than Dhir's 483, which appeared nine days earlier.

---

## Best checked upper bound today (5 Dec 2026)

The best checked bound is **F_e(3,3;4) ≤ 483**: Sukrit Dhir, Zenodo 10.5281/zenodo.24491467, 24 Nov 2026, AI-assisted (Claude), verified by us today.

| Bound | Who | Posted | Status |
|---|---|---|---|
| 21 ≤ F_e(3,3;4) | Bikov–Nenov | 2020 | published lower bound |
| ≤ 786 | Lange–Radziszowski–Xu | 2012/2014 | published |
| ≤ 765 | abhijeetdinkale-arch (GitHub "G765") | — | not checked; irrelevant, being larger |
| ≤ 754 | Claudio Mattioni | 4 Dec | verified by our seat F this morning |
| ≤ 652 | Ali Uyar | 3 Dec | verified above |
| ≤ 483 | Sukrit Dhir | 24 Nov | verified above |
| ≤ 480 | Dhir (repo README) | 24 Nov | **unverifiable**, no certificate published |

**World check (5 Dec 2026):**
- DataCite, the 25 newest "Folkman" records: the newest relevant ones are the 754 and 652 preprints. The others are different quantities: Jain's F_e(3,3; complement of P2 ∪ P3), a "≤ 3 triangles per edge" non-arrowing note, and Uyar's vertex-Folkman paper.
- arXiv API, all:Folkman by submission date: nothing below 786. The newest are 2605.16542v1, 2605.05526v2 and 2506.14942v4.
- GitHub repository search "folkman": the three author repos, plus the G765 claim.
- **Not searched:** MathOverflow, Tao's blog, GitHub code search.

Everything is in `~/MathDyad/subs-1205/D582/`: scripts in `ours/`, logs in `logs/`, and the untrusted downloads in `dl_dhir/`, `dl_uyar/` and `dl_world/`.