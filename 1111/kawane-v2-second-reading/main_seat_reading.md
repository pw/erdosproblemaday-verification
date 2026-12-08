# Main seat's own reading of Kawane #1111 v2 Theorem 1 (8 Dec 2026, Opus 5.5)
Case analysis re-derived by hand from odd girth g >= 7:
- x in X = N(C)\V(C): two C-neighbours at cyclic distance 1 -> triangle; at odd distance d >= 3 -> odd cycle d+2 < g;
  at even distance d >= 4 -> odd cycle g-d+2 < g. So distance exactly 2, and at most 2 C-neighbours. Types S_i, D_i.
- C is chordless (a chord of a shortest odd cycle gives a shorter odd cycle).
- x~y in X with C-neighbours v_a, v_b, d = b-a: closed walks of length d+3 and g-d+3; d = 0 triangle; d even != 0
  gives odd d+3 < g; d odd gives odd g-d+3 < g unless d <= 3. So d in {+-1, +-3}. Hence S-S at +-1,+-3; S_i-D_j at
  j-i in {0,+-2}; D-D at +-1 (D_iD_j needs d, d+2, d-2 all in {+-1,+-3}).
- g = 7: I1 = {v1,v3,v6} u S0 u S2 u D1 u D3 u D6 checked pairwise independent (all 45 pairs); I2 = I1+1, I3 = {v5} u
  S4 u S6 u D5 subset of I1+4; I1, I2, I3 cover N[C] minus S5, disjoint. N(s) for s in S5 = v5 + types S1,S2,S4,S6,
  D0,D3,D5; N(s) n I1 in S2 u D3 (all adjacent to v2), N(s) n I2 in S1 u D0 (all adjacent to v1); a vertex with
  neighbours in both gives the 5-cycle s-x1-v2-v1-x2-s on 5 distinct vertices. S5 independent. Colouring valid.
- g >= 9: words.py: the colouring (D_i -> a_i, S_i -> a_{i+1}, v_i -> c_i) is proper on the universal type graph
  (every allowed edge present) for all odd g in [9, 501]; controls: g = 7 words fail, a corrupted g = 11 word fails.
  Every constraint involves positions i..i+3 only, and for k >= 2 the set of length-4 cyclic windows is the same as
  at k = 2 plus more copies of the periodic (0,1) windows, so the finite check covers every odd g >= 9.
- Corollary: G in the class, C a shortest odd cycle, R = V \ N[C] has no odd cycle (it would be anticomplete to C),
  so chi(G) <= 3 + 2 = 5. Correct.
VERDICT (own reading): Theorem 1 and Corollary 1 are correct.
