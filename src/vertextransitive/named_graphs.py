"""Vertex-transitive test graphs for the Dupuis-Wagon conjecture, one per line: name n m u v u v ...
Usage: gen.py controls|poly|gp|lcf|all"""
import sys, itertools, numpy as np, networkx as nx
phi = (1 + 5 ** 0.5) / 2
def out(name, G):
    G = nx.convert_node_labels_to_integers(G)
    print(name, G.number_of_nodes(), G.number_of_edges(), ' '.join(f'{u} {v}' for u, v in G.edges()))
def mindist_graph(P):
    P = np.array(P); D = np.linalg.norm(P[:, None] - P[None], axis=2); np.fill_diagonal(D, np.inf)
    d = D.min(); G = nx.Graph(); G.add_nodes_from(range(len(P)))
    for i, j in zip(*np.where(D < d * (1 + 1e-6))):
        if i < j: G.add_edge(int(i), int(j))
    return G
def truncate(P):
    # combinatorial truncation of the convex polyhedron with vertices P (edges = shortest distances)
    P = [np.array(p) for p in P]; G = mindist_graph(P); T = nx.Graph()
    for a in G:
        nb = list(G[a]); z = P[a] / np.linalg.norm(P[a]); x = P[nb[0]] - P[a]; x -= x.dot(z) * z; x /= np.linalg.norm(x); y = np.cross(z, x)
        nb.sort(key=lambda b: np.arctan2((P[b] - P[a]).dot(y), (P[b] - P[a]).dot(x)))
        for i, b in enumerate(nb):
            T.add_edge((a, b), (a, nb[(i + 1) % len(nb)])); T.add_edge((a, b), (b, a))
    return T
def rot(axis, ang):
    a = np.array(axis, float); a /= np.linalg.norm(a); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K
def closure(gens):
    key = lambda M: tuple(np.round(M, 6).flatten()); G = {key(np.eye(3)): np.eye(3)}; frontier = [np.eye(3)]
    while frontier:
        new = []
        for A in frontier:
            for g in gens:
                B = g @ A; k = key(B)
                if k not in G: G[k] = B; new.append(B)
        frontier = new
    return list(G.values())
ICO = closure([rot((0, 1, phi), 2 * np.pi / 5), rot((1, 1, 1), 2 * np.pi / 3)])
ICO = ICO + [-M for M in ICO]
OCT = closure([rot((0, 0, 1), np.pi / 2), rot((1, 1, 1), 2 * np.pi / 3)]); OCT = OCT + [-M for M in OCT]
def orbit(seed, grp):
    pts = {}
    for M in grp:
        p = M @ np.array(seed, float); pts[tuple(np.round(p, 6))] = p
    return list(pts.values())
def poly():
    assert len(ICO) == 120 and len(OCT) == 48
    out('truncated_icosahedron', mindist_graph(orbit((0, 1, 3 * phi), ICO)))
    out('truncated_dodecahedron', truncate(orbit((1, 1, 1), ICO)))
    out('rhombicosidodecahedron', mindist_graph(orbit((1, 1, phi ** 3), ICO)))
    out('truncated_icosidodecahedron', truncate(orbit((0, 0, phi), ICO)))
    out('icosidodecahedron', mindist_graph(orbit((0, 0, phi), ICO)))
    out('truncated_cuboctahedron', mindist_graph(orbit((1, 1 + 2 ** .5, 1 + 2 * 2 ** .5), OCT)))
    out('rhombicuboctahedron', mindist_graph(orbit((1, 1, 1 + 2 ** .5), OCT)))
    out('truncated_cube', mindist_graph(orbit((2 ** .5 - 1, 1, 1), OCT)))
    out('truncated_octahedron', mindist_graph(orbit((0, 1, 2), OCT)))
    # snub cube and snub dodecahedron: rotation group orbit of a seed chosen so all edges are equal
    from scipy.optimize import minimize
    for name, grp, deg in (('snub_cube', closure([rot((0, 0, 1), np.pi / 2), rot((1, 1, 1), 2 * np.pi / 3)]), 5),
                           ('snub_dodecahedron', ICO[:60], 5)):
        def f(x):
            P = np.array(orbit(x, grp)); D = np.sort(np.linalg.norm(P[:, None] - P[None], axis=2), axis=1)[:, 1:deg + 1]
            return np.var(D[0]) * 1e4 + (np.linalg.norm(x) - 1) ** 2
        best = None
        for s in range(200):
            x0 = np.random.default_rng(s).normal(size=3); r = minimize(f, x0, method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-16, 'maxiter': 20000})
            if best is None or r.fun < best.fun: best = r
        G = mindist_graph(orbit(best.x, grp))
        if all(d == deg for _, d in G.degree()): out(name, G)
        else: print('#', name, 'not found', file=sys.stderr)
def gp():
    for n in range(5, 121):
        for k in range(1, (n - 1) // 2 + 1):
            if (k * k) % n in (1, n - 1):
                out(f'GP({n},{k})', nx.generalized_petersen_graph(n, k) if hasattr(nx, 'generalized_petersen_graph') else gpg(n, k))
def gpg(n, k):
    G = nx.Graph()
    for i in range(n): G.add_edge(('o', i), ('o', (i + 1) % n)); G.add_edge(('o', i), ('i', i)); G.add_edge(('i', i), ('i', (i + k) % n))
    return G
def lcf():
    L = {'Dyck_F032A': ([5, -5, 13, -13], 8), 'LCF_15_m15_x20': ([15, -15], 20), 'LCF_m7_7_x24': ([-7, 7], 24),
         'Foster_F090A': ([17, -9, 37, -37, 9, -17], 15), 'Tutte8cage_F030A': ([-13, -9, 7, -7, 9, 13], 5),
         'Nauru_F024A': ([5, -9, 7, -7, 9, -5], 4), 'F056B_KleinCubic': None}
    for name, v in L.items():
        if v is None: continue
        s, r = v; G = nx.LCF_graph(len(s) * r, s, r); out(name, G)
def controls():
    out('dodecahedron', nx.dodecahedral_graph()); out('petersen', nx.petersen_graph()); out('cube', nx.hypercube_graph(3))
    out('C6', nx.cycle_graph(6)); out('C7', nx.cycle_graph(7)); out('K5', nx.complete_graph(5)); out('K33', nx.complete_bipartite_graph(3, 3))
    out('prism5', nx.circular_ladder_graph(5)); out('desargues', nx.desargues_graph()); out('heawood', nx.heawood_graph())
    out('coxeter', nx.LCF_graph(28, [0], 1) if False else coxeter()); out('domino_not_VT', nx.grid_2d_graph(2, 3))
def coxeter():
    # Coxeter graph: vertices = 3-subsets... use the standard construction from the Fano plane antiflags
    lines = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]
    V = [(p, L) for L in lines for p in range(7) if p not in L]
    # antiflags (p, L) adjacent when ... use the definition: 28 vertices = 3-element subsets of a 7-set that are not
    # lines; adjacent when disjoint
    S = [frozenset(c) for c in itertools.combinations(range(7), 3) if tuple(sorted(c)) not in {tuple(sorted(l)) for l in lines}]
    G = nx.Graph(); G.add_nodes_from(S)
    for a, b in itertools.combinations(S, 2):
        if not (a & b): G.add_edge(a, b)
    return G
if __name__ == '__main__':
    w = sys.argv[1]
    for f in ([controls, poly, gp, lcf] if w == 'all' else [globals()[w]]): f()
