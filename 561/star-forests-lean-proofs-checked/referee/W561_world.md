# W561 world seat report (Opus 5.5), Erdős #561, 2026-12-04 (condensed by the main seat; erdosproblems.com not read)

## Prior results
- BEFRS, Indag. Math. 40 (1978) 187-195, doi:10.1016/S1385-7258(78)80009-2: Thm 1 r̂(mK_{1,k}, nK_{1,l}) = (m+n-1)(k+l-1); general conjecture p.194 (quoted via plasma-ai/erdos's transcription of the page image; agrees with Davoodi et al., You, Chung–Graham ch. 2).
- Győri–Schelp, Discrete Math. 249 (2002) 105-110: formula holds if C(l_k,2) > Σ_{i≥k} l_i for all k (as restated by Davoodi et al.; original not read).
- Davoodi, Javadi, Kamranian, Raeisi, arXiv:2111.02065v1 / Ars Math. Contemp. 25 (2025) P2.09: uniform case extremal family; one star vs any forest (Thm 2.3); two equal stars (2.4); all odd (2.5); (2.6).
- C. You, arXiv:2610.25958 (19 Oct 2026): one forest with two components, no parity condition; says ≥3 components on both sides open. ChatGPT-assisted.
- Partial AI-assisted claims: Cipollini (Aug 2026), tienxion (4 Sep), Yi Yu Zenodo 10.5281/zenodo.24802823 (3 Dec, "full conjecture remains open").

## Full-proof claims before Leshner
1. Fu–Luo–Ni arXiv:2606.04439v1 (3 Jun 2026) abstract "completely confirm"; v2 (4 Jun) drops it; v3 (4 Jul) uniform only.
2. github.com/ericjiang18/Erdos-561: 14 Oct 2026 Erdos_561_Full_Proof.pdf claims the full formula; its Remark 1.4: "neither the record nor this paper has been checked by a human referee"; not formalized.
3. Peilin Liu (Shandong University), "Size Ramsey Numbers of Arbitrary Star Forests", Zenodo v1 10.5281/zenodo.23847780 (31 Oct 22:41Z), v3 10.5281/zenodo.23879458 (2 Nov), 130 pp, English + Chinese. JSP awards PR #5518.
4. shuaoo-create/jsp-000452-lean commit 811107919a (7 Nov 2026 14:19Z): Lean formalisation of Liu's proof "with OpenAI Codex assistance"; theorem JSP452Audit.StarHost.erdos_561; own copy of FC SizeRamsey.lean (identical modulo blank lines); FC 561.lean and SizeRamsey.lean at FC 2783e6ed byte-identical to 9097e2f9; text grep clean. JSP awards PR #5546 open.
- Leshner: LeftToSolve lefttosolve2/open-math-agents#188562 (4 Dec 00:08Z); commits e295aeb (3 Dec 23:48Z), db0a879 (4 Dec 02:58Z); cites none of Liu / Jiang et al. / You. plasma-ai/erdos marked 561 solved 4 Dec on Leshner's proof (its claim pages omit Liu, the 7 Nov Lean, Jiang et al., You).
- rohanarun/erdos-561-star-forests (4 Dec): partial claims (s=t=3, 4), drafts text for our /submit.

## Faithfulness of FC statement: faithful
Antitone + ≥1 encode the orderings; Icc 2 (s+t) with (i+1)+(j+1)=k is the 1-based i+j=k; nat subtraction safe; every k has a pair so sup = max. fromRel gives exactly K_{1,n_i} components. sizeRamsey: hosts on Fin n cover all finite graphs; R ≤ F with blue F \ R covers all colourings; IsContained = injective homomorphism (not induced). sInf ∅ = 0 trap unusable since RHS ≥ s+t-1 ≥ 1. Cosmetic: FC docstring defines one-graph R̂(G); Lean uses the two-graph number. Formula script /tmp/w561/scripts/fc_formula.py reproduces every printed special case (0 mismatches over s≤3, t≤4, entries ≤5); brute.py 11 tiny pairs L≤6.

Where looked: arXiv API + full texts; DataCite (5 queries); GitHub repo/code search ("erdos_561" 81 hits read); FC issues/PRs; teorth/erdosproblems problems.yaml + history; openai/math CONTENTS.md; plasma-ai; JSP awards; LeftToSolve; MATH-PROGRAMME; MathOverflow (SE API); Tao's blog; 4 web searches. Not: conjectures.io, cert-machine, nealmcb, Hexagon, X, MathSciNet, zbMATH, Scholar.
