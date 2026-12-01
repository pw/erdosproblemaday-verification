**Referee report: submission 9v2bpx, Erdős #954 (Rosen's sequence)**
Seat: A954, hostile referee. Model: Claude Opus 5.5 (`claude-opus-5-5`). Date: 2026-11-30. I fetched nothing from erdosproblems.com, ran no Lean builds and spawned no sub-agents.

## 1. Verdict

**PARTIAL.** The Lean kernel replay and axiom check are pending the main seat's build. When I finished, `/tmp/e1130/build954.log` showed only the Mathlib cache step (rc=0, 09:06Z).

All five Lean statements say what the prose says, on Formal Conjectures' own `rosen` and `solutionCount`. None is vacuous. I hand-checked the ideas behind items 1 and 4. For items 2 and 3 I checked how the exponents arise. Item 5 holds up numerically, with controls. Items 2 and 3 are conditional, so nothing here settles #954 or its weak form. Their critique of our report is correct.

## 2. What I checked and how

Scratch dir: `~/MathDyad/subs-1130/A954/` (`scripts/`, `logs/`, `dl/`, `their/`).

**Statement fidelity.** I read the FC file at commit 9097e2f; it is identical to the copy in `~/.cache/erdos-sources`. The submitter's `Rosen954/` is identical to the build copy in `/tmp/e1130`. Their `OMAReductions` file is byte-identical to upstream `lefttosolve2/open-math-agents` `reductions/Erdos954.erdos_954.variants.upper.R1.lean`. A grep for `sorry`, `axiom`, `native_decide`, `implemented_by`, `extern`, `opaque` and `macro` found nothing; the only options set are two `maxHeartbeats` lines.

1. **Item 1.** `Check.lean`: `theorem limsup_bound : ∀ᶠ x : ℕ in Filter.atTop, (solutionCount x : ℝ) ≤ 1.95 * x`. In words: there is an N with R(x) ≤ (195/100)·x for every integer x ≥ N, with x cast to ℝ. This is stronger than a limsup bound, and it is exactly the prose "R(x)≤1.95x for all large x". The proof takes N = rosen(10^28).
2. **Item 2.** `Check2.lean`: `gap_criterion (δ:ℝ) (hδ:0<δ) (h : ∃ᶠ k in atTop, (rosen k:ℝ)^(5/8+δ) ≤ (rosen (k+1):ℝ) - rosen k) : ¬ (∀ ε > 0, (fun x ↦ (solutionCount x:ℝ) - x) =O[atTop] (fun x ↦ (x:ℝ)^((1:ℝ)/4+ε)))`.
   - The subtraction is done in ℝ, so there is no ℕ truncation.
   - `5/8` sits next to a real δ, so it is the real 0.625, not ℕ division.
   - The conclusion is literally the negation of FC's `erdos_954` statement.
   - "Infinitely many k" is `∃ᶠ`. This matches the prose.
3. **Item 3.** `Check.lean` `criterion`: for infinitely many X, X^(1/2+δ) is at most the number of pairs (p1, p2) of terms ≤ X with p1 < p2 and p2 − p1 ≤ √X. The ℕ subtraction is safe because p1 < p2. The count includes the term 0, which is negligible. The conclusion is the same negation as item 2. This matches the prose.
4. **Item 4.** `Gaps.lean`: `not_upper_iff : ¬ (type_of% @Erdos954.erdos_954.variants.upper) ↔ ∃ δ:ℝ, 0<δ ∧ ∃ᶠ k in atTop, (1+δ)*(rosen k:ℝ) ≤ rosen (k+1)`.
   - `type_of%` pulls in only the type of FC's sorried theorem, not its proof. Whether `sorryAx` stays out is for the main seat's axiom print to confirm.
   - By hand: the "no big gaps ⇒ weak form" direction is trivial, since R(x) ≤ a_{m+1} − 1 for x in [a_m, a_{m+1}). The other direction goes through f(z)² + f(z²) = 2/(1−z) + 2(1−z)H(z) and Karamata's theorem, giving A(x) ~ √(8x/π). The Lean follows Karamata's polynomial-approximation proof (`Lam`, `Tr_poly`, `gb`). Correct.
