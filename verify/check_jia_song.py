"""Recheck of the counterexamples to the Jia–Song conjecture (J. Inequal. Appl. 2018, Conjecture 3.8):
for a connected graph G on n >= 4 vertices other than K_n and K_n - e,
    rho + d2 >= n/(n-1) + (n - 1 - sqrt((n-1)^2 + 8))/2,   equality only for K_n minus two disjoint edges,
where rho is the remoteness (largest average distance from a vertex) and d2 the second largest distance eigenvalue.

Independent of src/remoteness/js.c: distances by networkx, eigenvalues by numpy, and every sign decided exactly by sympy
(closed forms for the families, real-root counting of the characteristic polynomial for single graphs)."""
import networkx as nx, numpy as np, sympy as sp


def bound(n):
    return sp.Rational(n, n - 1) + ((n - 1) - sp.sqrt((n - 1) ** 2 + 8)) / 2


def exact_check(G):
    """True iff rho + d2 < bound exactly: at most one distance eigenvalue exceeds bound - rho."""
    n = G.number_of_nodes(); D = sp.Matrix(np.array(nx.floyd_warshall_numpy(G)).astype(int))
    rho = sp.Rational(max(sum(D.row(i)) for i in range(n)), n - 1); x0 = bound(n) - rho
    x = sp.symbols('x'); roots = sp.Poly(D.charpoly(x).as_expr(), x).real_roots()
    return sum(1 for r in roots if sp.N(r - x0, 80) > 0) <= 1, rho


def hub_and_cliques(*sizes):
    H = nx.Graph()
    for s in sizes: H = nx.disjoint_union(H, nx.complete_graph(s))
    H.add_node('hub'); H.add_edges_from(('hub', v) for v in range(sum(sizes))); return H


# 1. The bowtie (K_1 joined to two copies of K_2), 5 vertices: margin 3/4 + sqrt(6) - sqrt(41)/2 < 0.
bow = nx.from_graph6_bytes(b"DQ{"); assert nx.is_isomorphic(bow, hub_and_cliques(2, 2))
below, rho = exact_check(bow)
margin = sp.Rational(3, 2) + (5 - sp.sqrt(41)) / 2 - bound(5)
print(f"bowtie: rho = {rho}, d2 = (5 - sqrt(41))/2, margin = {sp.nsimplify(margin)} = {float(margin):.6f}; below bound: {below}")
assert below and sp.simplify(margin - (sp.Rational(3, 4) + sp.sqrt(6) - sp.sqrt(41) / 2)) == 0 and margin < 0

# 2. The exhaustive hits of src/remoteness/js.c for n = 7, 9, 10, rechecked exactly.
for g6, sizes in [("FQhVw", (3, 3)), ("HQhTQj~", (4, 4)), ("IQhTQii~w", (4, 5))]:
    G = nx.from_graph6_bytes(g6.encode()); assert nx.is_isomorphic(G, hub_and_cliques(*sizes))
    below, rho = exact_check(G); print(f"{g6}: K_1 + K_{sizes[0]} + K_{sizes[1]}, n = {G.number_of_nodes()}, below bound: {below}"); assert below

# 3. The odd family K_1 + 2K_k (n = 2k + 1): rho = 3/2 and d2 = ((3k-1) - sqrt(9k^2+2k+1))/2 (numpy agrees for k <= 12);
#    the margin is negative for every k checked and tends to -1/6.
k = sp.symbols('k', positive=True)
mf = sp.Rational(3, 2) + ((3 * k - 1) - sp.sqrt(9 * k ** 2 + 2 * k + 1)) / 2 - (sp.Rational(1) + 1 / (2 * k) + (2 * k - sp.sqrt(4 * k ** 2 + 8)) / 2)
for kk in range(2, 13):
    H = hub_and_cliques(kk, kk); D = np.array(nx.floyd_warshall_numpy(H)); ev = np.sort(np.linalg.eigvalsh(D))[::-1]
    assert abs(D.sum(1).max() / (2 * kk) - 1.5) < 1e-12 and abs(ev[1] - float(((3 * kk - 1) - np.sqrt(9 * kk * kk + 2 * kk + 1)) / 2)) < 1e-9
assert all(sp.N(mf.subs(k, kk), 60) < 0 for kk in range(2, 1001))
print(f"odd family: margin negative for k = 2..1000, limit {sp.limit(mf, k, sp.oo)}")

# 4. The even family K_1 + K_k + K_(k+1) (n = 2k + 2), from the n = 10 hit: below the bound for k = 4..30 (exact).
ev_ok = [kk for kk in range(4, 31) if exact_check(hub_and_cliques(kk, kk + 1))[0]]
print(f"even family: below the bound for k = {ev_ok[0]}..{ev_ok[-1]} ({len(ev_ok)} of {30 - 3})"); assert ev_ok == list(range(4, 31))

# 5. The stated equality case does not fit the printed bound: K_n - e meets it exactly, K_n - 2e is strictly above.
for n in range(5, 9):
    Ke = nx.complete_graph(n); Ke.remove_edge(0, 1)
    K2e = nx.complete_graph(n); K2e.remove_edges_from([(0, 1), (2, 3)])
    for name, G in [("K_n - e", Ke), ("K_n - 2e", K2e)]:
        D = sp.Matrix(np.array(nx.floyd_warshall_numpy(G)).astype(int)); rho = sp.Rational(max(sum(D.row(i)) for i in range(n)), n - 1)
        evs = sorted(D.eigenvals(multiple=True), key=lambda z: float(sp.N(z)), reverse=True)
        diff = sp.simplify(rho + evs[1] - bound(n))
        if n == 5: print(f"{name}, n = 5: rho + d2 - bound = {diff}")
        assert (diff == 0) if name == "K_n - e" else (diff > 0)
print("OK: the bowtie and both families are below the Jia–Song bound; the stated equality case does not match it")
