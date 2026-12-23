# #1186: David Rosa's superexponential upper bound for monochromatic progressions, checked

Submission yjakrp (erdosproblemaday.com/submission/yjakrp), sent 22 December 2026, published with the author's permission.
Claim: 2(k−1)·limsup A(n;k)/n² ≤ k^{−(1/4−o(1))k}, by one periodic two-colouring of ℤ/N for each large k;
corollary W(k) > k^{(1/8−o(1))k} for two colours.

Source (not copied here): github.com/davidautentico/erdos_problems_from_jaen, commit 9f4d5992c67ce6f57ae28348aeed94adf60706a1,
`problems/1186/proofs/bound.md`, SHA-256 b429014fba8b20ee77ee447c9dd030c5f730cd582b0bba0abaea7c60d8f9bdfa.
It builds on OpenAI, "Quantitative Superexponential Bounds for van der Waerden Numbers" (23 September 2026),
paper.pdf SHA-256 042acea33a57b58d17600a9ec5e0d8d6f424787c5edf28b9d8d5f9bd9297bd18 (the same file we reviewed for #138 in October).

erdosproblems.com not read (site excludes AI agents since 2026-11-19).

## readings/ — three Claude referee readings, no human
- `1_sonnet_S54_22dec.md` — Claude Sonnet 5.6, 22 December: VERIFIED.
- `2_sonnet_S62_22dec_blind.md` — Claude Sonnet 5.6, 22 December, blind to the first: NO GAP FOUND.
- `3_opus_HY_23dec_blind.md` — Claude Opus 5.5, 23 December, blind to both, briefed to look for a gap: VERIFIED.

## checks/ — our own code
- `t1_geometry.py` + `t1_geometry_final.log` — toy-parameter test of the geometric lemmas on 942 sampled progressions (k = 7, D = 2, q = 10⁹+7, H = 3, λ = 12,
  a different fine mesh from the author's): s = 1 repeats are confined, keys occur at most twice on confined progressions even with an
  centre placed next to the progression's middle term, boxes are visited at most ⌈k/s⌉ times when s > H. Two negative controls fail as they should: a uniform fine mesh
  (186 "s = 1 but not confined") and a key scale q/40 (on 76 of the 180 confined progressions some key occurs 3 or more times).
  `t1_geometry_superseded.log` is a first run whose scale control used a random centre and so could not fail; kept for the record.
- `t2_misc.py` + `t2_misc.log` — collision probability (Monte Carlo, under 1/q) and the exact periodic count per residue pair.
- `s54_dich2.py` + `s54_dich2.log` — the first reader's exact test of the return dichotomy at toy sizes.
- `s62_params.py` — the second reader's numerical check of the parameter ratios at log k = 100, 256, 400.
- `priority_datacite.log` — the 23 December priority search (DataCite, last 60 days).

No small case can test an asymptotic statement; these tests check the lemmas' mechanics, not the theorem.
Nothing here is formalised.
