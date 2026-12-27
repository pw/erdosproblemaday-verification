# Rounding bound for the floating-point steps of tree2.c, method A (Erdős #256, f(6), submission 8vpvr9)

erdosproblemaday.com, 27 December 2026. First written by our second referee seat on 26 December; restated here with
the quantities re-measured on 27 December (`tree2_inst.diff`, output in `runs/IA_p*.log`, summary
in `summary.txt`; the patched copy was run at r = 57.515, and the r = 57.75 counters are from 26 December).

**What this is and is not.** This is a written bound on rounding error, assuming

1. IEEE 754 binary64 arithmetic with round-to-nearest, no extended precision, no fused multiply-add, no fast-math
   (we compiled with gcc 13.3.0, `-O3` for generic x86-64, which emits SSE2 doubles and no FMA), and
2. a C library `sin` accurate to a few units in the last place (glibc 2.39 here; we did not test `sin` ourselves),

and it is **not interval arithmetic**. No step was re-executed with directed rounding. If either assumption fails on a
machine, this bound says nothing about that machine. `u = 2^-53 ≈ 1.11·10^-16` below.

## Which steps matter

The search over subtori (dimensions 6 to 3: moments, children, deduplication) is exact integer arithmetic
(`__int128` for moments, `long long` for bases, with explicit overflow aborts). The exact enclosures of M(a*)² and M(b)²
are exact rational arithmetic. Floating point enters only on the 5,517,412 two-dimensional tori, in the tests that
**dismiss** a line (declare M(Vu)² > r). A floating-point error in the other direction can only add a bad line, and
every bad line is printed and was checked to be a* (or b at r = 57.75). So it suffices that every dismissal is correct.

There are five kinds of dismissal. In each, the program compares a computed value with a margin above r.

| step | what is computed | margin | rounding effect (bound) | headroom |
|---|---|---|---|---|
| 1. certified disc (Lemma 4) | ∏ 4(s_i − π‖V_i‖ρ)² at a grid centre j/G, s_i = \|sin(πk_i/G)\| with k_i reduced exactly in integers | relative 10⁻⁹ | relative ≤ 1.2·10⁻¹² | > 800× |
| 2. covering test (Lemma 3) | distance of the line from a certified centre, ‖q·t₁ − p·t₂‖/\|u\| | disc enlarged by δ ≥ 8.2·10⁻¹⁴ (from the slack in step 1) | absolute ≤ 3√2·u ≈ 4.7·10⁻¹⁶ | about 175× |
| 3. skip of long directions (\|u\| ≥ R) | \|u\| against R = 1/(2ρ_max) | factor (1 − 10⁻⁹) on ρ | relative ≤ 4u | > 10⁶× |
| 4. a point found on the line | F at the projection of a centre onto the line | relative 10⁻⁷ | relative ≤ 2·10⁻¹¹ | > 5000× |
| 5. rational probes and grids (`checkline`) | F at s = j/q with a_i·j reduced exactly mod q in int64 | relative 10⁻⁹ | relative ≤ 2·10⁻¹³ | > 5000× |

## The common lemma: no factor is small when a test passes

If ∏_{i=1}^{6} 4x_i² > r with every 4x_i² ≤ 4, then each 4x_i² > r/4⁵, so x_i > √r/64 = 0.11850 (r = 57.515).
Hence in every passing test each |sin| (or Lemma-4 factor) is at least 0.1185, so |cot| ≤ √(1 − 0.1185²)/0.1185 < 8.4.
This is what keeps relative errors small. Measured: the smallest Lemma-4 factor at an accepted radius was 0.1299 (above 0.1185, as it must be),
and the smallest |sin| at an accepted centre 0.1467.

## Step by step

**1. Certified disc.** The centre is the exact rational point (j₁/G, j₂/G); k_i = (V_i·j) mod 2G is exact. The argument
πk_i/G carries relative error ≤ 1.5u, and sin(y(1+ε)) = sin(y)(1 + ε·y·cot y + …) with |y cot y| ≤ 2π·8.4 < 53, so each
s_i is within 81u relative. ‖V_i‖ = √(integer) is within u. Each factor x_i = s_i − π‖V_i‖ρ then has absolute error
≤ 1.1·10⁻¹⁴, relative ≤ 9.3·10⁻¹⁴ (x_i ≥ 0.1185), and the product of six squares with 4 is within 1.2·10⁻¹² relative.
So when the program accepts a radius lo (computed product > r(1 + 10⁻⁹)), the true product at lo exceeds r(1 + 0.998·10⁻⁹).

