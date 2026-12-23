### yjakrp second reading

Read: the full row body; OpenAI preprint (Sept 23 2026 folder of openai/math) §§2-6 including Theorem 6.3; Formal Conjectures 1186.lean and 138.lean (20 Dec clone). erdosproblems.com not read (site excludes AI agents since 2026-11-19). The submission proves its lemmas itself. From the preprint it takes only the framework and the arrangement count (Lemma 3.1, valid in any dimension), so none of the preprint's parameter hypotheses (M, h0 = D^2, p = k^{-1/20}) is silently relied on.

Notation: L = log k, D = floor(sqrt k/L^3), H = ceil(D L^2) ~ sqrt k/L, eps = L^{-1/4}, p = L^6/sqrt k, log q ~ sqrt k L^4, log N = D log q ~ kL.

**Definitions.** OK. FC `monoCount` counts each (a,d), d >= 1, once, and `δ` is the liminf, so a limsup upper bound is stronger. FC `W` is the least forcing N, so an AP-free colouring of [M] gives W(k) > M.

**§1, group and meshes.** OK.
- Bertrand gives the prime q. q > k > H, so lambda is a unit mod N and every nonzero-step progression has k distinct terms.
- Separation |q y(n) - q y(m)| >= 1 in some coordinate, representatives in [0,1): q^a exactly divides lambda(n-m) with a < D, so coordinate a+1 differs by at least 1/q.
- lambda: log lambda <= pi(H) L <= HL.
- Fine mesh: the interval between distances d_b and d_{b+1} from the outer endpoint, d_b = N^{-1}((1+k^{-4})^b - 1), has width k^{-4}(d_b + N^{-1}) <= k^{-4}(rho + N^{-1}) on its closure. The truncated middle piece is smaller. There are O(k^4 log N) = O(k^5 L) cuts per half, polynomial in k.

**§2, word count.** OK. O(k^2 F) lines in two variables per coordinate, with log F_x = log lambda + O(L) and log F_y = O(L). Total log is O(D(log lambda + L)) = O(k/L^3) = o(eps^2 k) = o(k/L^{1/2}).

**§2, words with a repeated label through a given label.** OK. This is the key changed step.
- A witnessing pair lies in one x box of width w = k^{-5}/lambda, so h x(d) = u mod 1 with |u| <= w, and x(d) = (t+u)/h.
- Anchored at position r of the given label, the variable part a + (j-r)u_i/h has width at most (2k+1)w, so it meets O(k) x endpoints for each j. That is O(k^2) lines in (a, u_i).
- The y words are counted freely. This costs only k^{O(D)} because the y mesh is polynomial in k.
- With k^{D+2} choices of h, t, r the total is exp(O(DL)). Lambda does not enter.

**§2, order of t/h.** OK. lambda u is the y difference at the witnessing pair (both have size below 1/3). If e > 1 divided h and all t_i, then by convexity of the half-open box the point at gap h/e would carry the same label. This step is not needed later: s = ord(lambda t/h) divides h < k, and every prime power <= H dividing h already divides lambda, so s = 1 or s > H in any case.

**§2, s = 1 implies confined.** OK. b_i = lambda u_i/h, |b_i| <= k^{-5}. b_i lies in q^{-i}Z, so b_i != 0 gives |b_i| >= 1/N. If the closed path met a coarse endpoint, then every sample has rho <= k|b|, so the fine widths are at most k^{-4}(k+1)|b| < |b|. Distinct samples are at least |b| apart (k|b| < 1/2). No repeat could then occur. So with a repeat, no moving coordinate leaves its coarse interval.

**§2, s > H.** OK. For s not dividing j - j', some coordinate of (j-j') lambda t/h is at least 1/h >= 1/k from 0, and the drift is at most k lambda w = k^{-4}. The total exceeds the coarse width k^{-3}. So one coarse box holds at most ceil(k/s) <= 2k/H positions.

**§3, outer colouring.** OK.
- Confinement and repetition are properties of the word, so the events are well defined.
- An ordinary word with a repeat has s > H, so each m_i <= 2k/H and sum m_i^2 <= 2k^2/H. Hoeffding gives 2 exp(-eps^2 H). With no repeat it gives 2 exp(-2 eps^2 k).
- Local lemma form: with x_E = 2b_E, the product of (1 - x_F) >= 1 - sum x_F >= 1/2. Correct.
- Neighbour sum: no-repeat words contribute exp(o(eps^2 k) - 2 eps^2 k). Repeat words contribute at most k exp(O(DL)) exp(-eps^2 H), where eps^2 H ~ D L^{3/2} beats DL. Both tend to 0.

