import argparse
from itertools import combinations, permutations
from pathlib import Path

G18_EDGES = [
    [0,1],[0,2],[0,3],[0,4],[0,5],[0,6],[0,7],[0,8],
    [1,4],[1,6],[1,9],[1,10],[1,11],[1,12],[1,13],
    [2,5],[2,7],[2,9],[2,10],[2,11],[2,14],[2,15],
    [3,6],[3,7],[3,8],[3,9],[3,12],[3,14],[3,16],
    [4,7],[4,8],[4,10],[4,13],[4,15],[4,17],
    [5,8],[5,11],[5,12],[5,13],[5,16],[5,17],
    [6,11],[6,14],[6,15],[6,16],[6,17],
    [7,10],[7,12],[7,14],[7,17],
    [8,9],[8,13],[8,15],[8,16],
    [9,12],[9,13],[9,14],[9,15],
    [10,11],[10,12],[10,15],[10,16],
    [11,13],[11,14],[11,16],
    [12,16],[12,17],[13,14],[13,17],[14,17],[15,16],[15,17],
]
CIRC21_CHORDS = {1, 2, 4, 7, 9, 12, 14, 17, 19, 20}


def verify_graph(n: int, edges: list, max_tf: int) -> tuple[int, int]:
    adj = [0] * n
    for u, v in edges:
        assert 0 <= u < v < n and not ((adj[u] >> v) & 1)
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    for a, b, c, d in combinations(range(n), 4):
        assert not (
            ((adj[a] >> b) & 1) and ((adj[a] >> c) & 1) and ((adj[a] >> d) & 1)
            and ((adj[b] >> c) & 1) and ((adj[b] >> d) & 1) and ((adj[c] >> d) & 1)
        )
    tris = [
        (1 << a) | (1 << b) | (1 << c)
        for a, b, c in combinations(range(n), 3)
        if ((adj[a] >> b) & 1) and ((adj[a] >> c) & 1) and ((adj[b] >> c) & 1)
    ]
    by_top = [[] for _ in range(n)]
    for tm in tris:
        by_top[tm.bit_length() - 1].append(tm)

    def count_tf(sz: int) -> int:
        cnt = 0
        def dfs(v: int, c_sz: int, msk: int) -> None:
            nonlocal cnt
            if c_sz == sz:
                cnt += 1
                return
            if n - v < sz - c_sz:
                return
            nm = msk | (1 << v)
            if all((nm & tm) != tm for tm in by_top[v]):
                dfs(v + 1, c_sz + 1, nm)
            dfs(v + 1, c_sz, msk)
        dfs(0, 0, 0)
        return cnt

    assert count_tf(max_tf + 1) == 0
    tf_exact = count_tf(max_tf)
    assert tf_exact > 0
    return len(tris), tf_exact


def enum_triangle_free(m: int) -> list[list[tuple[int, int]]]:
    if m <= 1:
        return [[]]
    prev = enum_triangle_free(m - 1)
    seen, reps = set(), []
    for ed_p in prev:
        adj_p = [0] * (m - 1)
        for u, v in ed_p:
            adj_p[u] |= 1 << v
            adj_p[v] |= 1 << u
        for mask in range(1 << (m - 1)):
            if any((adj_p[u] & mask) for u in range(m - 1) if (mask >> u) & 1):
                continue
            adj = list(adj_p) + [mask]
            for u in range(m - 1):
                if (mask >> u) & 1:
                    adj[u] |= 1 << (m - 1)
            by_deg = {}
            for v in range(m):
                by_deg.setdefault(adj[v].bit_count(), []).append(v)
            groups = [by_deg[d] for d in sorted(by_deg)]
            degs = tuple(sorted(a.bit_count() for a in adj))
            best = None

            def gen(gi: int, cur: list[int]) -> None:
                nonlocal best
                if gi == len(groups):
                    inv = [0] * m
                    for ni, ov in enumerate(cur):
                        inv[ov] = ni
                    ts = tuple(
                        sum(1 << inv[nb] for nb in range(m) if (adj[cur[ni]] >> nb) & 1)
                        for ni in range(m)
                    )
                    if best is None or ts < best:
                        best = ts
                    return
                for gp in permutations(groups[gi]):
                    gen(gi + 1, cur + list(gp))

            gen(0, [])
            sig = degs + (best or ())
            if sig not in seen:
                seen.add(sig)
                reps.append([(u, v) for u in range(m) for v in range(u + 1, m) if (adj[u] >> v) & 1])
    return reps


def trimmed_sinz_atmost(lits: list[int], bound: int, top_id: int) -> tuple[int, list[list[int]]]:
    n_l = len(lits)
    if bound >= n_l:
        return top_id, []
    if bound < 0:
        return top_id, [[1], [-1]]
    if bound == 0:
        return top_id, [[-x] for x in lits]
    cls, win, s = [], n_l - bound, {}
    for i in range(n_l - 1):
        for j in range(max(0, i - win + 1), min(bound - 1, i) + 1):
            top_id += 1
            s[(i, j)] = top_id
    if (0, 0) in s:
        cls.append([-lits[0], s[(0, 0)]])
    for i in range(1, n_l - 1):
        xi = lits[i]
        for j in range(max(0, i - win + 1), min(bound - 1, i) + 1):
            sij = s[(i, j)]
            if j == 0:
                cls.append([-xi, sij])
            elif (i - 1, j - 1) in s:
                cls.append([-xi, -s[(i - 1, j - 1)], sij])
            if (i - 1, j) in s:
                cls.append([-s[(i - 1, j)], sij])
        if i >= bound and (i - 1, bound - 1) in s:
            cls.append([-xi, -s[(i - 1, bound - 1)]])
    if (n_l - 2, bound - 1) in s:
        cls.append([-lits[n_l - 1], -s[(n_l - 2, bound - 1)]])
    elif bound == 1 and n_l == 2:
        cls.append([-lits[0], -lits[1]])
    return top_id, cls