5. **Item 5.** `SumFree.lean` `main`: B = {0, 1, 7} ∪ {3⌊(π/24)(k+c)²⌋₊ + 1 : k ≥ 1}, with c = 5/2 + 1/(2√2). The theorem says no two positive elements of B sum to an element of B, and there is a C with |Nat.card{pairs in B, p.1 ≤ p.2, 1 ≤ p.2, p.1 + p.2 ≤ x} − x| ≤ C·x^(1/3)·log(x+2) for all x ≥ 1.
   - The `Nat.card` trap does not bite: the set is finite, and a 0 count would contradict the bound.
   - The proof uses C = 3·10^8.
   - Sum-freeness is free, because every positive element is ≡ 1 (mod 3).

**Mathematics.**

- **Item 1.** For y ∈ A, the pairs counted by the window sum (smaller entry b ≤ y − a, larger entry a > y − s) are disjoint from P(y−s) and contained in P(y). Since R(y) = y and R(y−s) ≥ y−s, there are at most s of them. When 2s ≤ y no pair has both entries in the window. So the window inequality holds.
- **How 1.95 arises.**
  - The weighted window inequality plus Abel summation, with 1/a(d) ≲ 1/√(2d), gives A(y) ≤ 1.002·(3√2 − 2)·√y = 2.247√y (they use 2.25), against #1152's 3√2.
  - Bound I: R(y+s) ≤ a(y)²/2 ≤ 2.5313y.
  - Bound II, when no term lies in (y, y+s] and s ≤ y/2: R(y+s) ≤ y + 2.19s + 1.42√(ys). Here 2.19 ≈ 1.002·(2.25·√2 − 1) and 1.42 ≈ 1.002²·√2.
  - The two bounds are split at s/y = 0.33. At t = 0.33, 1 + 2.19t + 1.42√t − 1.95(1+t) = −0.055. For t ≥ 0.2981, 2.5313 ≤ 1.95(1+t). Both checked.
  - The window inequality holds on every term y ≤ 10^6 for s ∈ {y/2, y/4, y/16, 1}: 0 violations, and the maximum of W − s is exactly 0. Negative control: the set of all integers 0..2000 gives 5,959 violations.
- **Item 2: 5/8 is exactly what this argument gives.** The proof compares f with U = √2(1−z)^(−1/2).
  - Choosing the branch of the square root needs |1−z|·|H(z)| ≲ |U|². With the pointwise bound |H| ≤ H(|z|) ≈ X^(5/4+ε), this forces the arc θ0 ≲ X^(−(1+a)/2), where a = 1/4 + ε.
  - The kernel S^j, of width 1/W, must fit inside the arc, and W ≤ g/(2j). So g ≳ X^((1+a)/2) = X^(5/8+ε/2).
  - The Parseval main term gives the same threshold, because θ0³·ΣE²ρ^(2n) ≈ X^((a−1)/2).
  - The hypothesis `hcond` of Lean's `core` is this condition.
- **Item 3.** `per_X` gives e^(−4)·√X·T ≤ 16X(log 2√X + 3/2) + 4C·X^(1+δ/2). So under the conjecture T(X) ≤ X^(1/2+o(1)), with the main term matching the smooth model's √X·log X. This is consistent.

**Numerics (my own route).** `scripts/heapgen.c` merges the pair sums through a k-way heap. It uses no r[x] histogram, unlike `table.cpp`, our wave7w code, or cubres.