**§4, at most two occurrences of a key on a confined progression.** OK. The points q y(n_j) lie on a line and are pairwise at least 1 apart. On one closed half-line from the foot of the centre, |t1^2 - t2^2| >= (t1 - t2)^2 >= 1. So they cannot share a half-open unit band.

**§4, random centres.** OK.
- The difference of squared distances is linear in Z, with slope 2q|y1_i - y2_i| >= 2 in a suitable coordinate. The set where it has size below 1 has length at most 1 in [0,q], so the probability is at most 1/q.
- A box collides with probability at most k^2/q, and the boxes are independent.
- More than eps k bad positions forces at least eps H/2 colliding boxes.
- eps H (log q)/2 ~ k L^{11/4}/2 dominates 2D log q ~ 2kL (because eps H/D ~ L^{7/4}), k log 2, and eps H log k. So the union bound is o(1).

**§5, excluding exceptional progressions.** OK.
- The key contains the label, so the flips required for a target bit are consistent. There are at least k/2 distinct keys, so the probability is at most (1-p)^{k/2} <= exp(-pk/2).
- Key words per label word: floor of a quadratic in j with values in [0, Dq^2]; O(kDq^2) planes in R^3, so exp(O(log q + L)).
- Exceptional events through one key: exp(O(DL + log q)). Here DL ~ sqrt k/L^2 and log q ~ sqrt k L^4, against pk = sqrt k L^6. Summed over at most k keys and both targets, the local lemma weights are o(1).

**§5, conditional probability at most twice the unconditioned one.** OK. The standard induction P(F | avoid S) <= 2b_F holds with neighbour sum <= 1/2, and the same division applies to E.

**§5, ordinary progressions.** OK. At least (1/2 - eps)k positions need a flip, and at most eps k of them have repeated keys. So at least (1/2 - 2 eps)k distinct keys must equal 1. Probability is at most 2p^{(1/2-2 eps)k} per target, after conditioning.

**§5, fraction.** OK. N^{-1} <= k^{-k}. p^{(1/2-2 eps)k} = exp(-(1-4 eps)(1 - 12 log L/L) kL/4) = k^{-(1/4-o(1))k}.

**Passage to [n] and the factor 2(k-1).** OK. For each residue pair (start, step) mod N the number of admissible (a,d) in [n] is n^2/(2(k-1)N^2) + O(n). Colour depends only on residues. So the count is (number of monochromatic pairs in G^2) n^2/(2(k-1)N^2) + O(n), and 2(k-1) limsup A/n^2 is at most the fraction.

**Corollary W(k) > k^{ck}, c < 1/8.** OK. It does not rest on the fraction bound alone. It uses the conditional distribution in which exceptional progressions are never monochromatic. On the first M = floor(k^{ck}) < N residues, every interval progression has nonzero step in Z_N. The at most M^2 <= k^{2ck} ordinary ones have total probability at most 4 k^{2ck} p^{(1/2-2 eps)k} = o(1) for 2c < 1/4. So some outcome has no monochromatic progression at all, and W(k) > M.

**§6, side remarks on the lower side.** OK. The dilation double count is correct: the step d = jt splits uniquely, and there are at most m-k+1 host offsets. The periodic-repetition remark 2(k-1) delta_k <= 1/M is correct.

**Remarks (not gaps).**
- The statement is purely asymptotic. The exponent factor (1/2 - 2 eps) is positive only for log k > 256, and the o(1) decays like (log k)^{-1/4}. No explicit threshold is given or claimed.
- The order-h paragraph in §2 is superfluous.
- The jump from 10^{-5} to about 1/4 (and 1/8 for W) comes from D ~ sqrt k/L^3 in place of k^{1/10}. Three changes allow it: the repeated-word count free of lambda, at most 2 key occurrences with only eps k lost to repeats, and p near k^{-1/2}. Each was checked above.

This reading is by hand, with a small numerical check of the parameter ratios at log k = 100, 256, 400 (S62/params.py). Nothing was formalised. Priority and novelty were not checked.

NO GAP FOUND
