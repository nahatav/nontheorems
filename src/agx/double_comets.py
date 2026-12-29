"""R * a (Randic index times algebraic connectivity) for the path and every double comet DC(p, q), p >= q >= 2, on
n vertices, 10 <= n <= 60, against VNS 19 Conjecture 4. Prints the rows of Table 1 of
notes/vns19-randic-algebraic-connectivity.md. usage: python src/agx/double_comets.py"""
import numpy as np, networkx as nx


def dc(p, q, n):
    l = n - p - q; G = nx.path_graph(l)
    G.add_edges_from((0, l + i) for i in range(p)); G.add_edges_from((l - 1, l + p + i) for i in range(q))
    return G


def Ra(G):
    R = sum(1 / np.sqrt(G.degree(u) * G.degree(v)) for u, v in G.edges())
    return R * np.linalg.eigvalsh(nx.laplacian_matrix(G).toarray().astype(float))[1]


for n in range(10, 61):
    path = Ra(nx.path_graph(n))
    vals = [(Ra(dc(p, q, n)), p, q) for p in range(2, n) for q in range(2, p + 1) if n - p - q >= 2]
    best = min(vals); bal = min(v for v in vals if v[1] == v[2])
    tag = "path" if path < best[0] else ("balanced" if best[1] == best[2] else "UNBALANCED")
    print(f"{n:3d} path {path:.10f}  best balanced DC({bal[1]},{bal[2]}) {bal[0]:.10f}  best DC({best[1]},{best[2]}) {best[0]:.10f}  {tag}")
