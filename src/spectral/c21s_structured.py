"""Cazenave's C21s (arXiv 2611.03879): energy E >= n - 1 + delta for graphs with non-singular adjacency matrix.
Equality holds at K_n, so a counterexample should be dense with low energy. Three searches (floating point):

    python src/spectral/c21s_structured.py near 8 40          # K_n minus H, H every graph with <= 8 edges, n <= 40
    python src/spectral/c21s_structured.py unions 30000       # complements of unions of copies of 1 to 4 small graphs
    python src/spectral/c21s_structured.py anneal 16 9 20000  # simulated annealing over all graphs of order n
"""
import math, random, sys, time, warnings
import numpy as np, networkx as nx
warnings.filterwarnings("ignore")

def near(M, NMAX):
    levels = [[nx.Graph([(0, 1)])]]
    for m in range(2, M + 1):
        new = {}; 
        for H in levels[-1]:
            k = H.number_of_nodes(); cands = []
            for u in range(k):
                for v in range(u + 1, k):
                    if not H.has_edge(u, v): cands.append((u, v))
                cands.append((u, k))
            cands.append((k, k + 1))
            for e in cands:
                F = H.copy(); F.add_edge(*e); h = nx.weisfeiler_lehman_graph_hash(F, iterations=4)
                bucket = new.setdefault(h, [])
                if not any(nx.is_isomorphic(F, X) for X in bucket): bucket.append(F)
        levels.append([X for b in new.values() for X in b])
    Hs = [H for L in levels for H in L]; print(len(Hs), "graphs H with 1 to", M, "edges", flush=True)
    t0 = time.time(); best = []; cnt = 0; sing = 0
    for H in Hs:
        k = H.number_of_nodes(); B = nx.to_numpy_array(H)
        for n in range(max(k, 4), NMAX + 1):
            A = np.ones((n, n)) - np.eye(n); A[:k, :k] -= B
            ev = np.linalg.eigvalsh(A)
            if np.abs(ev).min() < 1e-7: sing += 1; continue
            if not nx.is_connected(nx.from_numpy_array(A)): continue
            cnt += 1; s = np.abs(ev).sum() - (n - 1 + A.sum(1).min())
            best.append((s, n, nx.to_graph6_bytes(H, header=False).decode().strip()))
    best.sort(); print(cnt, "nonsingular graphs tested,", sing, "singular, %.0fs" % (time.time() - t0))
    for b in best[:10]: print("slack %.6f n=%d H=%s" % b)
    for n in (10, 15, 20, 25, 30, 40):
        m = [b for b in best if b[1] == n]
        if m: print("n=%d: %d graphs, smallest slack %.6f (H=%s)" % (n, len(m), min(m)[0], min(m)[2]))


def unions(trials):
    comps = [G for G in nx.graph_atlas_g() if 1 <= G.number_of_nodes() <= 5 and nx.is_connected(G)]
    names = [nx.to_graph6_bytes(G, header=False).decode().strip() for G in comps]
    def slack_of(H):
        A = 1 - nx.to_numpy_array(H) - np.eye(H.number_of_nodes())
        ev = np.linalg.eigvalsh(A)
        if np.abs(ev).min() < 1e-8: return None
        n = len(A); d = A.sum(1).min()
        return np.abs(ev).sum() - (n - 1 + d)
    rng = random.Random(3); best = []; cnt = 0; t0 = time.time()
    for trial in range(trials):
        r = rng.randint(1, 4); types = rng.sample(range(len(comps)), r)
        mult = [rng.randint(1, 10) for _ in types]
        H = nx.Graph(); 
        for t, m in zip(types, mult):
            for _ in range(m): H = nx.disjoint_union(H, comps[t])
        n = H.number_of_nodes()
        if n < 4 or n > 40: continue
        G = nx.complement(H)
        if not nx.is_connected(G): continue
        s = slack_of(H); 
        if s is None: continue
        cnt += 1; best.append((s, n, tuple(sorted(zip([names[t] for t in types], mult)))))
    best.sort(); print(cnt, "nonsingular connected complements in %.0fs" % (time.time() - t0))
    seen = set()
    for b in best:
        if b[2] in seen: continue
        seen.add(b[2]); print("%.6f n=%d %s" % b)
        if len(seen) >= 12: break


def slack(A):
    ev = np.linalg.eigvalsh(A)
    if np.abs(ev).min() < 1e-6: return None
    d = A.sum(1)
    if d.min() == 0: return None
    return np.abs(ev).sum() - (len(A) - 1 + d.min())
def run(n, seed, steps, dens):
    rng = random.Random(seed)
    A = np.zeros((n, n))
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < dens: A[i, j] = A[j, i] = 1
    cur = slack(A); cur = 99 if cur is None else cur; best = (cur, A.copy())
    for it in range(steps):
        T = 0.3 * (1 - it / steps) + 1e-4
        i, j = rng.sample(range(n), 2); A[i, j] = A[j, i] = 1 - A[i, j]
        v = slack(A)
        if v is not None and nx.is_connected(nx.from_numpy_array(A)) and (v < cur or rng.random() < math.exp((cur - v) / T)): cur = v
        else: A[i, j] = A[j, i] = 1 - A[i, j]
        if cur < best[0]: best = (cur, A.copy())
    return best

def anneal(n, seeds, steps):
    out = []
    for sd in range(seeds):
        v, A = run(n, sd, steps, [0.3, 0.6, 0.85][sd % 3]); G = nx.from_numpy_array(A)
        out.append((round(float(v), 8), int(A.sum() / 2), nx.is_isomorphic(G, nx.complete_graph(n))))
    out.sort(); print(f"n={n}: best (slack, edges, is K_n):", out[:6], flush=True)

if __name__ == "__main__":
    m = sys.argv[1]; a = list(map(int, sys.argv[2:]))
    {"near": near, "unions": unions, "anneal": anneal}[m](*a)
