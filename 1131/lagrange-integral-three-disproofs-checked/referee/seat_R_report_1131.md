## 1. #1131: 6wt3nm, Rohan Arun

### 1.1 Verdict
**VERIFIED (correct, independent; not first).** His explicit node family does give n(2 − I) → 3 − (73/24)·arctan(3/4) ≈ 1.0426841, which is above 1, so the conjecture that the minimum is 2 − (1 + o(1))/n is false.
- The answer was already established by seanm27lol's Lean-checked proof (23 July 2026, Formal Conjectures PR #4585).
- Gill–Bu–Yi (arXiv:2612.04889v1, 3 December 2026) proved the sharp constant.
- His "full unconditional resolution" framing overclaims: he refutes the 1 + o(1) form but does not find the right constant.

### 1.2 What I checked and how

**Step 1 (where the roots are)**
- I re-derived the recurrence eliminations, the bound |1 − ((2n−3)/(n−2))·y²| ≤ (n−1)/(n−2), and the ratio bound ≤ 50/243 by hand. They are correct.
- Interlacing gives n − 2 interior sign changes, and ±1 are roots, so all n roots are real and simple and lie in [−1, 1], including ±1.
- My script `scripts/r1131_identity.py` asserts a strict sign change of ω_n between consecutive zeros of P_{n−1}. It passed for every n from 5 to 14 at β = 1/9, 0.05, 0.2 and 0.

**Step 2 (the identity 2 − I = C₀S₀ + C₂S₂)**
- I tested it at 60 digits: Gauss–Legendre with n + 2 points (exact for this degree), Lagrange products evaluated directly, and S₀, S₂ computed from ω′.
- Worst residual over n = 5–14 and β ∈ {1/9, 0.05, 0.2}: 1.4·10⁻⁶⁰.
- Negative control: scaling C₂ by 0.9 produces a mismatch of 1.6·10⁻³ to 2.4·10⁻².
- Positive control: at β = 0, 2 − I equals 2/(2n − 1) to 4·10⁻⁶¹.
- SymPy factorisation: C₀(m+5, 1/9) = 2(92m³ + 806m² + 2128m + 1639)/(81(m+2)(m+3)(m+4)(m+5)), which matches his formula.
- The arctangent bound 3363/5120 and the value 41047/40960 are exact.
- Log: `logs/r1131_identity.log`.

**Step 3 and the limit (large n)**
- Script `scripts/r1131_large.py`, log `logs/r1131_large.log`. Nodes were found by brentq inside his Step-1 brackets.

| n | n(2 − I) | Richardson extrapolation |
|---|---|---|
| 100 | 1.04760449 | |
| 200 | 1.04514310 | 1.04268172 |
| 400 | 1.04391329 | 1.04268347 |
| 800 | 1.04329862 | 1.04268396 |
| 1,600 | 1.04299135 | 1.04268408 |
| 3,200 | 1.04283773 | 1.04268412 |

- His claimed limit is c(1/9) = 1.04268413, so the extrapolation agrees to about 1 part in 10⁸. His lower bound is in fact the exact limit, and all tested finite-n values lie above it.
- Controls in the same run:
  - Lobatto nodes give n(2 − I) = 2n/(2n − 1) exactly at n = 100 and 400.
  - The Gill–Bu–Yi optimal family at n = 400 gives 1.094387, a different value from his constant, so the instrument can tell node families apart.

**Step 3 written argument**
- I re-derived Darboux's formula for ω and dω/dθ, using R² = 1 + 2β·cos 2θ + β², the formula for φ, and the bound |φ′| ≤ 2β/(1 − β) = 1/4.
- I also re-derived 1/ω′² = (π/n)·sin θ/(8R²)·(1 + O(1/n)), the closed forms for S₀* and S₂*, and the combination c(β) = 3 − 2(1 − β + β²)T(β)/(1 − β). All are correct.
- Dropping the endpoint regions is a valid lower bound: every term is positive and C₀, C₂ > 0.

