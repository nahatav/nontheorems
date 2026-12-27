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
# Second check, independent of networkx and sympy: build both graphs by hand (the Petersen graph as the Kneser graph
# K(5,2), the rook's graph as cells sharing exactly one coordinate) and get each eigenvalue's multiplicity as the
# nullity of A - tI over the rationals. The multiplicities add up to n, so this is the whole spectrum.
from fractions import Fraction
from itertools import combinations as comb
V = [("P", frozenset(s)) for s in comb(range(5), 2)] + [("R", (i, j)) for i in range(4) for j in range(4)]
def adj(a, b):
    if a[0] != b[0] or a == b: return 0
    if a[0] == "P": return int(not (a[1] & b[1]))
    return int((a[1][0] == b[1][0]) != (a[1][1] == b[1][1]))
A = [[adj(a, b) for b in V] for a in V]; n = len(V); m = sum(map(sum, A)) // 2
def rank(M):
    M = [[Fraction(v) for v in r] for r in M]; rk = 0
    for c in range(len(M[0])):
        piv = next((r for r in range(rk, len(M)) if M[r][c] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for r in range(len(M)):
            if r != rk and M[r][c] != 0:
                f = M[r][c] / M[rk][c]; M[r] = [u - f * w for u, w in zip(M[r], M[rk])]
        rk += 1
    return rk
mult = {t: n - rank([[A[i][j] - (t if i == j else 0) for j in range(n)] for i in range(n)]) for t in (6, 3, 2, 1, -2)}
assert (n, m) == (26, 63) and mult == {6: 1, 3: 1, 2: 6, 1: 5, -2: 13} and sum(mult.values()) == n
ev = sorted((t for t, k in mult.items() for _ in range(k)), reverse=True)
assert ev[13 - 1] == 1 and ev[14 - 1] == -2 and 4 > sp.Rational(2 * m, n) - 1
print("OK: Petersen + K4xK4 has average degree 63/13 and median eigenvalue -2, beyond sqrt(50/13); a copies + b copies fail exactly when a <= b < 5a/4")
