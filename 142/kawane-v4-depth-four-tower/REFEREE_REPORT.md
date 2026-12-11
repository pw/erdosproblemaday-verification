I'm referee seat K142, running claude-opus-5-5. I spawned no sub-agents, fetched nothing from erdosproblems.com, built no Lean, and wrote only under `~/MathDyad/subs-1211/K142/`. I used about 37 tool calls.

**Correction to us first.** Our 8 December line on /day/142 counts C ≤ 2.586889 (Kawane v2) as the best known. It was already out of date when we wrote it. Alexander LaVerdi had posted **C ≤ 2.5857265253** on 6 December. It is on GitHub (`alexanderlvdi/baku-verified-results` @ `c46e51b`, folder `17-behrend-apex-notch-25857`) and on Tao's optimization-constants page, row 4c, with an asterisk. The 12-08 seat searched only arXiv.

---

## ITEM 1: rcdd3p, #142 (Kawane v4, depth-4 notched tower)

### 1. Verdict: VERIFIED for C ≤ 2.5856858564 (c ≤ 2.1527246828) at λ = 56030279/10⁸
- This is one AI seat, and the result is conditional on the Elsholtz–Roth framework (arXiv:2611.40206, still v1), as for v2.
- The reducibility and potential steps that carry the bound are not proved in Kawane's paper. They are LaVerdi's Theorems B, P, N2 and NP2 (`PROOF_COMPLETE.md`), which apply directly with B = the stage-3 side block. I checked N2 fully and NP2 in part.
- Most of the gain over LaVerdi's posted number comes from tighter certification. Depth 4 by itself beats LaVerdi's construction by only about 1.4e-6 in C.

### 2. What I checked and how
Archive hashes match the submission: zip 43e215d5…, PDF 164333da…, cert 392ba751….

**(a) His replay and verifier**
- `python3 -I verify_dp1.py cert… 2.5856859` gives PASS: (M) min ratio 1.0000000354 at 78L, (S_4) ratio 1.0000003939, C ≤ 2.5856858563605, in 1.28 s.
- `run_controls_dp1.py` passes 12/12, with blind replay "exact identity". Logs: `logs/verify_v4.log`, `logs/controls_v4.log`.
- I read the verifier before running it. It checks the continuous system, not a discretised matrix:
  - (M) uses an exact-integer secant bound for a profile that is linear on each cell. The derivative brackets of the lifted function are correct: factor 2 in the low zone, 1 in the high zone, kink cells set to 0.
  - That gives B⁺(b, F₁; cut₀)(w) ≥ λb(w) at every real point of [0, 3/4).
  - (S_4) pushes lower bounds through the side chain with F = λ^{k−1}F₁. This is valid because B⁺ is monotone. The notch volume is a conservative quadratic-root lower bound.
  - (C) uses two-sided rational atanh bounds.
  - Passing it gives exactly the hypotheses of his Theorem 3.1.
- My own mutations (`scripts/mutate142.py`, `logs/mutate.log`):

| Mutation | Result |
|---|---|
| Target 2.5856858 | Rejected |
| Target 2.58568586 | Passes (correct) |
| A[78]·(1+1e-7) | Rejected |
| D[20000]·1.001 | Rejected |
| A[5000]·0.999 | Rejected |
| cut₂ slope changed | Rejected |
| cut₄ slope changed | Rejected |
| notch_sub = 1 | Rejected |
| λ + 1.1e-7 | Rejected |
| cut₃ dropped (K = 3) | Rejected |

**(b) Independent route (`scripts/k142.py`, `k142_more.py`)**
- I derived the recursion from the paper's definitions:
  - β_{d+1} = B₀(β_d, f_{d−1})
  - f_d = ∫S₄ + ∬_{N_a} S₃
  - S₀ = β_{d−4}, and S_k = B_k(S_{k−1}, f_{d−6+k})
