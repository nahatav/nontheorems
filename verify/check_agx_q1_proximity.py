"""Check: the row q1 * pi <= 2n - 2 (extremal graph K_n, listed as open) of Table 9 of the AutoGraphiX survey
G-2013-12, from Hansen and Lucas. q1 is the signless Laplacian index and pi the proximity (least average distance
from a vertex). Exact: pi is a Fraction, and q1 > (2n - 2)/pi is decided by counting real roots of the characteristic
polynomial of Q = D + A above that rational (q1 is the largest root).

ICQRDitlW: K6 on {0, 3, 5, 7, 8, 9}, vertex 2 joined to 7, 8, 9, and the path 2 6 1 4; n = 10, m = 21, pi = 5/3,
q1 = 10.8102, q1 * pi = 18.0170 > 18. The kite Ki(11, 6) (K6 with a path of 5 more vertices) gives 20.44 > 20.
"""
import sys
from fractions import Fraction

import networkx as nx
import sympy as sp

x = sp.symbols("x")


def kite(n, k):
    G = nx.complete_graph(k)
    prev = 0
    for i in range(k, n):
        G.add_edge(prev, i)
        prev = i
    return G


def exceeds(G):
    n = G.number_of_nodes()
    nodes = list(G)
    Q = sp.zeros(n, n)
    for i, u in enumerate(nodes):
        Q[i, i] = G.degree(u)
        for j, v in enumerate(nodes):
            if G.has_edge(u, v):
                Q[i, j] = 1
    p = sp.Poly(Q.charpoly(x).as_expr(), x)
    d = dict(nx.all_pairs_shortest_path_length(G))
    pi = min(Fraction(sum(d[v].values()), n - 1) for v in G)
    b = sp.Rational(2 * n - 2) / sp.Rational(pi.numerator, pi.denominator)
    return p.count_roots(b, None) >= 1 and p.eval(b) != 0, pi, p


def main():
    ok = True
    for name, G in (("ICQRDitlW", nx.from_graph6_bytes(b"ICQRDitlW")), ("Ki(11,6)", kite(11, 6))):
        e, pi, p = exceeds(G)
        print(f"  {name}: n = {G.number_of_nodes()}, m = {G.number_of_edges()}, pi = {pi}, q1 * pi > {2 * G.number_of_nodes() - 2}: {e}")
        ok &= e
    if ok:
        print("OK: q1 * pi <= 2n - 2 fails at n = 10 (ICQRDitlW) and n = 11 (kite Ki(11,6))")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
