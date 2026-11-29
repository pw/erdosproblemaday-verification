# World seat report (Opus seat, 2026-11-25 ~09:15Z) — condensed by the tick; working files /tmp/world-2714986/dl/
erdosproblems.com not read (wall).

## Sunflower (#20)
- openai/math commit 92b516ef (2026-11-25T00:04:41Z), merged PR #6 as 3344da59 (00:18:47Z). Family 379 "Euclidean tensor geometry..." (CONTENTS.md l.9170); strongly polynomial LP + Hirsch = family 380.
- CONTENTS.md l.9231-9233: "We prove the fixed-petal sunflower conjecture of Erdős and Rado. For every r≥3, a family of more than B_r^k distinct sets of size at most k contains r sets whose pairwise intersections are all the same. ... log B_r = O((log r)^4 (log log(2r))^{5/2})."
- lean/docs/379.md: Lean = exact-k-uniform, unspecified C_r; "For sets of size at most k, the paper's threshold B_r^k with log B_r=O(...) remains unformalized."
- PDF "An exponential bound for sunflowers", OpenAI, dated November 24, 2026, 36 pp, created 2026-11-24T21:28:46Z. Thm 1.1 verbatim in seat report: B_r = 2^{C H^4 L^{5/2}}, H = log2(2r), L = log2(2H). Uses companion paper [19] "Euclidean geometry in the asymptotic spectrum of tensors"; Part I alone gives log B_r = O(r^5). Paper never mentions #535. Bibliography: Fukuyama arXiv:2212.13609v3 (claims full conjecture, base O(r^4)); Plasma AI note 15 Oct 2026 (obstruction in Fukuyama v3); Bucić–He–Lee arXiv:2610.26686; Ge–Wang–Xu–Zhao arXiv:2609.18995.
- OpenAI README: "produced by an unnamed internal OpenAI model"; "Some of the unformalized results could have issues."
- Replays: none of the sunflower found (gh search code erdosRadoSunflower: only openai/math). cert-machine (801cd9c1, 2026-11-25T06:28Z) replayed the 9/4 matmul claim only ("VERDICT CERTIFIED"). nealmcb last commit 11-21.
- Reaction: HN item 50637220 (matmul), comment 50637782 zone411 lists the sunflower; Tao blog none (11-25); MathOverflow none found (weak).
- Earlier formal work: Troy Lee Zenodo 10.5281/zenodo.23445994 (2026-10-18, Lean ALWZ/Rao/BCW bounds); Thomas Falk Zenodo 10.5281/zenodo.23865824 (Coq).
- FC 20.lean (main @9097e2f9; last change d9f6ffa8dd 2026-10-29): erdos_20 : ∃ c : ℕ → ℕ, ∀ n k, n > 0 → f n k < (c k)^n; only formal_proof attr is on erdos_rado_bound (HowieHwong). Wikipedia/ErdosRadoSunflowerConjecture.lean is import-only. No formal bridge from OpenAI's theorem to FC found.

## #535
- FC 535.lean (added 56da4398fa 2026-04-17 PR #2199; last change 6fbb54f24c 2026-09-18). Docstring: Abbott said the ordinary sunflower conjecture does not seem to suffice; sunflower_strong variant uses Ω and coprime quotients.
- Second-hand (Plasma AI wiki E0535, commit 2026-10-14): erdosproblems.com commentary says Erdős noted a positive solution to #20 gives f_r(N) ≤ N^{C_r/log log N}; forum 27 Apr 2026 note by Hrishi Sunder, Sourish Kumrawat, Kireet Cheri (ChatGPT-5.5 Thinking) with ALWZ-strength bounds; 29 Apr a question whether #20 removes the logloglog factor "answered yes", curator calling it Erdős's 1964 sketch.
- Lower bound N^{c/loglogN}: Erdős 1964 for r=3; f_r ≥ f_3.
- Lynn Hughes: repo LynnAnalytics/math created 2026-11-25T07:44:47Z, single commit 1d3535fbab 07:49:51Z; def f + erdos_535 match FC text exactly (whitespace-normalised). No other derivation found.

## #787
- FC 787.lean (added 3276098ad4 2026-10-20, PR #7466): erdos_787 Θ-statement; variants incl. Beker c<1/68. Open FC PR #7595 (Klarner log n Lean).
- Beker arXiv:2501.10203 v2 2 Oct 2026 (Lemma 2.2 corrected, IMRN): Thm 1.2 "Let c ∈ (0, 1/68) be arbitrary"; Beker: "We do not claim any improvement in the value of c" over Sanders.
- Yao Zhi arXiv:2610.03750 v1 25 Sep 2026, Thm 1.3: "Let c < 1/36. ..." (unrefereed). Beats the reader's 1/44.
- Ruzsa 2005 (second-hand via Plasma, Ru05 p.77): "l(n) ≪ e^{c√log n} with arbitrary c > √(8 log 2)" — the reader's √(8 log 2) is Ruzsa's.
- OEIS: 3,7,13,21,31,43 only A002061-type hits; nothing about this problem. No external k²+k+1 conjecture; the reader's own repo retracts it.
- Reader repo tokbceliwemers/erdos-787-progress: created 2026-11-25T06:21:20Z, 3 commits 06:21–06:25Z; never cites Zhi.
