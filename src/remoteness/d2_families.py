"""arXiv 1805.09661, Problem 4: lambda_2(D) <= n/2 - 2 for connected graphs. The paper proves it for diameter 2, so only
diameter >= 3 matters. Floating point (numpy); a violation would need exact confirmation.

    python src/remoteness/d2_families.py families      # near-complete-bipartite families of diameter >= 3, n <= 53
    python src/remoteness/d2_families.py edge          # K_{a,b} minus one edge, a up to 400
    python src/remoteness/d2_families.py climb 10,10 10,11
"""
import itertools, random, sys
import numpy as np, networkx as nx
from scipy.sparse.csgraph import shortest_path

def excess(A, min_diam=3):
    D = shortest_path(A, unweighted=True)
    if np.isinf(D).any() or D.max() < min_diam: return None
    return np.linalg.eigvalsh(D)[-2] - (len(A) / 2 - 2)

def families():
    rng = random.Random(1); best = {}
    def rec(name, G):
        e = excess(nx.to_numpy_array(G))
        if e is None: return
        n = G.number_of_nodes(); k = ("odd" if n % 2 else "even", name)
        if k not in best or e > best[k][0]: best[k] = (e, n)
    for a in range(3, 26):
        for b in (a, a + 1, a + 2):
            n = a + b
            for m in range(1, min(a, b) + 1):
                G = nx.complete_bipartite_graph(a, b); G.remove_edges_from([(i, a + i) for i in range(m)]); rec("K_ab minus a matching", G)
            for s in range(1, b):
                G = nx.complete_bipartite_graph(a, b); G.remove_edges_from([(0, a + j) for j in range(s)]); rec("K_ab minus a star", G)
            G = nx.complete_bipartite_graph(a, b); G.add_edge(0, n); rec("K_ab plus a pendant vertex", G)
            for _ in range(30):
                G = nx.complete_bipartite_graph(a, b); E = list(G.edges()); rng.shuffle(E)
                G.remove_edges_from(E[:rng.randint(1, max(1, len(E) // 4))]); rec("K_ab minus random edges", G)
    for (par, name), (e, n) in sorted(best.items()): print(f"{par} n, {name}: best excess {e:+.5f} (n = {n})")

def edge():
    for a in (5, 10, 25, 50, 100, 200, 400):
        for b in (a, a + 1):
            G = nx.complete_bipartite_graph(a, b); G.remove_edge(0, a)
            print(f"K_{a},{b} minus an edge: excess {excess(nx.to_numpy_array(G)):+.6f}")

def climb_from(A):
    cur = excess(A); n = len(A); steps = 0
    while True:
        best = (cur, None)
        for i, j in itertools.combinations(range(n), 2):
            A[i, j] = A[j, i] = 1 - A[i, j]; v = excess(A); A[i, j] = A[j, i] = 1 - A[i, j]
            if v is not None and v > best[0] + 1e-12: best = (v, (i, j))
        if best[1] is None: return cur, steps
        i, j = best[1]; A[i, j] = A[j, i] = 1 - A[i, j]; cur = best[0]; steps += 1

def climb(pairs):
    for a, b in pairs:
        G1 = nx.complete_bipartite_graph(a, b); G1.remove_edge(0, a)
        G2 = nx.complete_bipartite_graph(a, b); G2.add_edge(0, a + b)
        G3 = nx.complete_bipartite_graph(a, b); G3.remove_edges_from([(i, a + i) for i in range(min(a, b))])
        for name, G in (("K_ab - e", G1), ("K_ab + pendant", G2), ("K_ab - perfect matching", G3)):
            A = nx.to_numpy_array(G); v0 = excess(A); v, s = climb_from(A)
            print(f"({a},{b}) start {name}: {v0:+.5f} -> best {v:+.5f} after {s} flips", flush=True)

if __name__ == "__main__":
    m = sys.argv[1]
    if m == "families": families()
    elif m == "edge": edge()
    else: climb([tuple(map(int, s.split(","))) for s in sys.argv[2:]])