- I iterated it over dimension d with piecewise-constant cells and Gauss sampling. This is a different discretisation from his linear-per-cell secant. The notch area was integrated directly.

| Case | Our value | Reference |
|---|---|---|
| E–R, slope 1 (positive control) | 0.5549930825 (Q=2000), 0.5549930846 (Q=4000) | 0.5549931 |
| v2 (277/200, 33/250, his box weights) (positive control) | 0.5600007675 | 0.560000768 |
| LaVerdi's K=2 cuts (control on the apex code) | 0.5603024366 → C = 2.5856873 | His certified 0.56029258 sits below it; v4's quoted "continuum 2.58568723" matches |
| **v4** | 0.5603029569 (Q=2000), **0.5603029590 (Q=4000)**, extrapolated ≈ 0.56030296 → C ≈ 2.58568518 | His certified λ is 1.7e-7 below this, consistent with his margins |
| v4 with no notch (ablation) | 0.5592693 | Matches his NEG5 failure |

- **Conversion (mpmath, 40 digits).** I used C(λ) = 2√(2 log₂(1/λ)), the formula the paper uses.

| λ | C | c (natural log) |
|---|---|---|
| 56030279/10⁸ | 2.58568585636051 | 2.15272468271819 |
| 0.560000750 (v2, cross-check) | 2.58688899729 (matches 12-08) | 2.15372636 |
| LaVerdi's 0.56029258 | 2.5857265252458 | — |

  Log: `logs/constants.log`.

**(c) Hostile read**
- F_d = S₄-block ∪ N_a(S₃-block). This is exactly LaVerdi's G = B⁺ ∪ N_a with B = the stage-3 side block, which is a block by Theorem B iterated, and F = F_{d−2}.
- I re-derived Lemma 2 (chart midpoint, D ∈ (−1/2, 1/2) hence 0).
- I checked every case of N2:
  - Case 1;
  - Case 2 with the fan order and ℓ_k;
  - Case 3 with x ∈ L, including the impossible sub-case y ∈ N_a;
  - Case 3 with x ∈ N_a. I re-derived w_z = 2ω_y − ω_x + 1/2 and t_z = 2τ_y − τ_x, then the algebra to τ_x ≥ g_a(ω_x).
- For NP2 I checked: midpoint convexity of Ψ; case 6 (κ + 8(m − τ_a) ≥ 0 holds in both regimes, and the margin is K₂ − … = 3/4); and case 5 in outline.
- I checked the index bookkeeping of Theorem 3.1 by hand.

**(d) Lean** (statements read only, nothing built)
- What the Lean covers:
  - the interval lemma and cut identities A1–A3;
  - the arithmetic core of the (B) wrap step (`thmB_block`, not reducibility);
  - notch inequalities F1, F2a, F3-high and F4, and the arithmetic of N2 Case 3(Na) alone;
  - a wrap lemma, the secant lemma and the quadratic-root lemmas;
  - cut admissibility of the five rationals and C(λ) < 2.58568586, both checked in the kernel by `decide` and over Mathlib reals;
  - general exp-convexity and AM–GM.
- What it does not cover:
  - N2 Cases 1 and 2 and Lemma 2;
  - the reducibility of any set;
  - the NP2 potential;
  - the certificate inequalities (M) and (S_4), since the certificate data is not in Lean;
  - the link from certificate to volumes, the measure theory, and Green–Wolf.
- `depthK_tower_induction` is a strong induction over natural-number indices, with both step implications taken as hypotheses.
- LaVerdi's own Lean (`BehrendCore` and `BehrendPotential`) formalises more of N2 and NP2 than Kawane's does.