**seanm27lol's Lean proof**
- The repository is cloned at commit 31574ac, Lean v4.28.0, 3,880 lines; I read it but did not build it.
- An escape-hatch grep found no `sorry`, `admit`, `axiom`, `unsafe`, `native_decide`, `implemented_by` or `extern`.
- The definitions in `Definitions.lean` (Admissible, functional, values, M as an infimum, scaledDefect(n) = (n+1)(2 − M(n+1))) match the PR's Formal Conjectures statement on every line I compared.
- `Main.lean` proves `¬ Tendsto scaledDefect atTop (nhds 1)` via the explicit bound functional ≤ 2 − 107/(105N) + 118/N² for N ≥ 6, and the eventual bound 106/105 for N ≥ 24780.
- CI: the "Lean proof" workflow (`lake --wfail build` plus an escape scan) succeeded on 31574acf (run 30019906410, 2026-07-23). The "Formal Conjectures integration" workflow succeeded (run 31459819396, 2026-08-11, on d1cb767).
- PR #4585 is still open and unmerged, last updated 2026-12-01. Reviewer bocowgill approved it on 2026-10-09 and states he independently compiled the proof with Lean and Mathlib v4.28.0 and found only the standard axioms. An earlier changes-requested review from danielchin was addressed.
- Notes: `logs/pr4585.json`, `logs/fc1131_pr.lean`.

**Rohan's Lean file**
- I read `lean1131/Erdos1131.lean`.
- It contains only integer identities and inequalities (proved with `grind`, `omega` and `decide`).
- Nothing in it mentions Legendre polynomials, nodes or I. "step2_lemma21_s0_cancellation" is a ring identity between two expanded forms. I did not build it.

### 1.3 Objections, graded

1. **Derivative asymptotics in Step 3 (FIXABLE).** He writes "and via d/dθ P_m(cos θ) = −(m/sin θ)(P_{m−1}(cos θ) − cos θ P_m(cos θ)), d/dθ P_m(cos θ) = −m√(2/(πm sin θ)) sin(...) + O_ε(m^{−1/2})". This is correct, but the uniform O(m^{−1/2}) error needs one more paragraph: Darboux for both P_m and P_{m−1}, the prefactor change √(1/(m−1)) − √(1/m) = O(m^{−3/2}) times m, and sin θ ≥ sin ε.
2. **Riemann-sum step (FIXABLE).** He writes "These disjoint intervals partition [ε + O(n⁻¹), π − ε − O(n⁻¹)] … passing to the Riemann-sum limit". He should say that one root per interval is selected (allowed because all terms are positive), that interval widths are π/(n − ½ − φ′(ξ)) = (π/n)(1 + O(1/n)), and that the integrand is uniformly continuous on [ε, π − ε]. The conclusion is right, and the numbers above show nothing is lost at the endpoints.
3. **"Full unconditional resolution" (COSMETIC for the mathematics, serious for framing).** The phrase "full unconditional resolution of the 2 − (1+o(1))/n conjecture" overstates the result. It disproves the 1 + o(1) form and gives one constant, 1.0427. The minimum's constant is c* ≈ 1.0942 (Gill–Bu–Yi).
4. **Priority (serious framing issue).** The submission (13:40Z, 4 December) cites neither seanm27lol nor Gill–Bu–Yi. His v1.0.1 commit 24 minutes later credits Gill–Bu–Yi but still omits seanm27lol's July Lean disproof, which Gill–Bu–Yi themselves cite as [26].
5. **"15-theorem zero-sorry Lean formalization of the algebraic/rational core" (COSMETIC).** It certifies standalone integer arithmetic, not any statement about I or the nodes. It also cannot be checked against a statement: it states nothing about Formal Conjectures' `erdos_1131`.
6. **Effectivity (COSMETIC).** "for all sufficiently large n" gives no threshold. seanm27lol's is explicit (N ≥ 24780).
7. **Unchecked:** the citation number "Szegő Theorem 8.21.2"; whether his family is a special case of Gill–Bu–Yi Theorem 1.6(a) (generalised-Jacobi Lobatto nodes); his `verify_1131.py`.

### 1.4 Novelty and the wider literature (searched 2026-12-05)

**Timeline of results on this question**
1. **Brutman & Toledano, Comput. Math. Appl. 34(12) (1997) 37–47.** Numerical extrapolation gave c₁ = 1.094219…, which already indicated the answer is no. This is as reported by Gill–Bu–Yi; I did not read Brutman–Toledano.
2. **R. Zeraoulia, Preprints.org, doi:10.20944/preprints202601.0875.v1, 15 January 2026.**
   - Only v1 exists: Crossref resolves v1, and the .v2/.v3 DOIs do not resolve. DataCite has no record. I read the abstract only, not the full text.
   - Claims: minimisers equidistribute in the arcsine measure, and a sharp O(1/n) lower bound improving ESVV.
   - Conditional on an "endpoint universality" conjecture (its Conjecture 5.1), it claims inf I = 2 − c/n + o(1/n) with an Airy-kernel constant.
   - The abstract also says the Legendre-integral (Lobatto) nodes are asymptotically optimal. That sits badly with the now-proven c* > 1.