- **Positive control:** its first 55 terms equal OEIS A390642 (fetched through the fetchlayer's Hetzner tier).
- **Every row of the 10^1..10^8 table reproduces:** A, last term, D, M and both maximizers. At 10^8 it gives R = 100,020,752 and M = 46,462 at 94,555,728–94,555,729. The SHA-256 of the term list ≤ 10^8 is `07a12f9f…dcd70`, as in our report.
- Their `table.cpp`, compiled in `their/`, gives identical rows (`their/table_out.txt`).
- At 10^9: A = 50,446, M = 224,037 at 889,342,892. To 2^31: M = 462,319.
- My first 83,968 terms, through 2,765,195,065, are byte-identical to cubres v1.2.0.
- Their M(X)/X^(1/4) and per-row exponent columns recompute exactly.

**Per-octave largest gaps** (`scripts/ana.c`, `logs/ana_cubres.txt`). Octaves 20 and 30 also come from my own generated terms; octaves 40 and 46 come from cubres' data.

| octave | largest gap | gap / a_k | log gap / log a_k |
|---|---|---|---|
| 2^20 | 27,845 | 0.01406 | 0.7059 |
| 2^30 | 11,583,545 | 0.00589 | 0.7601 |
| 2^40 | 7,170,561,505 | 0.00330 | 0.7989 |
| 2^46 (partial) | 299,712,984,412 | 0.00308 | 0.8204 |

All four rows match theirs. The gap exponent is at least 0.6656 in every octave from 8 to 46, and at least 0.70 from octave 19 on.

**Close-pair count for item 3** (new, mine). T(X) is the number of pairs of terms ≤ X at distance ≤ √X.

| X | T(X) | T/√X |
|---|---|---|
| 10^4 | 389 | 3.89 |
| 10^8 | 193,504 | 19.35 |
| 10^12 | 314,007,608 | 314.0 |
| 3.16·10^13 | 4,323,532,032 | 768.8 |

The local exponent is 0.768 from 10^12 to 10^13 and 0.743 from 10^13 to 3.16·10^13, well above 1/2.

**cubres/erdos-954-computations.**

- What it is: MIT code, CC0 data, released 2026-09-09/10.
- `terms_1e14.csv.gz` is 85,937,985 bytes. Both SHA-256 hashes (compressed `8914a11c…`, uncompressed `005471d9…`) match the manifest. It holds 15,956,975 terms.
- Their own manifest says `"full_exhaustive_audit_of_1e14_completed": false`. Interval enclosures certified 99.81% of positions and histogram scans covered the rest. Exhaustive cross-checks run only through 10^12.
- My two-pointer R(x), a different code path, reproduces E(10^14) = 2,410,556,886 and E = 7,374,280,256 at 97,529,985,405,572 and …576.
- Spot checks (`scripts/spot.c`): 30 random terms satisfy R(a) = a and R(a−1) = a−1, and 30 random x have E ≥ 0. Zero failures.
- Negative controls: deleting a_100 gives 39 failures; deleting a_5,000,000 gives 1. Shifting one term by +1 gives 0 failures. So these are consistency checks, not an audit.

**Item 5 numerics** (`scripts/genB.py` at 60 digits, `scripts/pairerr.c`; logs `pairerr_*.txt`).

- B has 50,462 elements ≤ 10^9. The closest any g(k) comes to an integer is 2.52·10^(−5), so the floors are safe.
- Sum-free: 0 violations among 50,461 positive elements.
- Checker controls:
  - B ∪ {8} is flagged at 8.
  - Rosen's terms ≤ 10^7 pass, and give max E = 6,093 at 9,720,575, matching the known value.
- Scan of every x ≤ 10^9: max |E_B| = 213, at 801,653,347. The maximum of |E_B|/(x^(1/3)·log(x+2)) is 0.5293, reached at x = 6. The maximum of |E_B|/x^(1/4) for x ≥ 100 is 1.273. So the bound with their C holds with an enormous margin, and B's real error looks like x^(1/4).
- Negative controls on the error bound:
  - Dropping the 1/(2√2) from c gives E(10^8) = −10,325 and |E|/x^(1/4) = 104: √x drift.
  - Replacing β = π/24 by π/24.05 gives E(10^8) = 208,354: linear drift.
  - These were checked to 10^8. The 10^9 run of the control scans was cut off by the harness time limit.

## 3. Objections

1. **FIXABLE (credit).** *"We found no earlier statement of items 2, 3 and 5, or of the constant in item 1."* #1152 (2026-11-28) already has two nearby disproof criteria, and the submission cites neither:
   - Theorem C: if D = O(x^θ) with θ < 1/2, then F(e^(−s)) − √(2/s) → −√2/4.
   - A "self-sum lemma": L terms in [b, b+H) give E(2b+2H) ≥ L(L+1)/2 − 2H.

   Items 2 and 3 are different and stronger where it matters. Item 3 sums over all windows in L² instead of needing one cluster. Item 2 works on an arc of the circle instead of the real axis. #1152 should still be named as the closest prior criteria. It also states that Rosen's positive terms are sum-free, which is what makes item 5's comparison meaningful.
2. **FIXABLE.** *"A rescaled simulation, run for many more octaves, settles at a largest relative gap near 0.0024."* The repo's `numerics/` holds only `table.cpp` and `gaps.py`, so this cannot be reproduced. I did not check it.
3. **COSMETIC.** *"There is an explicit set B, sum-free among its positive elements."* The sum-freeness is a congruence mod 3. The real content is a shifted lattice-point count, where c cancels the √x boundary term; my control shows that without the shift the error grows like √x. Say this. E_B also goes negative (E_B(10^8) = −40), which "B does not satisfy the greedy rule" already concedes.
4. **COSMETIC.** `limsup_bound` names an eventual pointwise bound. Also, N = rosen(10^28) puts the bound far beyond any data, where E/x is 7.6·10^(−5) at the 10^14 maximum. The statement is still accurate.
5. **COSMETIC.** *"The hypotheses hold at every scale in the data."* Hypotheses with "δ > 0, infinitely often" cannot hold or fail on finite data. Better: "the local exponents (≥ 0.70 for gaps, about 0.74–0.77 for close pairs) sit above 5/8 and 1/2."
6. **COSMETIC (provenance).** The 2^40 and 2^46 rows rest on cubres' data, which is not fully exhaustively audited by its own account. They are illustrative and carry no weight in the argument.
7. **Remark, not a defect.** Say in the text that 5/8 = (1 + 1/4)/2 comes from the pointwise bound on H used to choose the branch of the square root. A better bound for H on the arc would lower it.

## 4. World and novelty (searched 2026-11-30)

- **1337isnot1337/solved-conjectures #1152**, opened 2026-11-28; files in the `research` branch, `research/erdos-954-rosen-sequence/PROOF.md`. It contains:
  - the window inequality and R(x) ≤ 9x + O(√x), via A(x) ≤ 3√2·√x + 4;
  - local density: at most 4√ℓ + 4 terms in a run of length ℓ;
  - Theorem B: the weak form ⇔ a_n ~ (π/8)n² ⇔ a_{n+1}/a_n → 1;
  - Theorem C, the Laplace criterion above;
  - the sum-free fact, and the self-sum lemma in an issue comment.

  It does **not** contain 1.95, the arc/Parseval gap criterion, the close-pair criterion, or a set like B.
- **lefttosolve2/open-math-agents.** LordMike's file came in through PR #11349, closed 2026-11-27. As of 09:30Z, the 21 issues and PRs on Erdos954 are reductions and restatements. One of them, #124418 (Katsurado, 2026-11-29), re-derives the same drawdown identity as our report. None contains items 1, 2, 3 or 5.
- **Formal Conjectures:** issue #1033 and PRs #5865, #7651 (closed) and #8324 (open, 2026-11-26: monotonicity and `variants.lower`). Nothing on items 1–5.
- **OEIS A390642:** revision #22, Sep 12 2026, with the conjecture a(n) ~ (π/8)n². Nothing further.
- **Computations:**
  - bitterlemma/erdos-954, 2026-08-18: to 10^10.
  - cubres, 2026-09-09/10: to 10^14.

  These already showed max D ≈ x^0.7–0.9 before this submission, so the numerical case against the conjecture is prior work.
- **arXiv** (API title and abstract queries: Erdos+Fuchs, Rosen+Erdos, A390642, "Erdos problem" 954) and **web search** (MathOverflow, Tao's blog): nothing on this sequence. Two Nov-2026 Erdős–Fuchs papers on k-fold sums (2611.28733, 2611.30890) appeared in search; I saw titles and snippets only, so that check is unchecked beyond them.

**Attribution.** Theirs, as far as I found: the constant 1.95, criteria 2 and 3, set B, and the Lean formalization of all five items. Prior: the window inequality, the 9x bound, item 4 on paper, and all the data. We add the statement audit, an independent generator, the close-pair exponents, and B's actual error size of about x^(1/4).

## 5. Our report, and their critique

They are right. Equation (7) of our report, D(x) = H*(x) − H(x), is an identity. So the "missing drawdown lemma", the claim H* − H = O(x^(1/4+o(1))), is the conjecture word for word. And A = H* is the greedy rule rewritten: x is a term exactly when H(x) > H*(x−1), which happens exactly when A(x−1) + B(x) < x.

Our sentences *"This is not just a restatement in the original variables"* and *"the missing item is a genuinely uniform drawdown/stability lemma"* overclaimed. The regulator form is a fair reformulation (a reflected walk) but not a reduction. "PARTIAL" oversold a report whose new content was exposition plus a certified computation. It also under-read its own table: M(X)/X^(1/4) rises from 6 to 465. Every number in the report re-verifies. It should now cite bitterlemma, cubres and #1152, and say the evidence points to "no".

## 6. Reply draft to Dominik

Thank you, Dominik. We checked this carefully and are listing it as partial results; whether it compiles is still waiting on our Lean build. All five Lean statements say what your text says, on Formal Conjectures' own definitions. We reproduced your table to 10^8 and the octave gaps with our own generator, which matches cubres' terms exactly through 2.77·10^9. We also found that B's actual error looks like x^(1/4), and that the close-pair count grows like X^0.74–0.77 near 10^13, well above item 3's threshold. Your point about our report is right: the drawdown "lemma" is the conjecture itself, since D = H* − H is an identity, and we will correct the report. Three things would improve the write-up. First, cite #1152's Laplace criterion (Theorem C) and its self-sum lemma as the closest earlier criteria, and say how items 2 and 3 differ. Second, say that B's sum-freeness is the congruence mod 3. Third, publish or drop the 0.0024 simulation. The one thing that would move this further is a step showing that a large gap at one scale forces another later, with exponent above 5/8. Failing that, a bound on H along the arc better than the pointwise one, which is where 5/8 comes from.

## 7. Public review paragraph

This submission proves five partial results about Rosen's greedy sequence in Lean, all on the definitions in Formal Conjectures. The first is an unconditional bound: R(x) ≤ 1.95x for all large x, improving the earlier 9x. It comes from a weighted window inequality plus a two-case count of the pairs added after each term. Two results give conditions under which the conjecture is false. One is gaps a_{k+1} − a_k ≥ a_k^(5/8+δ) infinitely often; the other is at least X^(1/2+δ) pairs of terms within distance √X, infinitely often. Both come from comparing the sequence's generating function with √2(1−z)^(−1/2) on a circle near 1. The exponent 5/8 is set by the method. The fourth result formalizes the known equivalence of the weak form with the absence of ratio gaps. The fifth gives an explicit set, sum-free by a congruence, whose pair count is within O(x^(1/3)·log x) of x; numerically its error looks like x^(1/4). We checked that each formal statement matches the claim. We regenerated the sequence by a separate method, and re-measured gaps and close pairs, using public data to 10^14. In the observed range both conditions are met by a wide margin, but neither is proved to hold forever, so the problem stays open. The submission also correctly notes that the "missing lemma" in our own earlier report was the conjecture restated.

**Unchecked:** the kernel build and axioms (main seat); the full proofs of items 2–5 beyond the statements and the exponent logic; the 0.0024 simulation; the cubres audit beyond spot checks; the contents of arXiv 2611.28733 and 2611.30890.

Sources: [solved-conjectures #1152](https://github.com/1337isnot1337/solved-conjectures/issues/1152) · [FC issue #1033](https://github.com/google-deepmind/formal-conjectures/issues/1033) · [Erdős 1977 PDF](https://www.renyi.hu/~p_erdos/1977-27.pdf) · [our report /report/954](https://erdosproblemaday.com/report/954) · [open-math-agents PR #119007](https://github.com/lefttosolve2/open-math-agents/pull/119007) · [arXiv 2611.28733](https://arxiv.org/html/2611.28733) · [arXiv 2611.30890](https://arxiv.org/html/2611.30890) · [arXiv 1209.3233](https://arxiv.org/pdf/1209.3233) · [renyi 1982-32](https://www.renyi.hu/~p_erdos/1982-32.pdf) · [renyi 1989-35](https://users.renyi.hu/~p_erdos/1989-35.pdf) · [Springer Romanov-type](https://link.springer.com/article/10.1007/s00013-022-01737-x) · [arXiv 2201.10727](https://arxiv.org/pdf/2201.10727) · [arXiv 2607.16613](https://arxiv.org/pdf/2607.16613) · [FC issue #6242](https://github.com/google-deepmind/formal-conjectures/issues/6242) · [our report /report/1194](https://erdosproblemaday.com/report/1194)