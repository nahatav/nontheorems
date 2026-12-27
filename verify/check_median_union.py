"""Acharya, Jiang and Zhang, arXiv 2603.27434, Conjecture 6.4: for every real d >= 2, the median eigenvalues of any graph
of average degree at most d are at most sqrt(d-1) in absolute value. The median eigenvalues of a graph on n vertices are
lambda_h and lambda_l with h = floor((n+1)/2), l = ceil((n+1)/2), eigenvalues in decreasing order; graphs need not be
connected (the paper's own example for d < 2 is a disjoint union).

G = Petersen graph + the 4 x 4 rook's graph K4 x K4 (disjoint union): n = 26, m = 63, average degree 63/13.
Its characteristic polynomial is (x-6)(x-3)(x-2)^6(x-1)^5(x+2)^13, so lambda_14 = -2, while sqrt(63/13 - 1) = sqrt(50/13) < 2.
More generally, a Petersen graphs and b rook's graphs fail whenever a <= b < 5a/4.  Exact arithmetic (sympy).
"""
import sympy as sp
import networkx as nx

x = sp.symbols("x")
P = nx.petersen_graph()
R = nx.convert_node_labels_to_integers(nx.cartesian_product(nx.complete_graph(4), nx.complete_graph(4)))
for H, poly in ((P, (x - 3) * (x - 1) ** 5 * (x + 2) ** 4), (R, (x - 6) * (x - 2) ** 6 * (x + 2) ** 9)):
    A = sp.Matrix(nx.to_numpy_array(H, dtype=int).tolist())
    assert sp.expand(A.charpoly(x).as_expr() - poly) == 0

def check(a, b):
    n, m = 10 * a + 16 * b, 15 * a + 48 * b
    ev = sorted([3] * a + [1] * (5 * a) + [-2] * (4 * a) + [6] * b + [2] * (6 * b) + [-2] * (9 * b), reverse=True)
    h, l = (n + 1) // 2, (n + 2) // 2
    d = sp.Rational(2 * m, n)
    worst = max(abs(ev[h - 1]), abs(ev[l - 1]))
    return worst ** 2 > d - 1 and d >= 2, (n, m, d, ev[h - 1], ev[l - 1])

ok, (n, m, d, lh, ll) = check(1, 1)
assert ok and (n, m, d, lh, ll) == (26, 63, sp.Rational(63, 13), 1, -2)
for a in range(1, 30):
    for b in range(a, (5 * a - 1) // 4 + 1):
        assert check(a, b)[0], (a, b)
    assert not check(a, a - 1)[0] and not check(a, -(-5 * a // 4))[0]
print("OK: Petersen + K4xK4 has average degree 63/13 and median eigenvalue -2, beyond sqrt(50/13); a copies + b copies fail exactly when a <= b < 5a/4")