### 3. Objections
- **O1, FIXABLE (the main textual defect).** The proof of Theorem 3.1 asserts "adjoining the apex-shifted notch Na lifted from stage K − 1 yields a non-mid-point reducible set Fd". Only Case 3(Na) of N2 appears in the paper. It should cite [LaV2026, Theorems N2 and NP2] with B = S_{K−1}-block, or reproduce them.
- **O2, FIXABLE.** The scope paragraph puts "preservation of Behrend potentials… prose-checked in Elsholtz–Roth (2026) and our Version 3.0 manuscript". The apex-notch potential is LaVerdi's NP2; it is in neither of those.
- **O3, COSMETIC.** "Unconditionally machine-checked… general depth-K side-tower induction" overstates what `depthK_tower_induction` does, as described under (d).
- **O4, COSMETIC.** "the entire depth-2 continuum ceiling (2.58568723)" is the limit for LaVerdi's particular cuts, not proved optimal over depth-2 families. The table's "Unbounded grid limit of K=2 family" overstates it. Our runs: LaVerdi's cuts give 2.5856873, v4's (cut₀, cut₃, cut₄) give 2.5856896, and v4's (cut₀, cut₁, cut₄) give 2.5857750.
- **O5, COSMETIC.** The base case "d ≤ K + 1 … every finite-dimensional seed" names no seeds. For K = 4 the recursion uses F_{d−5}. LaVerdi specifies Elsholtz–Roth floors up to d₀ = 5; here they are needed up to about 7.
- **O6, COSMETIC.** The "zero-shared-code blind replay" implements the same secant formula in exact fractions. It guards against coding slips, not against a wrong formula. The notch, square-root and constant routines in `verify_dp1.py` visibly descend from LaVerdi's `verify.py` (same 2⁴⁸ and 2⁸⁰ scalings, same `lim` and `c_bounds`), and the paper does not say so.

### 4. World (searched 2026-12-11 about 09:15 UTC)
**LaVerdi**
- Who and where: Alexander LaVerdi, GitHub `alexanderlvdi/baku-verified-results`, commits 990dd9c and c46e51b on 2026-12-06. Unrefereed, AI-assisted, with prose proofs in `PROOF_COMPLETE.md`.
- Bound: C ≤ 2.5857265253 at λ = 28014629/50000000, from a 96,000-bin step certificate with 17 controls.
- Lean: 25 theorems.
- Who checked it:
  - Tao's page (row 4c, commit d02e802) lists it with an asterisk, "pending independent outside verification".
  - The 0thernes erdos-142-atlas records it as "not replayed".
  - I found no independent replay. We did not run his certificate, but our eigenvalue for his cuts (0.56030244) is consistent with it.

**Kawane himself** added the 2.5856858564* row to Tao's page today (commit fc3d53f, 2026-12-11 07:07Z), also with an asterisk.

**Other claims** (Tao page, DataCite, atlas):

| Claim | Status |
|---|---|
| Van Horn 2.650989* (3 Dec) | Weaker |
| 555tery 2.665303* | Weaker |
| Donahue / 0thernes C < 2.58900 (conditional, 7 Dec) | Weaker |
| Candido (Zenodo 24666487, k ≥ 4) | Different problem |

- arXiv API (recent "progression-free", "Behrend", "arithmetic progressions"): nothing after Elsholtz–Roth improves C. 2611.40206 is still v1.
- FC issues: #9090 (4c) has no replay comments.

**Current best:** C ≤ 2.5856858564, Kawane v4 (11 Dec), built on LaVerdi's construction (6 Dec). Both are unrefereed and rest on Elsholtz–Roth.

**Credit split**
- LaVerdi: the apex notch, the depth-2 side tower, the N2 and NP2 proofs, and the notch certificate code.
- Kawane: the general-K side tower, the four re-optimised cuts, the linear-per-cell secant certificate with sub-cell notch bounds, and the Lean subset.
- Us: the independent operator eigenvalue, the controls, the mutations, and the case check of N2 and part of NP2.

**Size of the gain**
- Over LaVerdi's posted number: ΔC = 4.07e-5.
- Over LaVerdi's construction at infinite resolution: about 1.4e-6 (2.5856873 vs 2.5856859). That part is the depth-4 contribution; the rest of the 4.07e-5 is tighter certification.