def build_static_cmps_cnf(n: int, k: int, delta: int | None = None, h_edges: list | None = None) -> tuple[int, list[list[int]]]:
    T, top = 1, 1
    clauses = [[T]]
    fixed, ev = {}, {}
    if delta is not None:
        for v in range(1, n):
            fixed[(0, v)] = 1 if v <= delta else 0
        hs = {(min(a, b) + 1, max(a, b) + 1) for a, b in (h_edges or [])}
        for a in range(1, delta + 1):
            for b in range(a + 1, delta + 1):
                fixed[(a, b)] = 1 if (a, b) in hs else 0

    def elit(u: int, v: int) -> int:
        nonlocal top
        if u > v:
            u, v = v, u
        fv = fixed.get((u, v))
        if fv is not None:
            return T if fv == 1 else -T
        if (u, v) not in ev:
            top += 1
            ev[(u, v)] = top
        return ev[(u, v)]

    def add(lits: list[int]) -> None:
        out = []
        for x in lits:
            if x == T:
                return
            if x != -T:
                out.append(x)
        clauses.append(out if out else [T])
        if not out:
            clauses[-1:] = [[1], [-1]]

    for q in combinations(range(n), 4):
        add([-elit(x, y) for x, y in combinations(q, 2)])
    tri = {}
    for a, b, c in combinations(range(n), 3):
        ls = [elit(a, b), elit(a, c), elit(b, c)]
        if -T in ls:
            tri[(a, b, c)] = 0
        elif all(x == T for x in ls):
            tri[(a, b, c)] = T
        else:
            top += 1
            tv = top
            for x in ls:
                add([-tv, x])
            tri[(a, b, c)] = tv
    for S in combinations(range(n), k + 1):
        cl = [tri[t] for t in combinations(S, 3)]
        if T in cl:
            continue
        filt = [x for x in cl if x]
        if not filt:
            return top, [[1], [-1]]
        clauses.append(filt)
    for v in range(n):
        ls = [elit(v, u) for u in range(n) if u != v]
        fix1 = sum(1 for x in ls if x == T)
        free = [x for x in ls if x not in (T, -T)]
        ub = k - fix1
        if ub < len(free):
            top, c_hi = trimmed_sinz_atmost(free, ub, top)
            clauses.extend(c_hi)
        if delta is not None:
            lb = delta - fix1
            if lb > 0:
                top, c_lo = trimmed_sinz_atmost([-x for x in free], len(free) - lb, top)
                clauses.extend(c_lo)
    rows = list(range(delta + 1, n)) if delta is not None else list(range(n))
    for w1, w2 in zip(rows, rows[1:]):
        cols = [c for c in range(n) if c not in (w1, w2)]
        p = T
        for idx, c in enumerate(cols):
            a, b = elit(w1, c), elit(w2, c)
            add([-p, -a, b])
            if idx + 1 < len(cols):
                top += 1
                q = top
                add([-p, a, b, q])
                add([-p, -a, -b, q])
                p = q
    return top, clauses


def write_cnf(path: Path, nv: int, cls: list[list[int]], comment: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"c {comment}\np cnf {nv} {len(cls)}\n" + "\n".join(" ".join(map(str, c)) + " 0" for c in cls) + "\n", encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--emit-controls", default="")
    ap.add_argument("--emit-576-n19", default="")
    args = ap.parse_args()

    t18, tf8 = verify_graph(18, G18_EDGES, 8)
    assert len(G18_EDGES) == 72
    verify_graph(19, G18_EDGES, 9)
    e21 = [(u, v) for u in range(21) for v in range(u + 1, 21) if ((v - u) % 21) in CIRC21_CHORDS]
    t21, tf10 = verify_graph(21, e21, 10)
    counts = {d: len(enum_triangle_free(d)) for d in range(4, 9)}
    assert counts == {4: 7, 5: 14, 6: 38, 7: 107, 8: 410} and sum(counts.values()) == 576
    print(f"VERIFIED_OK: G18*(tris={t18}, tf8={tf8}, tf9=0), Circ21(tris={t21}, tf10={tf10}, tf11=0), n19_strata={counts}")

    if args.emit_controls:
        od = Path(args.emit_controls)
        write_cnf(od / "n14_k7_control_sat.cnf", *build_static_cmps_cnf(14, 7), "Erdos #620 (14,7) SAT control")
        write_cnf(od / "n15_k7_lower_unsat.cnf", *build_static_cmps_cnf(15, 7), "Erdos #620 (15,7) UNSAT lower bound")
    if args.emit_576_n19:
        od = Path(args.emit_576_n19)
        for d in range(4, 9):
            for hi, hed in enumerate(enum_triangle_free(d)):
                write_cnf(od / f"n19_k8_d{d}_h{hi:03d}.cnf", *build_static_cmps_cnf(19, 8, d, hed), f"n=19 k=8 d={d} h={hi} edges={hed}")
