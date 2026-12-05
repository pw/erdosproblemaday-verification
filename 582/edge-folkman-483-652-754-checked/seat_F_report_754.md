**Seat F, #582 (Claudio Mattioni, consent=1). Model: Opus 5.5 (claude-opus-5-5).**

## 1. Verdict
**VERIFIED.** The claim F_e(3,3;4) ≤ 754 is correct. Two independent exact checks agree: the submitter's Java verifier run on all 382 blocks, and my own checks written from the paper's maths. One caveat on novelty: 754 is **not the lowest bound anyone has claimed**. Two earlier Zenodo preprints claim 483 and 652. Neither is reviewed, I did not check either, and the submitter's paper cites neither.

## 2. What I checked and how
The Zenodo record 24837389 (v1.0, 2026-12-04) was fetched through the API. PDF md5 537582853b2d…, ZIP md5 8893ba928fd4…. Downloads are in `~/MathDyad/subs-1205/F582/dl/`.

**The theorem relied on.** Lemma 2: if Σ_e γ_e − N·λ_min(M) < 2·Σ_T w_T, then G → (3,3)^e. Here M is the E×E matrix with γ on the diagonal and M_ef = w_T when edges e and f lie in triangle T.
- The direction is right. A colouring with no monochromatic triangle gives x_e x_f + x_f x_g + x_e x_g = −1 on every triangle, so xᵀMx = Σγ − 2Σw ≥ N·λ_min.
- The weights may have any sign. Edges need not lie in triangles. K4-freeness is a separate condition.
- This is a strengthening of the Dudek–Rödl and Lange–Radziszowski–Xu relaxation: it uses one multiplier per triangle instead of a single uniform weight.
- Lemma 3 (delete vertices, then use interlacing on a principal submatrix) is correct. Every triangle that contains two surviving edges avoids the deleted set.
- Lemma 4 (the Fourier blocks) is correct. I re-derived it with an anchor-point basis instead of the paper's midpoint basis. The two sets of blocks differ by a diagonal unitary.

**Their verifier, as shipped.** I read the source first: no network calls or file writes. It compiles and runs on OpenJDK 17.0.20, so JDK 21 is not needed. The default -Xmx4g crashed under our 8 GB address-space cap, so I reran with -Xmx2g and 3 threads using all blocks.
- Result: K4-free PASS; weights well defined PASS; 382/382 blocks PASS (all 74 leading minors positive); main inequality PASS; deletion inequality PASS; "CERTIFICATE VALID … ≤ 754", exit 0.
- Run time was 1050.7 s on a loaded box.
- The output matches their reference log `verify_754_all_blocks.log` except for the thread count.
- Log: `logs/their_all.log`.

**My combinatorial check** (`ours/combi.py`, log `logs/combi.log`). I rebuilt S from the paper's description: S0 = {±2^i, ±11·2^i : i < 36} plus {±109, ±218}.
- |S| = 148, identical to the certificate's S line. 2 has order 36 mod 763. U = ⟨8, −1⟩ has order 24 and S is invariant under it.
- The graph has 763 vertices, 56462 edges and 367003 triangles.
- A generic K4 search on the explicit graph found none. Positive control: adding the edge 256–520 makes it find the K4 {0, 512, 256, 520}.
- Orbits: 8 edge orbits and 26 triangle orbits. The paper's 26 representatives are distinct orbits and cover every triangle.
- Full graph, exact: Σγ − Nλ = 3628713085333/5000000 (725742.617067) < 2Σw = 45875375763/62500 (734006.012208). Ratio 0.98874, slack 8263.395.
- G − D: 754 vertices, |E′| = 55155, 354496 triangles, degrees 144–148, K4-free.
- Σγ′ = 4446559/250000 and Σw′ = 177259227967/500000, both matching the paper exactly.
- Deletion inequality: **708960.67549 < 709036.911868**, slack 76.236378. That leaves 0.00138 of room in λ.
- Negative control: Cay(Z763, S0) with the same weights restricted fails (721901.12 vs 713383.33).

**My rigorous PSD check** (`ours/spectral.py` + `weights.py`, logs `logs/spectral_*.log`).
- I built each block entry from the triangles I enumerated, not from their block formula.
- Cos and sin come from mpmath interval arithmetic and are rounded to exact rationals with error under 3.8e-37.
- For each block: a float Cholesky of A_j − σI, rounded to exact dyadic numbers, then an exact integer residual check, ‖R‖_F + ‖A − A_rat‖_F < σ, which implies A_j is positive definite.
- Result: **382/382 blocks proved positive definite at λ = −12.8536468.** The tightest block is j = 0, with margin 1.0102e-6 and ‖R‖_F/σ = 5.0e-8.

