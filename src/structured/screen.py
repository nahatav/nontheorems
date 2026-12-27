"""Screen the structured library (library.py) against the open spectral and distance conjectures of the registry.

Each check returns a margin: negative means the graph violates the statement (floating point; anything flagged is
rechecked exactly before it counts). The smallest margin per conjecture is reported with its graph, so near misses
show where to look next. Equality-case claims are reported separately ("eq").

    python src/structured/screen.py [nmax] [workers] > out.json
"""
import json, math, sys, time
from multiprocessing import Pool
import numpy as np
import networkx as nx
from scipy.sparse.csgraph import shortest_path

sys.path.insert(0, __file__.rsplit("src", 1)[0] + "src/structured")
TOL = 1e-7

def eigs(M): return np.linalg.eigvalsh(M.astype(float))

def nlap(A):
    d = A.sum(1).astype(float); s = np.where(d > 0, 1 / np.sqrt(np.where(d > 0, d, 1)), 0)
    return np.diag((d > 0).astype(float)) - s[:, None] * A * s[None, :]

def comp(A): return (1 - A - np.eye(len(A), dtype=np.int8)).astype(np.int8)

def pineapple(n, q):
    A = np.zeros((n, n), dtype=np.int8); A[:q, :q] = 1; np.fill_diagonal(A, 0)
    A[0, q:] = A[q:, 0] = 1; return A

def path(n):
    A = np.zeros((n, n), dtype=np.int8)
    for i in range(n - 1): A[i, i + 1] = A[i + 1, i] = 1
    return A