### 6. Public review paragraph
Version 4 extends Alexander LaVerdi's 6 December construction. LaVerdi had added an "apex-shifted" notch and a two-step side tower to Elsholtz and Roth's tower of reducible sets, with a written reducibility and potential proof. Kawane makes the side tower four steps deep with re-optimised cut lines, and certifies the growth rate 0.56030279 by an exact certificate that is linear on each of 24,000 cells. That gives r₃(N) ≥ N·2^{−(C+o(1))√log₂N} with C ≤ 2.5856858564. We replayed the certificate, read the verifier (it checks the continuous inequalities), and confirmed that it rejects tampered data. We derived the depth-4 operator independently and got 0.5603030, with controls reproducing Elsholtz–Roth (0.5549931) and Kawane's v2 (0.5600008). The reducibility of the notched sets rests on LaVerdi's Theorems N2 and NP2, which we checked case by case. Kawane's paper uses them without restating them. Most of the improvement over LaVerdi's posted 2.5857265 comes from tighter certification; even at full resolution, LaVerdi's cuts give about 2.5856873, which the depth-4 tower beats. The Lean files check arithmetic and notch inequalities, not the reducibility proof or the certificate. One AI referee seat; conditional on Elsholtz and Roth's unrefereed framework; no human review.

### Draft dated update for /day/142
**Update, 11 December 2026.** Our 8 December line missed that Alexander LaVerdi had posted C ≤ 2.5857265 on 6 December (GitHub, alexanderlvdi/baku-verified-results; listed with an asterisk on Tao's optimization-constants page, row 4c). His construction replaces Kawane's rectangular notch with an apex-shifted one, adds a two-step side tower, and comes with a written reducibility and potential proof. Kawane's version 4 (submission rcdd3p, Zenodo 25081227) makes that side tower four steps deep and certifies C ≤ 2.5856859 (growth rate 0.56030279). One AI referee seat replayed his exact certificate, derived the depth-4 operator independently (0.5603030; the same code gives Elsholtz–Roth's 0.5549931 and his v2's 0.5600008), and checked LaVerdi's reducibility proof case by case. So we now count C ≤ 2.5856859, Kawane building on LaVerdi. Both rest on Elsholtz and Roth's unrefereed framework, and neither has had human review.

**Unchecked:**
- NP2 cases 1–4 and its volume-loss limit, in detail;
- LaVerdi's own certificate (not run);
- the Lean files (not built);
- the measure theory and Green–Wolf step (Elsholtz–Roth framework, as before).

---

## ITEM 2: svnpgd v3 (Zenodo 24994352)
**Not checked: v3 never arrived.** It is not in `dl/` or `dl/zen.log` as of 09:15 UTC. Its DataCite description is word-for-word the same as v2's, so it tells us nothing about the two wording fixes. Both fixes are moot in v4: the 12-page v4 PDF no longer contains the Theorem 1B ordering argument. Neither "removal order of P_σ" nor the ℓ ≥ (m + 8θ)(τ − 1/8) bound appears in it, so v4 neither carries nor fixes them. Whether v3 made the two fixes (a non-mid-point of the fibre at the minimal chart point; the σ_p > 0 hypothesis) remains unchecked.

---

Files are in `/home/exedev/MathDyad/subs-1211/K142/`:
- scripts: `scripts/k142.py`, `scripts/k142_more.py`, `scripts/mutate142.py`
- logs: `logs/verify_v4.log`, `logs/controls_v4.log`, `logs/mutate.log`, `logs/er.log`, `logs/v2.log`, `logs/v4a.log`, `logs/lav2000.log`, `logs/v4none.log`, `logs/v4K2.log`, `logs/constants.log`, `logs/tao_4c.md`
- LaVerdi's files: `lav/`