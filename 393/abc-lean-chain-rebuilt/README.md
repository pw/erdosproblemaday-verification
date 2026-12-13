# #393 (+ #977 variant, + FC abc statement) — compositions on OpenAI's abc, rebuilt (13 Dec 2026)

Page: https://erdosproblemaday.com/day/393-abc-in-lean-factorial-span-rebuilt
Build host: Steven Kearney's #935 package (Lean 4.34.1, Mathlib d13f23b), into which Veljjanoski's and Prizmic's Palomar files and Peilin Liu's JSP324 (commit in logs/liu393.commit) were added.

- logs/oai_hash_compare.tsv — the package's 507 OAI/*.lean files vs openai/math@0a7d702 lean/OAI by git blob hash: 507/507 identical.
- logs/kearney_build.log, kearney_axioms.log, kearney_steps.tsv — package build (4,588 jobs) and axiom audit.
- lean/BridgeABC.lean + logs/BridgeABC.log — Formal Conjectures' radical and ABC.abc copied verbatim, proved from OAI.NumberTheory.ABC.abc; standard axioms. lean/CtlABC.lean + log — exponent 1+ε → 1, rejected.
- lean/Compose393.lean + logs/compose393.log — FC's f verbatim; erdos_393 via Veljjanoski's erdos_393.variants.luca applied to OAI abc; standard axioms. lean/Ctl393.lean + log — 1 ≤ m → 2 ≤ m, rejected.
- lean/LiuFC393.lean + logs/liu_fc.log — Liu's span_asymptotic, logarithmic_deficit, erdos_393, unbounded_deficit, and the negation of FC's variant infinitely_often_one, restated over FC's f verbatim; standard axioms. logs/liu_build.log — JSP324.Direct.Span build.
- lean/Compose977.lean + logs/compose977.log — FC's maxPrimeFac verbatim; erdos_977.variants.factorial via Prizmic's factorial_of_abc + OAI abc; standard axioms. lean/Ctl977.lean + log — n!+1 → n!+2, rejected.
- lean/Erdos393Luca.lean — Veljjanoski's file as built (Palomar PALOMAR-2026-11-02-000011, repo veljjanoski/erdos393-palomar ec05768).
