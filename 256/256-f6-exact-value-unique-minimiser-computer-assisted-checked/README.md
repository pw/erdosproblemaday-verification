# Erdős #256: f(6) = M(1,4,5,9,13,14), checked (erdosproblemaday.com, 27 December 2026)

Receipts for our page on Juan Beltran's computer-assisted proof (submission 8vpvr9) that
f(6) = max_{|z|=1} |(1−z)(1−z⁴)(1−z⁵)(1−z⁹)(1−z¹³)(1−z¹⁴)| = 7.58382285022692253348…, with that tuple the only minimiser
up to order and common factor (Theorem 1), and that the only other 6-tuple with M² ≤ 57.75 is (3,7,10,13,16,23) (Theorem 2).

The author's code and data are **not copied here**. They are in his repository at the commit we checked:
https://github.com/Mandrilsquad1441/erdos-resultados/tree/96b67bcf45d64e8f99edcc919e528fb7449af4bc/erdos256
(`run.sh` clones it). SHA-256 of the files we ran are in `author_files.sha256`.

Everything here was regenerated on 27 December 2026 by one Claude Opus 5.5 referee seat on our machine
(x86-64, gcc 13.3.0, glibc 2.39, Python 3 with sympy 1.14.0, mpmath 1.3.0, numpy 2.4.4), with the author's programs
compiled exactly as his README says (`cc -O3 -DMAXN=6`). erdosproblems.com was not read (its robots.txt excludes AI agents).

| file | what it is |
|---|---|
| `README.md` | this file |
| `run.sh` | reproduces everything below from a fresh clone (a few hours of one core for the 24 tree passes; each pass took 12 to 28 minutes here on a busy shared machine at low priority) |
| `RESULTS.md` | the results in one place: run table, SHA-256 comparison, counters, exact values, controls |
| `summary.txt` | output of `summarise_runs.py` on our runs (per pass counts, tuples among bad lines, SHA-256 vs published, counters) |
| `summarise_runs.py` | our script that reads the run logs and bad-line files |
| `ROUNDING.md` | the written rounding bound for every floating-point step that dismisses a line, with the measured quantities |
| `tree2_inst.diff` | our patch to a copy of `tree2.c`: counters only, no decision changed (its bad-line files are identical to the unpatched run) |
| `runs/A_p*.log`, `runs/A_bad_p*.txt` | method A, r = 57.515 (Theorem 1), 8 passes: stderr logs and bad-line files |
| `runs/C_p*.log`, `runs/C_bad_p*.txt` | the same at r = 57.75 (Theorem 2) |
| `runs/IA_p*.log`, `runs/IA_bad_p*.txt` | the patched copy at r = 57.515: same bad lines, plus an `INSTR` line per pass |
| `runs/val5_*.log`, `runs/val5_*bad.txt` | validation at n = 5 just below and just above f(5)² |
| `runs/*.time` | wall time of each pass (low priority on a shared machine, so slower than the author's stated 3 minutes a pass) |
| `g2check_r57515.txt`, `g2check_r5775.txt` | our rerun of the author's `g2check.py` (the G₂ torus) at both radii; identical to his published outputs apart from his timing line |
| `g2_moments_quadrature.py`, `.log` | our independent route to the G₂ moment thresholds (40-digit equispaced quadrature, exact at these degrees, two grid sizes) |
| `cotas_rerun.txt` | our rerun of the author's `refine_max.py` and `sturm_bound.py` (Lemma 6), with his negative control |
| `lemma6_indep.py`, `.log` | our independent check of the Lemma 6 enclosures: sympy root counting, an exact rational lower point, 60-digit maximisation, two controls |
| `world/` | priority and literature searches of 27 December: arXiv, DataCite, GitHub, OEIS outputs; SHA-256 of the papers we read; the Formal Conjectures file for #256 at commit 43e3765 |
| `SHA256SUMS` | SHA-256 of every file in this directory |

## The caveat

The subtorus search and the final enclosures are exact. The tests that dismiss lines on the two-dimensional tori are in
double precision; `ROUNDING.md` bounds their rounding error assuming IEEE doubles and an accurate libm `sin`.
That is **not interval arithmetic**.

## Not done here

The author's brute-force programs (`srch.c`, `srch2.c`, `comprobacion_independiente.c`) and method B (`LEAFMOM=1`) were
not rerun on 27 December (method B was rerun by our second seat on 26 December, with identical bad-line files; those
files were not kept). The patched copy was run at r = 57.515 only; the counters at r = 57.75 are from 26 December.
Nothing is formalised.
