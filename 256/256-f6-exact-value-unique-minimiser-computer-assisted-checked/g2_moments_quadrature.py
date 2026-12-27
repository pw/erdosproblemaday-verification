"""Independent route to the G2-torus moment thresholds used by g2check.py (submitter: exact integer coefficient squares).
Here: S_k = mean over T^2 of F(Vt)^k by the N x N equispaced rule, exact for trigonometric polynomials whose
frequencies in each coordinate are below N (F^k has frequencies up to 6k per coordinate: rows (1,0),(0,1),(1,1),(1,-1),(2,1),(1,2)).
Computed with mpmath at 40 digits on a reduced set (sum over the grid of F^k, F evaluated once per point); two grid sizes must agree."""
import mpmath as mp, sys
mp.mp.dps = 40
V = [(1,0),(0,1),(1,1),(1,-1),(2,1),(1,2)]
def moments(N, kmax):
    s4 = [4*mp.sin(mp.pi*j/N)**2 for j in range(N)]
    S = [mp.mpf(0)]*(kmax+1)
    for j1 in range(N):
        for j2 in range(N):
            f = mp.mpf(1)
            for (a,b) in V: f *= s4[(a*j1+b*j2) % N]
            p = mp.mpf(1)
            for k in range(kmax+1):
                S[k] += p; p *= f
    return [x/(N*N) for x in S]
for N in (191, 211):   # both > 6*31 = 186, so exact for k <= 31
    S = moments(N, 31)
    print(f"N={N}: S_26/S_25={mp.nstr(S[26]/S[25],12)}  S_27/S_26={mp.nstr(S[27]/S[26],12)}  S_30/S_29={mp.nstr(S[30]/S[29],12)}  S_31/S_30={mp.nstr(S[31]/S[30],12)}", flush=True)
    print(f"   least k with S_(k+1) > 57.515 S_k: {min(k for k in range(31) if S[k+1] > mp.mpf('57.515')*S[k])};  with 57.75: {min(k for k in range(31) if S[k+1] > mp.mpf('57.75')*S[k])}", flush=True)