_ref = {}
def ref(key, n):
    if (key, n) in _ref: return _ref[key, n]
    if key == "lsd":                                     # K1 join (K_s u K_{s+1}), n = 2s + 2
        s = (n - 2) // 2; A = np.zeros((n, n), dtype=np.int8)
        A[1:s + 1, 1:s + 1] = 1; A[s + 1:, s + 1:] = 1; np.fill_diagonal(A, 0); A[0, 1:] = A[1:, 0] = 1
        v = sorted(eigs(nlap(A)))[1] + sorted(eigs(nlap(comp(A))))[1]
    elif key == "dl2path":
        D = shortest_path(path(n), unweighted=True); v = sorted(eigs(np.diag(D.sum(1)) - D))[-2]
    elif key == "lepine":
        A = pineapple(n, 1 + 2 * n // 3); L = np.diag(A.sum(1)) - A; mu = eigs(L); v = np.abs(mu - A.sum() / n).sum()
    _ref[key, n] = v; return v

def is_path(A): d = A.sum(1); return len(A) >= 2 and A.sum() == 2 * (len(A) - 1) and d.max() <= 2
def is_balanced_kab(A):
    n = len(A); d = A.sum(1)
    return n % 2 == 0 and (d == n // 2).all() and nx.is_bipartite(nx.from_numpy_array(A))

def check(item):
    name, A = item
    n = len(A); m = int(A.sum()) // 2; deg = A.sum(1).astype(int); out = {}
    def put(key, margin, eq=False):
        out[key] = (float(margin), bool(eq))
    lam = eigs(A); C = comp(A); lamc = eigs(C)
    conn = bool(nx.is_connected(nx.from_numpy_array(A)))
    # 1 inertia product (arXiv 2505.07305)
    put("inertia", (lam > -1e-9).sum() * (lamc > -1e-9).sum() - n)
    # 2 FKK (normalized lambda2, n >= 5)
    nl = sorted(eigs(nlap(A))); nlc = sorted(eigs(nlap(C)))
    if n >= 5: put("fkk", max(nl[1], nlc[1]) - 2 / (n - 1))
    # 5 median eigenvalues with isolated-vertex padding (arXiv 2603.27434)
    best = 9.0
    for side in (lam, -lam):
        for t in sorted({round(abs(x), 9) for x in side if x < -1 - 1e-9}):
            c = int((side <= -t + 1e-9).sum())
            if 2 * c >= n: best = min(best, math.sqrt(max(2.0, m / c) - 1) - t)
    put("median", best)
    # 6, 7, 14 Brouwer, signless Brouwer, Lew 7.1 (+ signless)
    mu = np.sort(eigs(np.diag(deg) - A))[::-1]; q = np.sort(eigs(np.diag(deg) + A))[::-1]
    k = np.arange(1, n + 1); Sm = np.cumsum(mu); Sq = np.cumsum(q)
    put("brouwer", np.min(m + k * (k + 1) / 2 - Sm))
    sl = m + k * (k + 1) / 2 - Sq; jmin = int(np.argmin(sl))
    star_or_tri = (m == n - 1 and deg.max() == n - 1) or (m == 3 and (lam > 1.99).any())
    put("signless", sl[jmin], eq=bool(abs(sl[jmin]) < 1e-8 and not (jmin == 0 and star_or_tri)))
    dsort = np.sort(deg)[::-1]
    lew = np.array([m + kk / 2 + 0.5 * np.minimum(dsort[:kk], kk).sum() for kk in k])
    put("lew71", np.min(lew - Sm)); put("lew71q", np.min(lew - Sq))
    # 15 square energy
    if conn:
        sp = float((lam[lam > 0] ** 2).sum())
        if m >= n + 1: put("sq12", sp - n)
        if (np.diag(np.linalg.matrix_power(A.astype(np.int64), 3)) > 0).any(): put("sq94", sp - n)
    if not conn:
        return name, n, out
    D = shortest_path(A, unweighted=True); ecc = D.max(1); diam = int(ecc.max()); rad = int(ecc.min()); tr = D.sum(1)
    dl = eigs(D)
    # 3 Liu-Sun-Das (even n, connected)
    if n % 2 == 0 and n >= 4:
        v = nl[1] + nlc[1] - ref("lsd", n); put("lsd", v, eq=abs(v) < 1e-8)
    # 4 survivors of arXiv 2611.03879
    E = np.abs(lam).sum(); LE = np.abs(mu - 2 * m / n).sum()
    if n <= 30:
        alpha = max(len(c) for c in nx.find_cliques(nx.from_numpy_array(C))) if m < n * (n - 1) // 2 else 1
        put("N2", E - 2 * (n - alpha)); put("N2b", LE - 2 * (n - alpha))
    if np.abs(lam).min() > 1e-9: put("C21s", E - (n - 1 + deg.min()))
    R = sum(1 / math.sqrt(deg[u] * deg[v]) for u, v in zip(*np.nonzero(np.triu(A))))
    put("CH", R - (rad + math.sqrt(2) - 1.5))
    # 8 second distance eigenvalue
    v = n / 2 - 2 - dl[-2]; put("p4", v, eq=abs(v) < 1e-8 and not is_balanced_kab(A))
    # 9 Aouchiche-Hansen dL2
    if n >= 4 and n != 7:
        v = ref("dl2path", n) - sorted(eigs(np.diag(tr) - D))[-2]; put("ahdl2", v, eq=abs(v) < 1e-8 and not is_path(A) and n != 5)
    # 10 Mojallal
    worst = 9e9
    for kk in range(n // 2 + 1, n - 1):
        M = kk * (kk + 1) / 2 + n - kk - 1
        worst = min(worst, (2 * kk / n) * m + (2 * (n - kk) / n) * M - (n - kk - 1) - Sm[kk - 1])
    if worst < 9e9: put("mojallal", worst)
    if n > 4: v = ref("lepine", n) - LE; put("lepine", v, eq=abs(v) < 1e-8)
    # 11 BHS bounds 44 and 46 (m_i = average neighbour degree)
    mi = (A @ deg) / np.maximum(deg, 1); b44 = b46 = -9e9
    for u, w in zip(*np.nonzero(np.triu(A))):
        du, dw = deg[u], deg[w]
        x = 2 * ((du - 1) ** 2 + (dw - 1) ** 2 + mi[u] * mi[w] - du * dw); y = 2 * (du * du + dw * dw) - 16 * du * dw / (mi[u] + mi[w]) + 4
        if x >= 0: b44 = max(b44, 2 + math.sqrt(x))
        if y >= 0: b46 = max(b46, 2 + math.sqrt(y))
    put("bhs44", b44 - mu[0]); put("bhs46", b46 - mu[0])
    # 12 Lin-Das-Wu Theorem 3.2
    rho = tr.max() / (n - 1); put("ldw32", -(diam * diam - diam) / (2 * (n - 1)) - (rho + dl[0]))
    # 13 Barrett-Evans-Hall-Kempton Conjecture 1
    kk = (ecc >= 3).sum() / 2; f = (n - kk + 1 - math.sqrt((n - kk + 1) ** 2 - 4 * (n - 2 * kk))) / 2
    put("behk1", sorted(mu)[1] - f)
    # 16 AutoGraphiX ecc - remoteness
    bound = (3 * n + 1) * (n - 1) / (4 * n) - n / 2 if n % 2 else (n - 1) / 4 - 1 / (4 * n - 4)
    put("agx", bound - (ecc.mean() - rho))
    # 17 DeLaVina-Waller
    if diam >= 3 and n == 2 * diam + 1: put("dlw", n * (n * n - 1) / 8 - D.sum() / 2)
    return name, n, out

def main():
    import library
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 120; workers = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    best, near, viol, eqs, count, t0 = {}, {}, {}, {}, 0, time.time()
    with Pool(workers) as pool:
        for name, n, out in pool.imap_unordered(check, library.graphs(nmax), chunksize=64):
            count += 1
            for key, (mg, eq) in out.items():
                if key not in best or mg < best[key][0]: best[key] = (mg, name, n)
                if mg > 1e-6 and (key not in near or mg < near[key][0]): near[key] = (mg, name, n)
                if mg < -TOL: viol.setdefault(key, []).append((mg, name, n))
                if eq: eqs.setdefault(key, []).append((name, n))
    res = {"graphs": count, "seconds": round(time.time() - t0),
           "smallest_margin": {k: v for k, v in sorted(best.items())}, "closest_non_tie": {k: v for k, v in sorted(near.items())},
           "violations": {k: sorted(v)[:25] for k, v in viol.items()}, "violation_counts": {k: len(v) for k, v in viol.items()},
           "equality_flags": {k: v[:25] for k, v in eqs.items()}}
    print(json.dumps(res, indent=1))

if __name__ == "__main__":
    main()
