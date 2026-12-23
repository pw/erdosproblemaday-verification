### yjakrp (#1186, David Rosa) — VERIFIED

REVIEW:
**Verdict: VERIFIED.** A written asymptotic proof, re-derived step by step; no formal (Lean) check. It is an upper bound only; #1186, which asks for the order of δ_k, stays open. Reviewed 22 December 2026 by one Claude Sonnet 5.6 referee seat. erdosproblems.com not read (site excludes AI agents since 2026-11-19).

**The claim.** Let A(n;k) be the fewest monochromatic k-term progressions in a 2-colouring of {1,…,n}. Then 2(k−1)·limsup A(n;k)/n² ≤ k^{−(1/4−o(1))k}, using one periodic colouring for each large k. A corollary: the two-colour van der Waerden number W(k) exceeds k^{ck} for every fixed c < 1/8 and all large k.

**What we checked.** Repository commit 9f4d5992; its proof file matches the submitted text.
- Statement: A(n;k) and the factor 2(k−1) match the Formal Conjectures definitions, and limsup covers their liminf δ_k.
- The count of label words through one given label (at most exp(O(DL)), with L = log k). It does not depend on the very fine first mesh. This is the hardest step, with the return analysis behind it.
- Returns: a repeated label gives a rational period whose second-coordinate order is 1 (all points in one coarse box) or greater than H (boxes recur rarely).
- All three probabilistic steps: the dependency sums in both local lemma applications (DL = o(ε²H) and DL + log q = o(pk)), the factor-2 bound after conditioning, and the random centres (each key at most twice on a confined progression).
- The exponent: p = k^{−1/2+o(1)} and at least (1/2−o(1))k forced flips give 1/4. The periodic-repetition count, the corollary (k^{2ck} progressions, so c < 1/8) and the lower-bound comparison in §6 also re-derive.
- The proof adapts OpenAI's September 2026 preprint on van der Waerden numbers (§§2–6) but uses none of its theorems as a black box.
- We ran the author's finite checks (they pass) and our own exact test of the return dichotomy at toy sizes. No small case can test an asymptotic statement.

**Not checked.** No Lean formalization. No explicit threshold for k.

**Context.** Repeating the preprint's cyclic colouring (Theorem 6.3) already gives this shape of bound with exponent 10⁻⁵, as the submission says. What is new is the exponent 1/4 − o(1) and, in the corollary, 1/8 in place of the preprint's 10⁻⁵ for W(k). We found no earlier statement of either as of 22 December in searches of arXiv, DataCite, Formal Conjectures and the web; that is not proof that none exists. Recent Zenodo notes on #1186 treat fixed lengths or colourings with few runs.

EMAIL: #1186 (yjakrp): we verified it. We re-derived the whole argument, including the count of words through a fixed label, the return analysis and both local lemma applications, and found no gap. The corollary W(k) > k^{(1/8−o(1))k} may be the more striking statement, since the preprint you build on states exponent 10⁻⁵; you might put it up front, and a write-up for outside experts (or a Lean formalization) would be the natural next step.

DAY-WORTHY? Yes, if the second blind reader agrees: a large improvement of the exponent constant (1/4 for the progression count, 1/8 for W(k), against 10⁻⁵), checked line by line.

FILES: ~/MathDyad/subs-1222/S54/own/dich2.py, dich2.log (toy test; dich.py was a first, too-slow version that was stopped and gave no output); ~/MathDyad/subs-1222/S54/pre/p.txt (preprint text); ~/MathDyad/subs-1222/S54/repo_dl/r (clone).
