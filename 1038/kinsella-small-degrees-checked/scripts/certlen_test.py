# R8: is Kinsella's box lower bound cert_len (global_cert_n.py) really <= |E(f)| for every f in the box?
# cert_len is extracted from his file by AST (the file runs on import) and exec'd with only numpy/math in scope.
import ast, math, numpy as np
SRC = "/home/exedev/MathDyad/subs-1208/R8/zip/erdos1038-small-degrees/global_cert_n.py"
tree = ast.parse(open(SRC).read())
fn = [nd for nd in tree.body if isinstance(nd, ast.FunctionDef) and nd.name == "cert_len"][0]
up = lambda v: np.nextafter(v, np.inf); dn = lambda v: np.nextafter(v, -np.inf)
XS = np.linspace(-1.5, 3.5, 40001); P, Qx = XS[:-1], XS[1:]; W = Qx - P
G = dict(np=np, math=math, up=up, dn=dn, P=P, Qx=Qx, W=W)
exec(compile(ast.Module(body=[fn], type_ignores=[]), SRC, "exec"), G); cert_len = G["cert_len"]
def Ld(roots):  # true |E| (double, numpy.roots route)
    roots = np.asarray(roots, float); c = np.poly(roots); xs = []
    for lev in (1.0, -1.0):
        cc = c.copy(); cc[-1] -= lev; z = np.roots(cc); xs += list(z[np.abs(z.imag) < 1e-7].real)
    xs = np.sort(np.array(xs)); tot = 0.0
    for a, b in zip(xs[:-1], xs[1:]):
        if b - a > 1e-13 and abs(np.prod((a+b)/2 - roots)) < 1: tot += b - a
    return tot
def broken(lo, hi):  # negative control: bound from the box CENTRE only (no box enclosure) -> must overcount somewhere
    g = [(a+b)/2 for a, b in zip(lo, hi)]; r = np.concatenate([[0.0], np.cumsum(g)])
    m = np.max(np.abs((P+Qx)/2)[:, None] - 0*r, axis=1)  # placeholder, replaced below
    x = (P+Qx)/2; m = np.abs(np.prod(x[:, None] - r[None, :], axis=1))
    return float(np.sum(W[m < 1.0]))
rng = np.random.default_rng(7); worst = {"real": 9.0, "broken": 9.0}; nb = 0
for trial in range(600):
    n = int(rng.integers(4, 7)); h = float(rng.choice([0.0, 0.003, 0.02, 0.1]))
    g = rng.dirichlet(np.ones(n)) * 2 * rng.uniform(0.3, 1.0); lo = list(g[:n-1]); hi = [x + h for x in lo]
    samples = [lo, hi] + [[a + rng.uniform(0, h) for a in lo] for _ in range(12)]
    tmin = min(Ld(np.concatenate([[0.0], np.cumsum(s)])) for s in samples)
    worst["real"] = min(worst["real"], tmin - cert_len(lo, hi))
    if h > 0: worst["broken"] = min(worst["broken"], tmin - broken(lo, hi)); nb += 1
print("min over 600 boxes of (true min L over 14 sample points) - cert_len:", worst["real"], "(must be >= 0)")
print("negative control, centre-only bound on", nb, "non-degenerate boxes: min(true - bound) =", worst["broken"], "(expect < 0)")