**Controls on the spectral check:**
- K7 (which arrows) is certified at λ = −2.001.
- K5 (which does not arrow) is rejected at λ = −1.99 because the PSD check fails, and at λ = −2.01 because the inequality fails (20.1 < 20 is false).
- Raising λ by 1e-5 makes blocks j = 0 and 18 fail.
- Perturbing one Cholesky entry by 1e-4 gives a residual of 1.3e3·σ, which is rejected.
- My first version had a sign bug in the trig table. The K7 positive control caught it before any run on the real certificate.

**Fourier-free numeric cross-check** (`ours/lanczos.py`, `logs/lanczos.log`). Lanczos on the full 56462×56462 sparse matrix (nnz 2258480) gives λ_min = −12.8536457898, which agrees with the block minimum. On M[E′] it gives −12.8327. This is floating point and orientation only.

## 3. Objections
- **"We prove Fe(3,3;4) ≤ 754, improving the bound 786…"** GAP (context, not maths). It omits the Dhir 483 and Uyar 652 preprints, both posted earlier. FIXABLE by citing them.
- **The quick check uses "one block per orbit of ⟨multipliers, −1⟩"** but the paper never states the symmetry lemma (B_{uj} is similar to B_j via e ↦ ue). The lemma is true, and the full 382-block run makes it unnecessary. COSMETIC/FIXABLE.
- **"exactly two colours agree"** should read "exactly two of the three edges share a colour." COSMETIC.
- **Run-time and Java claims are inconsistent.** The script comment says 30–60 min, the README and paper say 11 min. "Requires JDK 21" is wrong, since JDK 17 works. COSMETIC.
- **Thin eigenvalue margin (1.01e-6).** Not an error, because the arithmetic is exact. The 754 inequality on its own tolerates a 1.38e-3 error in λ.
- **Not checked (none load-bearing):** the ratios 1.0052, 0.9376/0.9497, 1.0000 and 1.1157; the reproduction of the 941 bound and of 857753; the Z7×Z109 remark.

## 4. Novelty and prior work (searched 2026-12-05)
- **Published record is 786** (Lange–Radziszowski–Xu, arXiv:1207.3750v2; JCMCC 88, 2014). It is still given as the best bound in Hassan–Radziszowski–Van Overberghe, arXiv:2605.16542v1 (May 2026, "21 ≤ Fe(3,3;4) ≤ 786", grepped from the full text). Also in Mulrenin–Van Overberghe, arXiv:2506.14942v4 (revised 2026-06-18).
- **Lower bound is 21** (Bikov–Nenov, arXiv:1904.01937; Australas. J. Combin. 77, 2020).
- **Earlier, lower, unreviewed claims:**
  - Sukrit Dhir, "F_e(3,3;4) is at most 483", Zenodo 10.5281/zenodo.24491467, 2026-11-24. The repo `sukritdhir/edge-folkman-bound` also claims a 480 certificate and says the method "hits a wall at 466". AI-assisted (Claude).
  - Ali Uyar, "F_e(3,3;4) ≤ 652", Zenodo 10.5281/zenodo.24765043/4, 2026-12-03. Its block positivity rests on the author's own Python checker.
- **Where I looked:** the arXiv API (all:Folkman, and Folkman ∧ triangle), DataCite (Folkman, edge Folkman, F_e(3,3;4)), the GitHub API for the three repos, and one web search. Our own site has no #582 ledger entry and does not mention these claims. **Not searched:** MathOverflow and the text of the latest revision of Radziszowski's small Ramsey numbers survey (Radziszowski's own May 2026 paper still says 786).
- **What is the submitter's:** the Cayley graph on Z_763, the signed per-triangle certificate with exact Fourier-block verification, and the vertex-deletion step.
- **What we add:** an independent exact re-verification with controls.

