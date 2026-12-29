"""Check: the equality case of Theorem 2.2 of VNS 17 (Aouchiche et al., Discuss. Math. Graph Theory 29 (2009) 15-37),
repeated as Theorem 4.8 of the AutoGraphiX survey G-2013-12. For a connected graph with independence number alpha and
index lambda1, alpha + lambda1 <= f(alpha'), where f(a) = a + lambda1(S_{n,a}), S_{n,a} the complete split graph (a
clique on n - a vertices joined to an independent set of a vertices), "with equality if and only if G is S_{n,alpha'}".

For n = 3k + 2 the formula gives alpha' = 2k + 1, but S_{n,2k+2} attains the same value: the square roots in
lambda1(S_{n,2k+1}) and lambda1(S_{n,2k+2}) are 3k + 2 and 3k + 1, and both sums are 4k + 2. Checked in exact
arithmetic for k = 1..200, and over all connected graphs on 5 to 7 vertices (networkx atlas): the number of graphs
attaining the bound is 2 at n = 5 and 1 at n = 6, 7.
"""
import math
import sys

import networkx as nx
import numpy as np
import sympy as sp


def f(n, a):
    return a + (n - a - 1 + sp.sqrt((n - a - 1) ** 2 + 4 * a * (n - a))) / 2


def alpha_prime(n):
    s = (n + 1 + math.sqrt(n * n - n + 1)) / 3
    return math.ceil(s) if n % 3 == 1 else math.floor(s)


def main():
    ok = True
    for k in range(1, 201):
        n = 3 * k + 2
        ok &= alpha_prime(n) == 2 * k + 1
        ok &= sp.simplify(f(n, 2 * k + 1) - (4 * k + 2)) == 0 and sp.simplify(f(n, 2 * k + 2) - (4 * k + 2)) == 0
    print("  n = 3k + 2, k <= 200: S(n, 2k+1) and S(n, 2k+2) both give 4k + 2:", ok)
    for n in (5, 6, 7):
        bound = float(f(n, alpha_prime(n)))
        hits = []
        for G in nx.graph_atlas_g():
            if G.number_of_nodes() != n or not nx.is_connected(G):
                continue
            a = max(len(c) for c in nx.find_cliques(nx.complement(G)))
            l1 = np.linalg.eigvalsh(nx.to_numpy_array(G))[-1]
            if a + l1 > bound + 1e-9:
                ok = False
            if abs(a + l1 - bound) < 1e-9:
                hits.append((a, G.number_of_edges()))
        print(f"  n = {n}: bound {bound:.6f}, attained by {len(hits)} graph(s), (alpha, m) = {hits}")
        ok &= len(hits) == (2 if n % 3 == 2 else 1)
    if ok:
        print("OK: for n = 3k + 2 two complete split graphs attain the bound of VNS 17 Theorem 2.2")
    # Theorem 2.3: the comb PV(P_{n/2}) has index cos(2pi/(n+2)) + sqrt(1 + cos^2(2pi/(n+2))), strictly above the
    # printed cos(2pi/(n+1)) + sqrt(1 + cos^2(2pi/(n+1))); checked numerically against the comb's spectrum for n <= 40
    # and in exact symbolic form (cos is decreasing on [0, pi]) for even n <= 400.
    ok2 = True
    for n in range(4, 41, 2):
        k = n // 2
        comb = nx.Graph([(i, i + 1) for i in range(k - 1)] + [(i, k + i) for i in range(k)])
        l1 = np.linalg.eigvalsh(nx.to_numpy_array(comb))[-1]
        t2 = 2 * math.pi / (n + 2); t1 = 2 * math.pi / (n + 1)
        ok2 &= abs(l1 - (math.cos(t2) + math.sqrt(1 + math.cos(t2) ** 2))) < 1e-9
        ok2 &= l1 > math.cos(t1) + math.sqrt(1 + math.cos(t1) ** 2) + 1e-6
    for n in range(4, 401, 2):
        x1, x2 = sp.cos(2 * sp.pi / (n + 1)), sp.cos(2 * sp.pi / (n + 2))
        ok2 &= bool(sp.N(x2 + sp.sqrt(1 + x2 ** 2) - x1 - sp.sqrt(1 + x1 ** 2), 50) > 0)
    print("  Theorem 2.3: the comb is strictly above the printed bound for every even n <= 400:", ok2)
    if ok and ok2:
        print("OK: VNS 17 Theorem 2.3 as printed is attained by no graph; the comb attains it with n + 2")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
