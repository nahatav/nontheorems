"""Check: the Table 9 row q1/a of the AutoGraphiX survey G-2013-12 (from Hansen and Lucas), listed as structural open:
the maximum of q1/a (signless Laplacian index over algebraic connectivity) over connected graphs on n vertices is
attained by the kite Ki(n, ceil(n/3) + 1), a clique K_p with a path on the other n - p vertices.

At n = 9 the printed kite is Ki(9, 4), and Ki(9, 5) has a larger ratio: 44.1488 > 42.9837. Exact: q1 and a are roots
of integer characteristic polynomials, isolated in rational intervals by sympy, and the two ratios' intervals are
disjoint. Also checked in floating point for the kite family: the printed kite is not the best kite for every n from
14 to 60.
"""
import math
import sys
from fractions import Fraction

import networkx as nx
import numpy as np
import sympy as sp

x = sp.symbols("x")


def kite(n, p):
    G = nx.complete_graph(p)
    prev = 0
    for i in range(p, n):
        G.add_edge(prev, i)
        prev = i
    return G


def root_interval(M, which):
    """Rational interval around the largest (which=-1) or second smallest (which=1) eigenvalue of integer matrix M."""
    p = sp.Poly(sp.Matrix(M).charpoly(x).as_expr(), x)
    roots = sorted(sp.Poly(p).intervals(eps=sp.Rational(1, 10**12)), key=lambda iv: iv[0][0])
    flat = []
    for (lo, hi), mult in roots:
        flat += [(lo, hi)] * mult
    return flat[which]


def ratio_interval(G):
    A = nx.to_numpy_array(G, dtype=int)
    D = np.diag(A.sum(1))
    qlo, qhi = root_interval((A + D).tolist(), -1)
    alo, ahi = root_interval((D - A).tolist(), 1)
    assert alo > 0
    return Fraction(int(qlo.p), int(qlo.q)) / Fraction(int(ahi.p), int(ahi.q)), Fraction(int(qhi.p), int(qhi.q)) / Fraction(int(alo.p), int(alo.q))


def main():
    ok = True
    lo5, hi5 = ratio_interval(kite(9, 5))
    lo4, hi4 = ratio_interval(kite(9, 4))
    print(f"  Ki(9,5): q1/a in [{float(lo5):.10f}, {float(hi5):.10f}]")
    print(f"  Ki(9,4): q1/a in [{float(lo4):.10f}, {float(hi4):.10f}]  (the printed extremal graph)")
    ok &= lo5 > hi4

    def qa(G):
        A = nx.to_numpy_array(G); d = A.sum(1)
        return np.linalg.eigvalsh(A + np.diag(d))[-1] / np.linalg.eigvalsh(np.diag(d) - A)[1]
    bad = [n for n in range(14, 61) if max(range(2, n + 1), key=lambda p: qa(kite(n, p))) == math.ceil(n / 3) + 1]
    print("  orders 14..60 where the printed kite is the best kite:", bad)
    ok &= not bad
    if ok:
        print("OK: Ki(9,5) has larger q1/a than the printed Ki(9,4)")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
