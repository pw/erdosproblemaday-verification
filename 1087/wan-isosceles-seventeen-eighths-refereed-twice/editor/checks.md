# Editor's own checks, 10 December 2026

1. **The pinned-distance consequence.** If a point a sees d_a distinct distances to the other n - 1 points, with m_r points at
   distance r, then the isosceles triples with apex a number sum_r C(m_r, 2) >= (n-1)^2/(2 d_a) - (n-1)/2 by Cauchy-Schwarz.
   If every d_a <= d, then I(P) >= n((n-1)^2/(2d) - (n-1)/2), so I(P) << n^{17/8}(log n)^{1/8} forces
   d >> n^{7/8}(log n)^{-1/8}. Conversely, a pinned bound n^beta feeds the Pach-Tardos isosceles bound n^{3-beta}:
   the old isosceles exponent is exactly 3 minus the Katz-Tardos exponent:
   (48 - 14e)/(55 - 16e) = 0.864137510272771, 3 - that = 2.135862489727229 = (11 - 3a)/(5 - a) at a = (10 - 3e)/(24 - 7e)
   (python3, double precision).
2. **The JJMT citation.** Counting the shared theorem counter (theorem, lemma, corollary, claim, proposition, conjecture,
   question, problem, remark, definition; numbered within sections) in the arXiv v1 source of 2411.07188, section 1 runs
   1.10 Theorem (Marcus-Tardos pseudo-circles), 1.11 Corollary (cutting number), 1.12 Corollary (incidences). So the paper's
   "Corollary 1.12" is right, as reading 2 found; reading 1's report proposes 1.11, which is a miscount, and we did not use it.
3. **The core argument, read by the editor** (sections 3-6 of main.tex at bbc3335): the arc selection, the light/heavy split,
   the Bezout loss, the D + 1 cells per bisector and the Cauchy-Schwarz bound E << Tn^2/D + n^{5/2}L^{1/2}/D^2, the step
   G <= sum_l k(l) sum_i u_i(l) <= (n^2/R)^{1/2} E^{1/2}, the F^{3/2} algebra, the supported-pair count F << sum_i A_i^2
   (including two coinciding carriers, which must be the shell circle) and the final dyadic sum with S_0 = n^{1/8}L^{1/8}.
   No gap found. This is a third reading by the same model family, not an independent one.

## Correction by the editor (10 December 2026, after a blind read of the page)

Both readings call OpenAI's weak pinned-distance paper (23 September 2026) "unrefereed" and treat
Proposition 5 as conditional on an unchecked result. That was out of date for this site: on
14 October 2026 we refereed that paper with eight seats and replayed OpenAI's own Lean proof of its
Theorem 1.1 in Lean's kernel, with the statement matched to the published challenge
(https://erdosproblemaday.com/day/604-openai-weak-pinned-distances-refereed). Proposition 5 uses
exactly that Theorem 1.1 (F_n(s) -> 0 uniformly over all n-point sets). The editor rechecked its two
exponent identities: rho_n n^2 S_* <= n^{17/8} L^{1/8} u_n^{1/4} with S_* = n^{1/8} L^{1/8} u_n^{-3/4},
and n^{13/6} S_*^{-1/3} L^{1/6} = n^{17/8} L^{1/8} u_n^{1/4} (13/6 - 1/24 = 17/8, 1/6 - 1/24 = 1/8).

The same theorem gives all but o(n) points n^{1-eps} distinct distances, so the 7/8 pinned-distance
consequence of Theorem 1 noted by reading 2 and by the editor is not a new result; it is consistent
with what is known. The page and the review say so.

Other page corrections from the blind read: the lattice check is k x k for k <= 30 (n <= 900 points,
fitted exponent ~2.10), not "n x n"; the no-partition control gives 53/24 at S = n^{1/8} and worse at
other shell sizes; the OpenAlex search screened the 31 citing works by title; the converse of the
four-set reduction is (n-3) I <= 12 f, not an equality.
