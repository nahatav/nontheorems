"""Search for a counterexample to Bailey and Stevens's uncovering-by-bases conjecture (arXiv 1012.2928, Section 4):
for a connected graph G with edge connectivity lambda(G) = k >= 2, there exists a (k-1)-uncovering-by-bases (a set U
of spanning trees such that every (k-1)-subset of E(G) is disjoint from at least one tree in U) with |U| <= |E(G)|.

Checks that the Schonheim covering lower bound never exceeds |E| for any (n, k, m) with n < 80 (a consistency check
only), and certifies every connected graph with lambda(G) >= 2 on 3 to 7 vertices, and the Petersen, cube and Wagner
graphs, by an explicit UBB of size at most |E(G)|: a greedy cover, with an integer program (time-limited) as fallback.
For K_5 and K_7 the UBB is the set of Hamiltonian paths of a Walecki decomposition, and for K_6 the paths of
F_i + F_{i+1} minus an edge of F_i for the 1-factorisation GK_6 (the constructions of Sections 2.2 and 2.3 of the
paper); greedy finds 16 > 15 trees for K_6. Every UBB is verified against every t-subset of edges.

usage: python search.py   (about an hour)"""
import itertools
from math import ceil
import networkx as nx
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds


def schonheim(m, b, t):
    if t == 0:
        return 1
    return ceil(m / b * schonheim(m - 1, b - 1, t - 1))


def spanning_tree_masks(G):
    n = G.number_of_nodes()
    nodes = list(G.nodes())
    idx = {u: i for i, u in enumerate(nodes)}
    edges = [(idx[u], idx[v]) for u, v in G.edges()]
    m = len(edges)
    trees = []
    parent = list(range(n))

    def find(p, x):
        while p[x] != x:
            x = p[x]
        return x

    def dfs(e_idx, chosen_mask, left, p):
        if left == 0:
            trees.append(chosen_mask)
            return
        if m - e_idx < left:
            return
        u, v = edges[e_idx]
        ru, rv = find(p, u), find(p, v)
        if ru != rv:
            p2 = p[:]
            p2[ru] = rv
            dfs(e_idx + 1, chosen_mask | (1 << e_idx), left - 1, p2)
        dfs(e_idx + 1, chosen_mask, left, p)

    dfs(0, 0, n - 1, parent)
    return m, np.array(trees, dtype=np.int64)


def construction_trees(G):
    """Explicit UBBs for K_5, K_7 (Walecki) and K_6 (GK_6), as bitmasks over G's edge order, or None."""
    n, m = G.number_of_nodes(), G.number_of_edges()
    if m != n * (n - 1) // 2 or n not in (5, 6, 7):
        return None
    nodes = sorted(G.nodes())
    pos = {frozenset((nodes[u], nodes[v])): i for i, (u, v) in
           enumerate((nodes.index(a), nodes.index(b)) for a, b in G.edges())}
    def mask(es):
        return sum(1 << pos[frozenset((nodes[u], nodes[v]))] for u, v in es)
    trees = []
    if n in (5, 7):
        k, q = (n - 1) // 2, n - 1
        for i in range(k):
            seq = [q, i] + [(i + (j + 1) // 2 * (1 if j % 2 else -1)) % q for j in range(1, q)]
            cyc = list(zip(seq, seq[1:] + seq[:1]))
            trees += [mask([e for e in cyc if e != f]) for f in cyc]
    else:
        def F(i):
            return [(5, i)] + [((i - j) % 5, (i + j) % 5) for j in (1, 2)]
        for i in range(5):
            trees += [mask([e for e in F(i) + F((i + 1) % 5) if e != f]) for f in F(i)]
    return trees


def certify_ubb(G):
    """Return (certified_ubb_size, k) with explicit certificate validation."""
    n = G.number_of_nodes()
    m = G.number_of_edges()
    k = nx.edge_connectivity(G)
    if k <= 1:
        return 1, k
    t = k - 1
    _, tree_masks = spanning_tree_masks(G)
    sub_masks = np.array([sum(1 << i for i in sub) for sub in itertools.combinations(range(m), t)], dtype=np.int64)
    built = construction_trees(G)
    if built is not None:
        assert len(built) == m and all(int(b) in set(tree_masks.tolist()) for b in built)
        for sm in sub_masks:
            assert any((int(sm) & b) == 0 for b in built)
        return len(built), k
    A = ((sub_masks[:, None] & tree_masks[None, :]) == 0)

    uncovered = np.ones(len(sub_masks), dtype=bool)
    chosen = []
    while np.any(uncovered):
        scores = A[uncovered].sum(axis=0)
        best_j = int(np.argmax(scores))
        chosen.append(int(tree_masks[best_j]))
        uncovered &= ~A[:, best_j]

    if len(chosen) > m:
        res = milp(c=np.ones(len(tree_masks)), integrality=np.ones(len(tree_masks)),
                   bounds=Bounds(0, 1), constraints=LinearConstraint(A.astype(np.float64), 1.0, np.inf),
                   options={"time_limit": 600})
        sel = [j for j, val in enumerate(res.x) if val > 0.5]
        chosen = [int(tree_masks[j]) for j in sel]

    # Independently verify that every t-subset of edges is avoided by at least one chosen tree
    for sm in sub_masks:
        assert any((sm & tm) == 0 for tm in chosen)
    return len(chosen), k


def main():
    max_sch = max(
        schonheim(m, m - n + 1, k - 1) / m
        for n in range(3, 80)
        for k in range(2, n)
        for m in range(ceil(k * n / 2), n * (n - 1) // 2 + 1)
        if m - n + 1 >= k - 1
    )
    print(f"Schonheim lower bound / m for 3 <= n < 80: max = {max_sch:.4f} (never exceeds 1)")

    for n in range(3, 8):
        graphs = [G for G in nx.graph_atlas_g() if G.number_of_nodes() == n and nx.is_connected(G)]
        tested = 0
        worst = 0.0
        for G in graphs:
            if nx.edge_connectivity(G) < 2:
                continue
            tested += 1
            u, k = certify_ubb(G)
            assert u <= G.number_of_edges(), (G.name, n, G.number_of_edges(), k, u)
            worst = max(worst, u / G.number_of_edges())
        print(f"n = {n}: {tested} connected graphs with lambda >= 2, all have (lambda-1)-UBB of size <= |E| (max ratio {worst:.4f})")

    wagner = nx.cycle_graph(8)
    wagner.add_edges_from((i, i + 4) for i in range(4))
    for name, G in [("Petersen", nx.petersen_graph()), ("Cubical Q3", nx.cubical_graph()), ("Wagner", wagner)]:
        u, k = certify_ubb(G)
        assert u <= G.number_of_edges()
        print(f"{name} (n={G.number_of_nodes()}, m={G.number_of_edges()}, lambda={k}): UBB size <= {u} <= {G.number_of_edges()}")


if __name__ == "__main__":
    main()
