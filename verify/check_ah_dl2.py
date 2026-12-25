"""Aouchiche and Hansen, Two Laplacians for the distance matrix of a graph (LAA 439, 2013; GERAD G-2011-77),
Conjecture 5.3, second part: for connected G on n >= 4 vertices, n != 7, the second largest distance Laplacian
eigenvalue satisfies dL2(G) <= dL2(P_n), with equality if and only if G is the path.
At n = 5 the spider with legs 1, 1, 2 (a vertex of degree 3 with two leaves and a path of length 2) has dL2 = 10 =
dL2(P_5), so the equality case fails. Exact: factored characteristic polynomials (sympy)."""
import networkx as nx, numpy as np, sympy as sp

x = sp.symbols('x')


def spectrum(G):
    D = np.array(nx.floyd_warshall_numpy(G)).astype(int)
    P = sp.Matrix(np.diag(D.sum(1)) - D).charpoly(x).as_expr()
    roots = sorted(sp.Poly(P, x).all_roots(), key=lambda r: float(r), reverse=True)
    return sp.factor(P), roots


P5 = nx.path_graph(5)
spider = nx.Graph([(0, 1), (0, 2), (0, 3), (3, 4)])
fp, rp = spectrum(P5); fs, rs = spectrum(spider)
print(f"P5:     {fp}   dL2 = {rp[1]}")
print(f"spider: {fs}   dL2 = {rs[1]}")
assert rp[1] == 10 and rs[1] == 10 and not nx.is_isomorphic(P5, spider)
print("OK: dL2(spider S(1,1,2)) = dL2(P5) = 10, so the path is not the unique maximiser at n = 5")
