"""Check: Conjecture 5 of Caporossi, Chasset and Furtula (Some conjectures and properties on distance energy,
Les Cahiers du GERAD G-2009-64): for a connected graph on n vertices with (n-2)(n-3)/2 <= m <= n(n-3)/2 edges,
ED(G) <= 4n(n^2 - 2m - n)/(n^2 - 2m), where ED is the sum of the absolute values of the distance eigenvalues.

F_n: a clique K_{n-3}, a vertex x joined to n - 5 of its vertices, and a path x y z; m = (n-2)(n-3)/2 exactly.
The distance matrix has trace 0, so ED = 2 * (sum of the positive eigenvalues), and ED > b iff that sum exceeds b/2.
The eigenvalues are isolated in rational intervals of width 1e-12 from the integer characteristic polynomial (sympy),
so the comparison is exact. Checked for 6 <= n <= 10, and for the path P_5 (graph6 DQo), n = 5, m = 4, the lowest point of the range.
"""
import sys
from fractions import Fraction

import networkx as nx
import sympy as sp

x = sp.symbols("x")


def F(n):
    G = nx.complete_graph(n - 3)
    a, b, c = n - 3, n - 2, n - 1
    G.add_edges_from((a, i) for i in range(n - 5))
    G.add_edges_from([(a, b), (b, c)])
    return G


def positive_sum_interval(G):
    D = sp.Matrix(nx.floyd_warshall_numpy(G).astype(int).tolist())
    p = sp.Poly(D.charpoly(x).as_expr(), x)
    lo = hi = Fraction(0)
    for (l, h), mult in p.intervals(eps=sp.Rational(1, 10**12)):
        if h <= 0:
            continue
        assert l > 0, "interval straddles 0"
        lo += mult * Fraction(int(l.p), int(l.q))
        hi += mult * Fraction(int(h.p), int(h.q))
    return lo, hi


def bound(n, m):
    return Fraction(4 * n * (n * n - 2 * m - n), n * n - 2 * m)


def main():
    ok = True
    cases = [(n, F(n)) for n in range(6, 11)] + [(5, nx.from_graph6_bytes(b"DQo"))]
    for n, G in cases:
        m = G.number_of_edges()
        assert nx.is_connected(G) and (n - 2) * (n - 3) // 2 <= m <= n * (n - 3) // 2
        lo, hi = positive_sum_interval(G)
        b = bound(n, m)
        fails = 2 * lo > b
        print(f"  n = {n}, m = {m}: ED in [{float(2 * lo):.9f}, {float(2 * hi):.9f}], bound {float(b):.9f}, exceeds: {fails}")
        ok &= fails
    if ok:
        print("OK: CCF Conjecture 5 fails for F_n, 6 <= n <= 10, and at n = 5")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
