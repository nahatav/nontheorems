"""Writes site/data.js: the counterexample graphs of notes/, with a drawing for each, for the figures on the project page.
usage: python docs/figures/make_site_data.py"""
import itertools, json, math, os, networkx as nx, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def fit(G, pos):
    """Scale a layout into the unit square, centred, keeping its proportions; vertices in label order."""
    P = np.array([pos[v] for v in sorted(G)], float); lo, hi = P.min(0), P.max(0); s = (hi - lo).max()
    return (P - (lo + hi) / 2) / s + 0.5

def clearance(G, P):
    """The least distance between two vertices, or between a vertex and an edge it is not on."""
    V = sorted(G); at = dict(zip(V, P)); best = min(np.linalg.norm(at[a] - at[b]) for a, b in itertools.combinations(V, 2))
    for u, w in G.edges():
        d = at[w] - at[u]
        for v in V:
            if v not in (u, w):
                t = min(1, max(0, (at[v] - at[u]) @ d / (d @ d))); best = min(best, np.linalg.norm(at[v] - at[u] - t * d))
    return best

def layout(G, seeds=300):
    C = [nx.kamada_kawai_layout(G), nx.circular_layout(G)] + [nx.spring_layout(G, seed=s, iterations=120) for s in range(seeds)]
    if nx.check_planarity(G)[0]: C.append(nx.kamada_kawai_layout(G, pos=nx.planar_layout(G)))
    return max((fit(G, p) for p in C), key=lambda P: clearance(G, P))

def named(G, pos=None, **extra):
    P = fit(G, pos) if pos else layout(G)
    return dict(n=len(G), edges=sorted(sorted(e) for e in G.edges()), pos=[[round(float(x), 3), round(1 - float(y), 3)] for x, y in P], **extra)

g6 = lambda s: nx.from_graph6_bytes(s)
bowtie = nx.Graph([(0, 1), (0, 2), (1, 2), (0, 3), (0, 4), (3, 4)])
tree = nx.Graph([(0, 1), (1, 2), (2, 3), (3, 4), (3, 5)])
comb = nx.Graph([(i, i + 1) for i in range(4)] + [(i, i + 5) for i in range(5)])
smith = g6(b"FEhf?"); ring = {v: (math.sin(math.pi * k / 3), math.cos(math.pi * k / 3)) for k, v in enumerate([0, 3, 1, 5, 2, 4])}
agf = g6(b"KJ?GY?B?[?o@")
median = nx.disjoint_union(nx.petersen_graph(), nx.convert_node_labels_to_integers(
    nx.cartesian_product(nx.complete_graph(4), nx.complete_graph(4))))   # Petersen graph and the 4 x 4 rook's graph
mpos = {k: (1.4 * math.cos(math.radians(90 - 72 * k)), -1.4 * math.sin(math.radians(90 - 72 * k))) for k in range(5)}
mpos.update({k + 5: (0.7 * math.cos(math.radians(90 - 72 * k)), -0.7 * math.sin(math.radians(90 - 72 * k))) for k in range(5)})
mpos.update({10 + 4 * i + j: (2.4 + 0.95 * j, -1.42 + 0.95 * i) for i in range(4) for j in range(4)})
NAMED = dict(
    bowtie=named(bowtie, {0: (0, 0), 1: (-1, .6), 2: (-1, -.6), 3: (1, .6), 4: (1, -.6)}),
    tree=named(tree, {0: (0, 0), 1: (1, 0), 2: (2, 0), 3: (3, 0), 4: (3.8, .7), 5: (3.8, -.7)}),
    comb=named(comb, {**{i: (i, 0) for i in range(5)}, **{i + 5: (i, -1) for i in range(5)}}),
    smith=named(smith, {**ring, 6: (0, 0)}),
    wowii=named(g6(b"K_??ww[XJNNd")), wocjan=named(g6(b"KCOapYS^Txzr")), agf=named(agf, nx.kamada_kawai_layout(agf)), median=named(median, mpos))
with open(os.path.join(ROOT, "site", "data.js"), "w", encoding="utf8", newline="\n") as f:
    f.write("// Written by docs/figures/make_site_data.py\nconst NAMED = " + json.dumps(NAMED, separators=(",", ":")) + ";\n")
print(", ".join(NAMED))
