#!/usr/bin/env python3
"""Stripe lower bound for k = 2^m - 1: blocks of 2^(m-1) plus signs then 2^(m-1) minus signs,
cut at length k^2 - 1. Checks every k-term arithmetic progression a, a+d, ..., a+(k-1)d inside
1..k^2-1 and reports the set of sums (all must be +1 or -1). Control: the same word one sign
longer (length k^2) must contain a progression with |sum| >= 2."""
import sys
def word(m, n):
    h = 2 ** (m - 1)
    return [1 if (i // h) % 2 == 0 else -1 for i in range(n)]
def sums(k, w):
    n = len(w); out = set()
    for d in range(1, (n - 1) // (k - 1) + 1):
        for a in range(0, n - (k - 1) * d):
            out.add(sum(w[a + j * d] for j in range(k)))
    return out
for m in (2, 3, 4, 5):
    k = 2 ** m - 1
    s = sums(k, word(m, k * k - 1))
    s2 = sums(k, word(m, k * k))
    print(f"k={k} length={k*k-1} sums={sorted(s)} ok={s <= {1, -1}} | control length {k*k}: max|sum|={max(abs(x) for x in s2)}")
