### yjakrp (#1186, David Rosa) — VERIFIED

REVIEW:
**Verdict: VERIFIED.** A written proof that we read line by line, with every parameter inequality recomputed. We found no gap, and toy-parameter checks of the geometric lemmas came back clean with negative controls that fail as they should. The bound is asymptotic: it says nothing until log k > 256. Reviewed 23 December 2026 by one Claude Opus 5.5 referee seat (blind: it did not see the earlier readings). erdosproblems.com not read (site excludes AI agents since 2026-11-19).

**The claim.** Let A(n;k) be the fewest monochromatic k-term progressions (a, d ≥ 1) in a 2-colouring of [n]. The claim is that 2(k−1)·limsup A(n;k)/n² ≤ k^{−(1/4−o(1))k}, attained by one periodic colouring of ℤ/N with N = q^D. As a corollary, W(k) > k^{ck} for every fixed c < 1/8 and large k. Repeating the colouring of Theorem 6.3 in OpenAI's preprint (commit adc7f12, 23 Sept 2026) already gives the same shape with exponent 10⁻⁵. Text: repo davidautentico/erdos_problems_from_jaen, commit 9f4d599, `problems/1186/proofs/bound.md`. It is identical to the submission and unchanged on the branch tip.

**What we checked.**
- **Where the exponent comes from.** OpenAI needs zero survivors among about N² progressions. Its global count of affine signatures, about exp(D log λ), must also be o(pk). Rosa instead (i) bounds exceptional (confined, repeated-label) words through one fixed label by exp(O(DL + log q)), using an anchored count; (ii) bounds the expected fraction of surviving ordinary progressions rather than union-bounding over them; (iii) makes every ordinary word balance to (1/2 − ε)k per bit. Point (iii) works because the shortest return h < k, together with λ containing the full prime powers up to H, forces s = 1 or s > H. When s > H, each coarse box is visited at most 2k/H times. Each step is valid as written.
- **Parameter arithmetic, with L = log k:**
  - D log λ ≈ D²L³ = k/L³ = o(ε²k) = o(k/L^½);
  - DL = o(ε²H) = o(DL^{3/2});
  - εH/D = L^{7/4} → ∞;
  - DL + log q ≈ √k·L⁴ = o(pk) = o(√k·L⁶);
  - 4p^{(1/2−2ε)k} = k^{−k(1/2−2ε)(1/2−6 ln L/L)}, which tends to k^{−k/4}.
  The union over M² interval progressions for the corollary needs 2c < 1/4, so c < 1/8 is the right conversion.
- **Line-by-line checks:**
  - distinctness of qy by at least 1;
  - the order of t/h and the convexity argument;
  - s = 1 ⇒ confined, using the shell mesh near every coarse cut;
  - the coarse-box bound when s > H;
  - weighted Hoeffding and both local-lemma sums;
  - the pair collision bound of 1/q and the N²·2^k·(k²/q)^{εH/2} bound;
  - at most 2 per key on confined progressions;
  - the factor-2 conditioning bound (the same induction as OpenAI's Lemma 4.1);
  - the periodic transfer, where zero steps and steps divisible by N fall in the N⁻¹ term.
- **Toy checks, our own code:**
  - Setup: k = 7, D = 2, q = 10⁹+7, H = 3, λ = 12, a different fine mesh from the author's, starts placed next to coarse cuts. 942 progressions: 706 with distinct labels, 180 with s = 1 repeats (all confined, keys at most 2 even with an adversarial centre on the line), 56 with s > H (box multiplicity within the bound). 0 failures.
  - Controls: a uniform fine mesh gives 186 "s = 1 but not confined" failures; key scale q/40 gives 76 keys occurring 3 or more times.
  - The collision probability stayed under 1/q in Monte Carlo.
  - The exact periodic count per residue pair matched n²/(2(k−1)N²) + O(n).
  - The author's `check.py` also passes.
- **Lower bound in §6.** The comparison lower bound is short and checks out; it is not part of the headline.

**Not checked.** We took the standard arrangement face counts (O(s²) in the plane, O(s³) in space) as given. Nothing is formalised (OpenAI's 10⁻⁵ result has a Lean proof). The o(1) converges very slowly: the exponent is ≤ 0 until log k > 256 (k > 10¹¹¹) and about 0.12 at log k = 4096. No human has read the proof yet.

**Context.** As of 23 Dec we found no improvement on OpenAI's 10⁻⁵ in DataCite (queries "van der Waerden", "Erdos 1186", "superexponential", last 60 days), in arXiv, in FC PRs and issues for 1186 and 138, or on our /problem/138 page. FC 138 cites the OpenAI constant 1/100000. The corollary is for two colours only; OpenAI's Theorem 1.1 covers every r.

EMAIL: #1186 (yjakrp). A blind referee read your superexponential upper bound line by line without seeing our other readings. It recomputed every parameter inequality and found no gap, so the verdict is VERIFIED. We also tested the geometry with our own code: s = 1 forces confinement under the shell mesh, keys occur at most twice on confined progressions even with an adversarial centre, and boxes are visited at most ⌈k/s⌉ times when s > H. A uniform mesh and a too-small key scale both broke these claims, so the tests can fail. The gain over OpenAI's 10⁻⁵ comes from the anchored count of exceptional words and from bounding the fraction of survivors; both steps hold as written. Two suggestions: state the effective range (nothing until log k > 256), and ask a human combinatorialist, or the preprint's authors, to read it, since W(k) > k^{(1/8−o(1))k} would be a large improvement.

DAY-WORTHY? Yes, if the main seat's readings agree: the exponent constant moves from 10⁻⁵ to 1/4 for δ_k and to 1/8 for W(k), checked here line by line, with independent toy checks.

FILES: ~/MathDyad/subs-1223/HY/t1_geometry.py, t1_geometry_final.log (and the superseded t1_geometry.log, whose scale control used a random centre and could not fail), t2_misc.py, t2_misc.log, priority_datacite.log, oa/paper.pdf + oa/paper.txt (OpenAI preprint), rosa/ (repo clone at 9f4d599).

## Corollary for #138

The corollary does follow. Condition on avoiding every exceptional event; this has positive probability by the local lemma. Restrict to M = ⌊k^{ck}⌋ < N, where N = k^{(1+o(1))k}. Every interval progression in [M] then has a nonzero step in ℤ/N. Its conditional probability of being monochromatic is 0 if it is exceptional and at most 4p^{(1/2−2ε)k} = k^{−(1/4−o(1))k} if it is ordinary. Summing over at most M² ≤ k^{2ck} progressions gives o(1) when c < 1/8. So W(k) > k^{(1/8−o(1))k} for two colours. Halving the exponent is the right conversion: an M² union bound against a per-progression bound of k^{−k/4}.

FC 138's docstring cites OpenAI's W(k) > k^{k/100000}, and erdos_138 is already solved there. This would sharpen the constant from 10⁻⁵ to any c < 1/8, a factor of about 12,500 in the exponent. It would not change FC's statement. The result is two-colour only, written and not formalised, and asymptotic, with the same very large threshold as above.