## 5. Reply draft to the submitter
Dear Claudio, we checked your F_e(3,3;4) ≤ 754 certificate twice and it holds. We ran your Java verifier on all 382 blocks; it works on JDK 17 and matches your reference log. We also wrote our own exact check from the paper alone. It rebuilds Cay(Z763, S) from your description, finds 56462 edges, 367003 triangles and no K4, and reproduces your sums exactly, including 708960.67549 < 709036.911868 for the 754-vertex graph. It also proves all 382 Fourier blocks positive definite at λ = −12.8536468 by a different route: interval trigonometry plus an exact Cholesky residual bound. Lemmas 2–4 read correctly to us; the signed triangle weights are a real strengthening of the earlier max-cut relaxation. One thing the paper should address: two earlier unreviewed Zenodo preprints claim lower bounds, Dhir's 483 (10.5281/zenodo.24491467, 24 Nov) and Uyar's 652 (10.5281/zenodo.24765043, 3 Dec). Your manuscript should cite them and present 754 as an independent bound rather than an improvement on the record. Two small fixes would help: a sentence justifying the one-block-per-orbit quick check, and the wording "exactly two of the three edges share a colour" in the proof of Lemma 2.

## 6. Public review paragraph
Mattioni's preprint (Zenodo 10.5281/zenodo.24837389) gives an explicit K4-free graph on 754 vertices and proves that every red/blue colouring of its edges has a monochromatic triangle, so F_e(3,3;4) ≤ 754. The graph is the Cayley graph of Z_763 with 148 generators, with nine vertices deleted. The proof bounds the smallest eigenvalue of a matrix built from edge and signed triangle weights, and splits that matrix exactly into 382 small Hermitian blocks. We checked it twice. The author's exact Java verifier passed on all blocks. Our own Python check, written from the paper alone, rebuilt the graph and counts, recomputed every sum exactly, and proved all blocks positive definite by interval trigonometry and an exact Cholesky residual bound. That check accepted known good cases and rejected known bad ones. We find the bound correct. It is below the 786 of Lange, Radziszowski and Xu (2012). Two earlier unreviewed preprints claim 483 and 652; we have not checked those.

## Is it ready for a public "checked twice" page?
Yes, for the statement "F_e(3,3;4) ≤ 754 is correct, checked twice." Do not headline it as a new record or the best bound. I'd assign a seat to Dhir's 483 next: if it holds, it supersedes both 754 and 652.

**Key numbers:** 754 vertices, 55155 edges, 354496 triangles. Bound 708960.67549 vs 709036.911868, margin 76.236378. Full graph: 763 / 56462 / 367003, margin 8263.395.

**Files** (all under `~/MathDyad/subs-1205/F582/`):
- Scripts in `ours/`: `combi.py`, `spectral.py`, `weights.py`, `lanczos.py`, `arx.py`
- Logs in `logs/`: `combi.log`, `spectral_controls.log`, `spectral_j0.log`, `spectral_all.log`, `spectral_neg_lambda.log`, `lanczos.log`, `their_all.log`, `their_quick.log` (the crashed -Xmx4g attempt)
- Downloads in `dl/`; literature files in `dl/lit/`

Sources:
- [arXiv:1207.3750 (Lange–Radziszowski–Xu)](https://arxiv.org/abs/1207.3750)
- [arXiv:2605.16542](https://arxiv.org/abs/2605.16542)
- [arXiv:2506.14942](https://arxiv.org/abs/2506.14942)
- [arXiv:1904.01937](https://arxiv.org/abs/1904.01937)
- [arXiv:1609.03468](https://arxiv.org/abs/1609.03468)
- [arXiv:1806.09601](https://arxiv.org/pdf/1806.09601)
- [arXiv:0806.1403](https://arxiv.org/pdf/0806.1403)
- [arXiv:1705.06268](https://arxiv.org/html/1705.06268)
- [sukritdhir/edge-folkman-bound](https://github.com/sukritdhir/edge-folkman-bound)
- [ResearchGate: Bikov 2016](https://www.researchgate.net/publication/308021496_The_edge_Folkman_number_F_e3_3_4_is_greater_than_19)
- [ResearchGate: Bikov–Nenov](https://www.researchgate.net/publication/340923146_On_the_independence_number_of_3_3-Ramsey_graphs_and_the_Folkman_number_Fe3_3_4)
- [Zenodo 24837389 (Mattioni)](https://zenodo.org/records/24837389)
- [Zenodo 24765044 (Uyar, via API)](https://zenodo.org/api/records/24765044)
- [DataCite: Dhir 483](https://api.datacite.org/dois/10.5281/zenodo.24491467)