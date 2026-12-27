"""Aouchiche and Hansen, Two Laplacians for the distance matrix of a graph (LAA 439, 2013; GERAD G-2011-77),
Conjecture 5.3, second part: for connected G on n >= 4 vertices, n != 7, the second largest distance Laplacian
eigenvalue satisfies dL2(G) <= dL2(P_n), with equality if and only if G is the path.
At n = 5 the spider with legs 1, 1, 2 (a vertex of degree 3 with two leaves and a path of length 2) has dL2 = 10 =
dL2(P_5), so the equality case fails. At n = 4 the star K_{1,3} has dL2 = 7 > 6 = dL2(P_4), so the inequality
itself fails there. Exact: factored characteristic polynomials (sympy)."""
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

# n = 4: the star K_{1,3} beats the path, so the inequality itself fails at the smallest order the conjecture covers.
star, P4, C4 = nx.star_graph(3), nx.path_graph(4), nx.cycle_graph(4)
(f1, r1), (f2, r2), (f3, r3) = spectrum(star), spectrum(P4), spectrum(C4)
print(f"K13:    {f1}   dL2 = {r1[1]}")
print(f"P4:     {f2}   dL2 = {r2[1]}")
print(f"C4:     {f3}   dL2 = {r3[1]}")
assert r1[1] == 7 and r2[1] == 6 and r3[1] == 6
print("OK: dL2(K_{1,3}) = 7 > dL2(P4) = 6, so the inequality fails at n = 4")