3. **seanm27lol, 23 July 2026.** Lean disproof using the nodes of T_{N+1} − (1/6)T_{N−1}, giving 106/105. Gill–Bu–Yi compute the true limit for this family as Λ[w] = 1.05550…; our main seat's numerics (1.0527 at n = 160, increasing) are consistent.
4. **Gill, Bu, Yi, arXiv:2612.04889v1, 3 December 2026 (168 pages).** They prove min I = 2 − (c* + o(1))/n with c* = Γ(1/4)⁴/(16π²) = 1.0942198…, and min I > 2 − 5/n for n ≥ 3. The extremal nodes are the Gauss–Lobatto nodes of the weight (1 − x²)^{1/4}, i.e. ±1 together with the zeros of P^{(5/4,5/4)}_{n−2}. They acknowledge AI assistance (Claude). PDF saved at `dl/gby/gby.pdf`.
5. **Rohan, 4 December 2026.**

**(c) Is the ESVV conjecture really disproved?** Yes.
- The conjecture says n(2 − min I) → 1.
- Since min I ≤ I(any admissible nodes), any family with liminf n(2 − I) > 1 contradicts it.
- A constant above 1 is consistent with ESVV's bounds, which only confine n(2 − min I) between 2n/(2n − 1) and O((log n)²).
- Formal Conjectures' statement `answer(False) ↔ Tendsto scaledDefect atTop (nhds 1)` is refuted by any of the three proofs.

**(d) Our own numerics are not new.**
- Our main seat's local optimum (≈ 1.0942–1.0943, best Jacobi parameter a → 5/4) is exactly Gill–Bu–Yi's extremal family and constant, and the 1997 numerical value.

**What Rohan adds:** a short, elementary, correct proof with a different explicit family (a three-term Legendre perturbation).

### 1.5 Reply draft to the submitter
Thank you for #1131. We checked your proof and it holds. We re-derived Step 1 and confirmed the identity 2 − I = C₀S₀ + C₂S₂ to 60 digits for n = 5–14 at several β. We computed n(2 − I) for your nodes up to n = 3,200; extrapolation gives 1.04268412 against your c(1/9) = 1.04268413, so your lower bound is in fact the exact limit. Two places in Step 3 need a few more lines: the uniform error for dω/dθ, and the Riemann-sum passage with one root per interval. Both are routine. On priority, this answer was not new by 4 December. seanm27lol posted a complete, CI-checked Lean disproof with the nodes of T_{N+1} − (1/6)T_{N−1} on 23 July 2026 (Formal Conjectures PR #4585, approved in October). Gill, Bu and Yi (arXiv:2612.04889, 3 December) then proved the sharp constant Γ(1/4)⁴/(16π²) ≈ 1.0942. Your v1.0.1 credits Gill–Bu–Yi but not the July Lean proof; please add it, and drop "full resolution" from the title. Your Lean file proves integer arithmetic, not a statement about the nodes or I, so it should not be described as formalising the core. As a short elementary disproof with a new explicit family, it is a nice companion to those papers.

### 1.6 Public review paragraph
Rohan Arun takes as nodes the zeros of P_n − (8/9)P_{n−2} − (1/9)P_{n−4}, which include ±1, and shows the scaled defect n(2 − I) tends to at least 3 − (73/24)·arctan(3/4) ≈ 1.0427. That is above 1, so the conjectured form 2 − (1 + o(1))/n fails. We checked the root count, confirmed his exact two-sum identity to 60 digits, and computed the defect up to 3,200 nodes; it decreases to 1.042684, his constant, so the estimate is sharp for this family. Two analytic steps (uniform derivative asymptotics and the Riemann sum) are compressed but correct in substance. The result is not first. A machine-checked Lean disproof using Chebyshev-type nodes was posted by GitHub user seanm27lol on 23 July 2026 and linked from Formal Conjectures pull request 4585. On 3 December, Gill, Bu and Yi (arXiv:2612.04889) determined the exact constant Γ(1/4)⁴/(16π²) ≈ 1.0942, attained by the Gauss–Lobatto nodes of the weight (1 − x²)^{1/4}; Brutman and Toledano had found it numerically in 1997. The Lean file accompanying this submission checks integer arithmetic only. Verdict: verified, not new.

---

## 2. #561: c4antn, Rohan Arun
