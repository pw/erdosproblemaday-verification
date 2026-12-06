# #677 — Julsgaard's k = 5, 6 preprint (submission 63rdn6): length-five verifiers re-run, 6 December 2026

Code under test: github.com/T-Julsgaard/Erdos677 at a81ae3e (contains the fixes 55b2732 and 07970bf).
Tool: PARI/GP 2.19.1 built from the official tarball (sha256 matches the published value); python-flint 0.9.0.

Re-run here, the author's scripts unmodified (logs/): nonic class group with bnfcertify (exit 0, 1,674 s);
ratio 3 including the 88 dyadic exclusions; height scripts for ratios 2, 3/2, 4, 6, 12 (run with
gp -D parisizemax=4000000000; at the default stack the 3/2 and 4 scripts stop with exit 1, see height-*.log);
lattice reductions (Python search + GP certificate) for the same five ratios. All exit 0 and print the paper's
bounds: X < 2^3904, 2^6290, 2^6138, 2^9049, 2^9440.

Ours (scripts/):
- minkowski_h1.gp / nonic_mink.gp — class number one for the degree-nine field WITHOUT bnfcertify: every prime ideal
  of norm up to the Minkowski bound 169,484 (15,373 of them) is given an explicit generator, checked by
  idealhnf(g) == P; 0 failures (logs/nonic-minkowski.log). minkowski_controls.gp: Q(sqrt -163) passes,
  Q(sqrt -5) and y^4+20y^2+5 fail.
- class_group_nocertify.gp — the author's class-group script with only the bnfcertify line removed (passes).
- harness_*.gp — the error-exit fix: a failed require now stops gp with exit 1; the old harness reproduces the
  2 December defect (exit 0 after a failure).
- Negative controls on the ratio-2 lattice: the target vector placed on the lattice (logs/neg-target-on-lattice.*)
  and coefficient_bits raised 2810 -> 2910 (neg_ratio_two_coef.gp): both rejected, exit 1.

Not done here: an independent recomputation of the genus-two abelian logarithms/periods and the Flynn height
constants (only replayed); the Flynn identity coordinates; the ratio-4/3 Chabauty chain under 2.19.1 (run under
2.17.3 on 2 December). Verdict: PARTIAL; length six VERIFIED (1–2 December); length five much closer.
Seat: one AI referee seat (Claude Opus 5.5). Details: REFEREE_NOTES.md.