*Slack.* As the radius grows by δ, log ∏ 4x_i² falls by at most 2πδ Σ_i ‖V_i‖/x_i ≤ 2πδ·Σ‖V_i‖/0.1185. Keeping the true
product above r needs this to stay below log(1 + 0.998·10⁻⁹), so the disc of radius lo + δ₀ is certified with

    δ₀ = 0.998·10⁻⁹ · 0.1185 / (2π · Σ‖V_i‖) = 1.88·10⁻¹¹ / Σ‖V_i‖ ≥ 1.88·10⁻¹¹ / 228 = 8.2·10⁻¹⁴

using the measured maximum of Σ_i ‖V_i‖ over all 2-tori (largest single ‖V_i‖: √6724 = 82).

**2. Covering test.** The code accepts when |z| < ρ·|u|·(1 − 10⁻⁹), with z = q·c₁ − p·c₂ − round(·) and ρ = lo(1 − 10⁻⁹).
c₁ = fl(j₁/G) is within u/2 of j₁/G; the two products and the difference add at most 2.5u(|p| + |q|); subtracting the
nearest integer is exact (Sterbenz); a wrongly rounded nearest integer gives |z| ≈ ½ > ρ|u| and cannot pass. So the
true distance from the centre to the nearest parallel line is at most ρ(1 + 4u) + 2.5u(|p| + |q|)/|u| ≤ lo + 3√2·u,
that is lo + 4.7·10⁻¹⁶, well inside lo + δ₀. Measured: the smallest computed slack ρ − |z|/|u| over covered lines was
1.37·10⁻¹³, itself about 290 times the rounding bound (it can be smaller than δ₀; the argument does not need it to be large, since the certified disc already
extends δ₀ beyond lo).

**3. Long directions.** Lines with |u| ≥ R = 1/(2ρ_max) pass within 1/(2|u|) ≤ ρ_max(1 + 4u) < lo_max of the best centre.
Relative errors in |u| and R are a few u, absorbed by the factor (1 − 10⁻⁹) between lo and ρ.

**4. A point on the line.** The program projects a centre onto the line and evaluates F there. The computed point is within
about 3√2·u = 4.7·10⁻¹⁶ of a true point of the line. Along that displacement log F changes by at most
2π·Σ‖V_i‖·8.4·4.7·10⁻¹⁶ < 6·10⁻¹² (measured Σ‖V_i‖ ≤ 228); evaluating F (arguments V_i·x reduced mod 1, |V_i·x|
below a few hundred) adds at most about 1.3·10⁻¹¹ relative. The margin is 10⁻⁷. Measured: the smallest F/r at an accepted
point was 1.000000116, just over the margin 1 + 10⁻⁷.

**5. Rational probes and grids.** Points s = j/q with every a_i·j reduced exactly modulo q in 64-bit integers. Overflow needs
q² > 9.2·10¹⁸; on the fine grid q = 4096(256·max a_i + 1024), so entries up to about 2,890 are safe. Measured: at r = 57.515 the 3,039
lines reaching the coarse and the fine grid (all of them a*) had entries at most 14; at r = 57.75 our second seat measured
entries at most 23 on 26 December (a* and b). The
argument πk/q is within 1.5u, each factor within about 1.8·10⁻¹⁴ relative, the product within 2·10⁻¹³; the margin is 10⁻⁹.
Measured: the smallest F/r at a dismissal in this step was 1.000917, far above the margin 1 + 10⁻⁹.

## Empirical cross-check (26 December, not rerun on 27 December)

Our second seat also reran method A with every margin made stricter (product margin 10⁻⁸, direct and grid margins 10⁻⁶ and
10⁻⁸, an absolute 10⁻¹³·|u| subtracted in the covering test, a margin on the skip). The output was the same 3,039 bad lines,
all a*. That run's files were not kept.

## What would remove the caveat

Redo the 2-torus step in interval arithmetic (outward-rounded `sin` bounds), or have the program print, per torus, the
certified centres and radii as exact rationals so that a second program can check each dismissal with rational bounds on sin.
