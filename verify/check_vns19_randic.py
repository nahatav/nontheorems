"""Check: VNS 19 Conjecture 4 (R * a), Aouchiche, Caporossi and Hansen, MATCH 58 (2007).

"R . a is minimum for a path if n <= 9 and for a balanced double-comet (i.e., two equal sized stars joined by a
path) if n >= 10", where R is the Randic index and a the algebraic connectivity.

Everything compared here is a tree, so the inertia of L - xI is exact and cheap: eliminating leaves towards a root
creates no fill-in, and with x rational the pivots are Fractions. Counting negative pivots gives the number of
Laplacian eigenvalues below x, which brackets a(G) between two rationals. R is evaluated in interval arithmetic
(mpmath.iv). Each claim below is a strict inequality between certified intervals.

1. n = 37: the double comet DC(8, 7) has R * a below every balanced double comet DC(k, k), 2 <= k <= 17, and below
   the path P_37. So no balanced double comet is a minimiser at n = 37, however "double comet" is read.
2. n = 10, 11, 12, 13: the path is below every balanced double comet DC(k, k) with k >= 2.
"""
from fractions import Fraction
import sys

import mpmath
import networkx as nx
import numpy as np

mpmath.mp.dps = 50


def double_comet(a, b, n):
    """Path on n - a - b vertices, a leaves on one end vertex and b on the other."""
    l = n - a - b
    G = nx.path_graph(l)
    for i in range(a):
        G.add_edge(0, l + i)
    for i in range(b):
        G.add_edge(l - 1, l + a + i)
    return G


def below(G, x):
    """Number of Laplacian eigenvalues of the tree G that are < x (x a Fraction), by exact leaf elimination."""
    root = 0
    order = list(nx.dfs_postorder_nodes(G, root))
    parent = {root: None}
    for u, v in nx.dfs_edges(G, root):
        parent[v] = u
    d = {v: Fraction(G.degree(v)) - x for v in G}
    neg = 0
    for v in order:  # children before parents
        if d[v] == 0:
            raise ValueError("zero pivot; choose another x")
        if d[v] < 0:
            neg += 1
        p = parent[v]
        if p is not None:
            d[p] -= Fraction(1) / d[v]
    return neg


def a_interval(G):
    """Rationals lo < a(G) < hi, certified by inertia counts."""
    A = nx.to_numpy_array(G, nodelist=sorted(G), dtype=float)  # dense, so scipy is not needed
    L = np.diag(A.sum(axis=1)) - A
    mu = np.linalg.eigvalsh(L)[1]
    eps = Fraction(1, 10**10)
    lo = Fraction(mu).limit_denominator(10**14) - eps
    hi = Fraction(mu).limit_denominator(10**14) + eps
    assert below(G, lo) == 1 and below(G, hi) == 2, "bracket failed"
    return lo, hi


def R_interval(G):
    iv = mpmath.iv
    iv.dps = 50
    s = iv.mpf(0)
    for u, v in G.edges():
        s += 1 / iv.sqrt(iv.mpf(G.degree(u) * G.degree(v)))
    return s


def Ra_interval(G):
    lo, hi = a_interval(G)
    R = R_interval(G)
    iv = mpmath.iv
    return R * iv.mpf([mpmath.mpf(lo.numerator) / lo.denominator, mpmath.mpf(hi.numerator) / hi.denominator])


def check(G, others, label):
    g = Ra_interval(G)
    for name, H in others:
        h = Ra_interval(H)
        if not g.b < h.a:
            print("FAIL:", label, "not below", name, g, h)
            return False
    print(f"  {label}: R*a in [{float(g.a):.12f}, {float(g.b):.12f}], below all {len(others)} others")
    return True


def main():
    ok = True
    n = 37
    G = double_comet(8, 7, n)
    others = [(f"DC({k},{k})", double_comet(k, k, n)) for k in range(2, (n - 2) // 2 + 1)] + [("P37", nx.path_graph(n))]
    print("n = 37:")
    ok &= check(G, others, "DC(8,7)")
    for n in (10, 11, 12, 13):
        others = [(f"DC({k},{k})", double_comet(k, k, n)) for k in range(2, (n - 2) // 2 + 1)]
        print(f"n = {n}:")
        ok &= check(nx.path_graph(n), others, f"P{n}")
    if ok:
        print("OK: VNS 19 Conjecture 4 (R*a) fails: at n = 37 no balanced double comet is a minimiser,"
              " and for 10 <= n <= 13 the path beats every balanced double comet")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
