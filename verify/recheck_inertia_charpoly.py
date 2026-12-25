"""Second independent check of arXiv 1709.04009 (written 25 Dec 2026): eigenvalue counts by exact root counting (Sturm) on
each irreducible factor of the characteristic polynomial, with multiplicity. usage: python verify/recheck_inertia_charpoly.py"""
import sympy as sp, networkx as nx
x = sp.symbols('x')
def counts(H):
    A = sp.Matrix(nx.to_numpy_array(H, nodelist=sorted(H.nodes()), dtype=int).tolist())
    c, facs = sp.factor_list(A.charpoly(x).as_expr())
    inside = neg = 0
    for f, m in facs:                     # irreducible factors over Q, each counted with its multiplicity
        f = sp.Poly(f, x)
        z0 = 1 if f.eval(0) == 0 else 0; z1 = 1 if f.eval(-1) == 0 else 0
        inside += m * (f.count_roots(-1, 0) - z0 - z1)
        neg += m * (f.count_roots(-10**6, 0) - z0)
    return inside, neg
G = nx.from_graph6_bytes(b"KCOapYS^Txzr"); n = 12
i1, n1 = counts(G); i2, n2 = counts(nx.complement(G))
print(f"eigenvalues in (-1,0): {i1} > {(n-1)/2}: {i1 > (n-1)/2};  n-(G) + n-(complement) = {n1} + {n2} = {n1+n2} > {3*(n-1)/2}: {n1+n2 > 3*(n-1)/2}")
