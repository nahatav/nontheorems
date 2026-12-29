"""Recheck of Conjecture 1.1 of Belhaiza, de Abreu, Hansen and Oliveira, "Variable neighborhood search for extremal
graphs. XI. Bounds on algebraic connectivity" (Graph Theory and Combinatorial Optimization, GERAD/Springer 2005):

  The connected graphs G != K_n with minimum algebraic connectivity (for given n and m) are all path-complete graphs.

A path-complete graph PC(n, p, t) (their Definition 1.1) is a clique K_{n-t}, a path v0 v1 ... vt with v0 in the clique,
and p edges from v1 to the clique (v1 v0 among them), 1 <= t <= n-2, 1 <= p <= n-t-1; it has C(n-t, 2) + p + t - 1
edges. For n = 7, m = 8 the only one is t = 4, p = 2.

Checks, exact where it matters:
  1. Two triangles joined through a middle vertex (n = 7, m = 8) has Laplacian polynomial
     x (x-3)^2 (x^2-6x+7) (x^2-4x+1), so algebraic connectivity 2 - sqrt 3.
  2. PC(7, 2, 4) has polynomial x (x-4) f(x) with f of degree 5, and f has no root in [0, 0.268], while 2 - sqrt 3 < 0.268
     (sympy root isolation), so its algebraic connectivity is larger.
  3. All connected 7-vertex graphs with 8 edges (from the networkx graph atlas, independent of nauty): the minimum is
     attained by the two-triangle graph alone.
  4. Two triangles joined by a path beat the path-complete graph with m = n + 1 for 7 <= n <= 14 (floating point,
     margins printed)."""
import networkx as nx
import numpy as np
import sympy as sp

x = sp.symbols('x')


def lap(G):
    V = sorted(G)
    return sp.Matrix([[G.degree(u) if u == v else (-1 if G.has_edge(u, v) else 0) for v in V] for u in V])


def alg(G):
    return float(np.linalg.eigvalsh(np.array(lap(G).tolist(), dtype=float))[1])


def pc(n, t, p):
    k = n - t
    G = nx.complete_graph(k)
    path = [0] + list(range(k, n))
    nx.add_path(G, path)
    for q in range(1, p):
        G.add_edge(path[1], q)
    return G


def pcs(n, m):
    return [(t, p) for t in range(1, n - 1) for p in range(1, n - t) if (n - t) * (n - t - 1) // 2 + p + t - 1 == m]


def two_triangles(n):
    """Triangles {0,1,2} and {n-3,n-2,n-1}, joined by the path 2, 3, ..., n-3."""
    G = nx.Graph([(0, 1), (1, 2), (0, 2), (n - 3, n - 2), (n - 2, n - 1), (n - 3, n - 1)])
    nx.add_path(G, range(2, n - 2))
    return G


H = two_triangles(7)
assert H.number_of_nodes() == 7 and H.number_of_edges() == 8 and nx.is_connected(H)
pH = sp.factor(lap(H).charpoly(x).as_expr())
assert sp.expand(pH - x * (x - 3) ** 2 * (x ** 2 - 6 * x + 7) * (x ** 2 - 4 * x + 1)) == 0, pH
aH = 2 - sp.sqrt(3)
# the smallest positive root of the polynomial is 2 - sqrt 3 (other factors: 3, 3 +- sqrt 2, 2 + sqrt 3)
assert all(r > aH for r in [3, 3 - sp.sqrt(2), 3 + sp.sqrt(2), 2 + sp.sqrt(3)])

assert pcs(7, 8) == [(4, 2)], pcs(7, 8)
P = pc(7, 4, 2)
assert P.number_of_edges() == 8 and nx.is_connected(P)
pP = sp.Poly(lap(P).charpoly(x).as_expr(), x)
f = sp.Poly(sp.quo(pP.as_expr(), x * (x - 4)), x)
assert sp.expand(f.as_expr() * x * (x - 4) - pP.as_expr()) == 0
c = sp.Rational(67, 250)  # 0.268 > 2 - sqrt 3 = 0.26795...
assert c > aH and f.count_roots(0, c) == 0, "a root of the path-complete polynomial lies at or below 0.268"
aP = alg(P)
print("n = 7, m = 8: two triangles through a middle vertex have a = 2 - sqrt 3 = %.6f;" % float(aH),
      "the only path-complete graph has a = %.6f" % aP)

best, arg = 9.0, []
count = 0
for G in nx.graph_atlas_g():
    if G.number_of_nodes() != 7 or G.number_of_edges() != 8 or not nx.is_connected(G):
        continue
    count += 1
    a = alg(G)
    if a < best - 1e-9:
        best, arg = a, [G]
    elif a < best + 1e-9:
        arg.append(G)
assert count == 67, count
assert len(arg) == 1 and nx.is_isomorphic(arg[0], H) and abs(best - float(aH)) < 1e-12
print("all 67 connected graphs on 7 vertices with 8 edges: the minimum %.6f is attained only by the two-triangle graph" % best)

for n in range(7, 15):
    (t, p), = pcs(n, n + 1)
    d = alg(pc(n, t, p)) - alg(two_triangles(n))
    assert d > 1e-6, (n, d)
    print("n = %2d, m = n+1: path-complete minus two-triangle = %.6f" % (n, d))
print("OK: Conjecture 1.1 of Belhaiza et al. fails at n = 7, m = 8")
