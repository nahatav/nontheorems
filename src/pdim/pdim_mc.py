"""Monte Carlo estimate of the probabilistic mixed metric dimension pdim_m(G) (arXiv 2612.35538, Conjecture 8.1).

Landmarks are independent uniform vertices (with repetition); pdim_m is the expected number of placements until the
landmarks resolve every vertex and every edge, with d(s, uv) = min(d(s, u), d(s, v)). Exact values for n <= 10 come from
pdim.cpp; this script compares large graphs with the cycle of the same order.

    python src/pdim/pdim_mc.py RUNS
"""
import sys, math
import numpy as np
from scipy.sparse.csgraph import shortest_path

def signatures(A):
    D = shortest_path(A, unweighted=True).astype(np.int64)
    E = np.transpose(np.nonzero(np.triu(A)))
    return np.concatenate([D, np.minimum(D[:, E[:, 0]], D[:, E[:, 1]])], axis=1)   # row s: distances to every element

def resolves(sig, S):
    X = sig[sorted(set(S))].T
    return len(np.unique(X, axis=0)) == len(X)

def sample(sig, runs, rng):
    n, tot = len(sig), 0
    for _ in range(runs):
        S, labels, k, base = [], np.zeros(sig.shape[1], dtype=np.int64), 0, int(sig.max()) + 2
        seen = set()
        while True:
            s = int(rng.integers(n)); k += 1
            if s not in seen:
                seen.add(s)
                _, labels = np.unique(labels * base + sig[s], return_inverse=True)
                if labels.max() + 1 == sig.shape[1]: break
            if k > 50 * n: break
        tot += k
    return tot / runs

def exact_via_counts(sig):
    """Exact pdim_m by enumerating all vertex subsets (only for small n): sum_k N_k / C(n,k) * n/(n-k)."""
    n = len(sig); total = 0.0
    from itertools import combinations
    for k in range(0, n):
        bad = sum(1 for S in combinations(range(n), k) if k == 0 or not resolves(sig, S))
        total += bad / math.comb(n, k) * n / (n - k)
    return total

if __name__ == "__main__":
    sys.path.insert(0, __file__.rsplit("src", 1)[0] + "src/structured")
    import library, networkx as nx
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    rng = np.random.default_rng(7)
    def cyc(n):
        A = np.zeros((n, n), dtype=np.int8)
        for i in range(n): A[i, (i + 1) % n] = A[(i + 1) % n, i] = 1
        return A
    # control: exact value of C_10 from the counts formula, and the Monte Carlo estimate
    print("C10 exact", round(exact_via_counts(signatures(cyc(10))), 6), "MC", round(sample(signatures(cyc(10)), 20000, rng), 4), flush=True)
    cands = {}
    for name, A in library.gen_petersen(80): cands[name] = A
    for d in range(3, 7): cands[f"Q{d}"] = library.nxA(nx.hypercube_graph(d))
    for a in range(2, 9):
        for b in range(a, 12): cands[f"grid{a}x{b}"] = library.nxA(nx.grid_2d_graph(a, b)); cands[f"torus{a}x{b}"] = library.nxA(nx.grid_2d_graph(a, b, periodic=True)) if a > 2 else None
    for n in range(12, 65, 4):
        cands[f"P{n}"] = library.nxA(nx.path_graph(n)); cands[f"ladder{n}"] = library.nxA(nx.ladder_graph(n // 2))
        cands[f"C{n}(1,2)"] = library.nxA(nx.circulant_graph(n, [1, 2])); cands[f"Mobius{n}"] = library.nxA(nx.circulant_graph(n, [1, n // 2]))
        cands[f"C{n} again"] = library.nxA(nx.cycle_graph(n))   # a second sample of the cycle: shows the noise
        cands[f"tadpole{n}"] = library.nxA(nx.lollipop_graph(3, n - 3))
    cref, rows = {}, []
    for name, A in cands.items():
        if A is None or len(A) < 11 or len(A) > 100: continue
        n = len(A)
        if n not in cref: cref[n] = sample(signatures(cyc(n)), runs, rng)
        v = sample(signatures(A), runs, rng); rows.append((v - cref[n], name, n, v, cref[n]))
    rows.sort()
    for r in rows[:25]: print("%+.3f  %-14s n=%3d  pdim=%.3f  cycle=%.3f" % r, flush=True)
