"""Cameron and Mol, Conjecture 1.2 (arXiv 1911.05794): every connected non-complete graph has a missing edge whose
addition raises the mean subtree order. Checks that the necklace R(5, 3) -- three copies of K_5 minus an edge joined in
a ring -- is a counterexample, in exact integer arithmetic, by two independent methods:

  1. Kirchhoff: N = sum over vertex sets X of tau(G[X]) and S = sum |X| tau(G[X]), with tau the number of spanning
     trees (Bareiss determinant of a reduced Laplacian). Adding the edge xy changes only the sets containing x and y.
     One missing edge is taken from each orbit of the automorphism group.
  2. The frontier dynamic program of src/subtree/frontier.py, over every missing edge.

Adding xy raises the mean if and only if D = (S' - S) N - S (N' - N) > 0. Takes about a minute.

    python verify/check_cameron_mol_necklace.py
"""
import itertools, os, sys
import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "subtree"))
from frontier import subtree_NS


def necklace(m, k):
    """k copies of K_m minus the edge {a_i, b_i}, with b_i joined to a_(i+1); vertex m i + j is vertex j of block i."""
    G = nx.Graph()
    for i in range(k):
        B = range(m * i, m * i + m)
        G.add_edges_from(e for e in itertools.combinations(B, 2) if e != (m * i, m * i + 1))
        G.add_edge(m * i + 1, m * ((i + 1) % k))
    return G


def det(M):
    """Exact determinant of an integer matrix (Bareiss)."""
    M = [row[:] for row in M]; n = len(M); sign = 1; prev = 1
    for i in range(n - 1):
        if M[i][i] == 0:
            r = next((r for r in range(i + 1, n) if M[r][i]), None)
            if r is None: return 0
            M[i], M[r] = M[r], M[i]; sign = -sign
        for r in range(i + 1, n):
            for c in range(i + 1, n):
                M[r][c] = (M[r][c] * M[i][i] - M[r][i] * M[i][c]) // prev
        prev = M[i][i]
    return sign * M[n - 1][n - 1] if n else 1


def tau(G, X):
    X = sorted(X)
    if len(X) == 1: return 1
    H = G.subgraph(X)
    if not nx.is_connected(H): return 0
    idx = {v: i for i, v in enumerate(X[1:])}
    L = [[0] * len(idx) for _ in idx]
    for v in X[1:]:
        L[idx[v]][idx[v]] = H.degree(v)
        for w in H[v]:
            if w in idx: L[idx[v]][idx[w]] = -1
    return det(L)


def kirchhoff(G):
    V = list(G); N = S = 0
    for r in range(1, len(V) + 1):
        for X in itertools.combinations(V, r):
            t = tau(G, X); N += t; S += t * r
    return N, S


def kirchhoff_gain(G, x, y):
    """(N' - N, S' - S) for G + xy: only vertex sets containing both x and y change."""
    H = G.copy(); H.add_edge(x, y); rest = [v for v in G if v not in (x, y)]; dN = dS = 0
    for r in range(len(rest) + 1):
        for Y in itertools.combinations(rest, r):
            X = Y + (x, y); t = tau(H, X) - tau(G, X); dN += t; dS += t * len(X)
    return dN, dS


G = necklace(5, 3)
n = G.number_of_nodes()
assert n == 15 and G.number_of_edges() == 30 and all(d == 4 for _, d in G.degree()) and nx.is_connected(G)
assert nx.is_isomorphic(G, nx.from_graph6_bytes(b"N?`CQGoa``TOPSTOED?"))
auts = list(GraphMatcher(G, G).isomorphisms_iter())
missing = [frozenset(e) for e in itertools.combinations(G, 2) if not G.has_edge(*e)]
orbits = {}
for e in missing:
    orbits.setdefault(min(tuple(sorted(a[v] for v in e)) for a in auts), []).append(e)
print(f"R(5,3): n = {n}, 30 edges, 4-regular, {len(auts)} automorphisms, {len(missing)} missing edges in {len(orbits)} orbits")

# method 1: Kirchhoff, one missing edge per orbit
N, S = kirchhoff(G)
print(f"Kirchhoff: N = {N}, S = {S}, mean = {S / N:.6f}")
worst = None
for rep in orbits:
    dN, dS = kirchhoff_gain(G, *rep); D = dS * N - S * dN
    assert D < 0, rep
    gap = (S + dS) / (N + dN) - S / N
    worst = max(worst or (gap, rep), (gap, rep))
    print(f"  add {rep} (orbit of {len(orbits[rep])}): change in mean {gap:+.6f}")

# method 2: the frontier program, every missing edge
order = {v: i for i, v in enumerate(nx.utils.reverse_cuthill_mckee_ordering(G))}
E = [(order[u], order[v]) for u, v in G.edges()]
assert subtree_NS(n, E) == (N, S)
for e in missing:
    x, y = (order[v] for v in e)
    N2, S2 = subtree_NS(n, E + [(x, y)])
    assert (S2 - S) * N - S * (N2 - N) < 0, tuple(e)
print(f"frontier: same N and S; all {len(missing)} additions lower the mean (least drop {-worst[0]:.6f})")
print("R(5,3) is a counterexample to Cameron and Mol's Conjecture 1.2")
