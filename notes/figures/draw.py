"""Draws the graph pictures used in notes/. usage: python notes/figures/draw.py"""
import itertools, math, os, networkx as nx, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = os.path.dirname(os.path.abspath(__file__))
BLUE, GREY, RED, INK = "#1a73e8", "#9aa0a6", "#d93025", "#202124"

def draw(G, pos, name, colors=None, labels=True, size=(4.2, 4.2), node=340):
    fig, ax = plt.subplots(figsize=size, dpi=200)
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color=GREY, width=1.3)
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=[(colors or {}).get(v, BLUE) for v in G], node_size=node, linewidths=0)
    if labels: nx.draw_networkx_labels(G, pos, ax=ax, font_color="white", font_size=8, font_family="DejaVu Sans")
    # pad the data range so no node is cut off: a node of area `node` points^2 has radius sqrt(node/pi) points
    xs = [p[0] for p in pos.values()]; ys = [p[1] for p in pos.values()]
    w = max(max(xs) - min(xs), 1e-9); h = max(max(ys) - min(ys), 1e-9); span = max(w, h)
    pad = 0.12 * span + 0.05
    ax.set_xlim(min(xs) - pad, max(xs) + pad); ax.set_ylim(min(ys) - pad, max(ys) + pad)
    ax.set_axis_off(); ax.set_aspect("equal", adjustable="box")
    fig.savefig(os.path.join(OUT, name), transparent=False, facecolor="white", bbox_inches="tight", pad_inches=0.08); plt.close(fig)

def clear_layout(G, tries=300):
    """The layout, among Kamada-Kawai and seeded spring layouts, whose closest node-node or node-edge distance (relative
    to the drawing's size) is largest, so no two nodes crowd and no edge runs through a node."""
    import numpy as np
    def score(pos):
        P = {v: np.array(p, float) for v, p in pos.items()}; span = np.ptp(np.array(list(P.values())), axis=0).max()
        best = min(np.linalg.norm(P[a] - P[b]) for a, b in itertools.combinations(G, 2))
        for u, w in G.edges():
            d = P[w] - P[u]; L = d @ d
            for v in G:
                if v in (u, w): continue
                t = min(1, max(0, (P[v] - P[u]) @ d / L)); best = min(best, np.linalg.norm(P[v] - P[u] - t * d))
        return best / span
    cands = [nx.kamada_kawai_layout(G)] + [nx.spring_layout(G, seed=s, iterations=200) for s in range(tries)]
    cands += [nx.kamada_kawai_layout(G, pos=c) for c in cands[1:40]]
    return max(cands, key=score)

def circle(vs, r=1.0, start=90):
    return {v: (r * math.cos(math.radians(start - 360 * k / len(vs))), r * math.sin(math.radians(start - 360 * k / len(vs)))) for k, v in enumerate(vs)}

# WOWII 425e: K_??ww[XJNNd. Pendant vertex 0 (in no triangle) hangs from vertex 1.
G = nx.from_graph6_bytes(b"K_??ww[XJNNd")
pos = clear_layout(G)
draw(G, pos, "wowii-425e.png", colors={0: RED, 1: INK})

# Smith: 6-cycle 0-3-1-5-2-4 with vertex 6 joined to 0, 1, 2.
H = nx.from_graph6_bytes(b"FEhf?")
pos = circle([0, 3, 1, 5, 2, 4]); pos[6] = (0.0, 0.0)
draw(H, pos, "smith-poset.png", colors={6: INK})

# Smith: the connected induced subgraphs, one row per number of vertices.
import itertools
rows = []
for k in range(1, 8):
    reps = []
    for S in itertools.combinations(H, k):
        g = H.subgraph(S)
        if nx.is_connected(g) and not any(nx.is_isomorphic(g, r) for r in reps): reps.append(nx.convert_node_labels_to_integers(nx.Graph(g)))
    rows.append(reps)
def unit(g):
    """A layout of g without crossings where possible, scaled into the unit square and centred."""
    import numpy as np
    if len(g) == 1: return {v: (0.5, 0.5) for v in g}
    if len(g) == 2: v, w = list(g); return {v: (0.15, 0.5), w: (0.85, 0.5)}
    if nx.is_tree(g) and max(d for _, d in g.degree()) <= 2:          # paths: a straight line
        ends = [v for v in g if g.degree(v) == 1]; order = nx.shortest_path(g, ends[0], ends[1])
        return {v: (0.08 + 0.84 * i / (len(g) - 1), 0.5) for i, v in enumerate(order)}
    pos = nx.planar_layout(g) if nx.check_planarity(g)[0] else nx.kamada_kawai_layout(g)
    pos = nx.kamada_kawai_layout(g, pos=pos)
    if nx.check_planarity(g)[0]:                                        # keep the crossing-free embedding if KK breaks it
        def crosses(P):
            E = list(g.edges())
            def ccw(A, B, C): return (C[1]-A[1])*(B[0]-A[0]) > (B[1]-A[1])*(C[0]-A[0])
            return any(len({a, b, c, d}) == 4 and ccw(P[a], P[c], P[d]) != ccw(P[b], P[c], P[d]) and ccw(P[a], P[b], P[c]) != ccw(P[a], P[b], P[d])
                       for (a, b), (c, d) in itertools.combinations(E, 2))
        if crosses(pos): pos = nx.planar_layout(g)
    P = np.array(list(pos.values())); lo = P.min(0); span = (P.max(0) - lo).max()
    off = (1 - (P.max(0) - lo) / span) / 2
    return {v: tuple(0.08 + 0.84 * (off + (np.array(pos[v]) - lo) / span)) for v in g}

fig, ax = plt.subplots(figsize=(4.8, 7.2), dpi=200)
CELL, GAP = 1.0, 0.45
for k, reps in enumerate(rows):
    y0 = -(k * (CELL + GAP))
    dip = k == 4                                                        # 5 vertices: 2, between 3 and 3
    ax.text(-0.25, y0 + 0.5, (f"1 vertex: {len(reps)}" if k == 0 else f"{k + 1} vertices: {len(reps)}"), ha="right",
            va="center", fontsize=9, color=RED if dip else INK, fontweight="bold" if dip else "normal")
    for j, g in enumerate(reps):
        p = {v: (x + j * (CELL + GAP), y + y0) for v, (x, y) in unit(g).items()}
        nx.draw_networkx_edges(g, p, ax=ax, edge_color=GREY, width=1.1)
        nx.draw_networkx_nodes(g, p, ax=ax, node_color=RED if dip else BLUE, node_size=26, linewidths=0)
ax.set_xlim(-2.0, 3 * CELL + 2 * GAP + 0.1); ax.set_ylim(-(6 * (CELL + GAP)) - 0.1, CELL + 0.1)
ax.set_aspect("equal", adjustable="box"); ax.set_axis_off()
fig.savefig(os.path.join(OUT, "smith-poset-subgraphs.png"), facecolor="white", bbox_inches="tight", pad_inches=0.08); plt.close(fig)

# Wocjan-Elphick: KCOapYS^Txzr.
W = nx.from_graph6_bytes(b"KCOapYS^Txzr")
draw(W, clear_layout(W), "wocjan-elphick.png")
# AutoGraphForge 94a61388: KJ?GY?B?[?o@, a triangle with a triangle hanging from each corner.
A = nx.from_graph6_bytes(b"KJ?GY?B?[?o@")
draw(A, nx.kamada_kawai_layout(A), "autographforge.png")
# Caterpillar theorem: the comb on 10 vertices, spine 0-1-2-3-4 with leaf i+5 at spine vertex i.
C = nx.Graph([(i, i + 1) for i in range(4)] + [(i, i + 5) for i in range(5)])
pos = {i: (i, 0) for i in range(5)}; pos.update({i + 5: (i, -1) for i in range(5)})
draw(C, pos, "caterpillar-comb.png", colors={i: INK for i in range(5)}, size=(4.6, 1.7))
# Distance signless Laplacian: path 0-1-2-3-4 with leaf 5 at vertex 3 (graph6 E?qo up to relabelling).
T = nx.Graph([(0, 1), (1, 2), (2, 3), (3, 4), (3, 5)])
assert nx.is_isomorphic(T, nx.from_graph6_bytes(b"E?qo"))
draw(T, {0: (0, 0), 1: (1, 0), 2: (2, 0), 3: (3, 0), 4: (4, 0), 5: (3, -0.9)}, "distance-brouwer-tree.png", colors={3: INK}, size=(4.2, 1.5))
# Jia-Song: the bowtie, two triangles sharing vertex 0.
B = nx.Graph([(0, 1), (0, 2), (1, 2), (0, 3), (0, 4), (3, 4)])
draw(B, {0: (0, 0), 1: (-1, 0.6), 2: (-1, -0.6), 3: (1, 0.6), 4: (1, -0.6)}, "jia-song-bowtie.png", colors={0: INK}, size=(3.4, 2.1))
# Cameron-Mol: the necklace R(5, 3), three copies of K_5 minus the edge {5i, 5i+1}, with 5i+1 joined to 5(i+1).
R = nx.Graph()
for i in range(3):
    R.add_edges_from(e for e in itertools.combinations(range(5 * i, 5 * i + 5), 2) if e != (5 * i, 5 * i + 1))
    R.add_edge(5 * i + 1, 5 * ((i + 1) % 3))
assert nx.is_isomorphic(R, nx.from_graph6_bytes(b"N?`CQGoa``TOPSTOED?"))
pos = {}
for i in range(3):
    c = math.radians(90 - 120 * i); u = (math.cos(c), math.sin(c)); w = (-u[1], u[0])
    pt = lambda r, s: (r * u[0] + s * w[0], r * u[1] + s * w[1])
    pos[5 * i] = pt(0.95, 0.55); pos[5 * i + 1] = pt(0.95, -0.55)            # the two ends, of degree 3
    pos[5 * i + 2] = pt(1.55, 0.42); pos[5 * i + 3] = pt(1.55, -0.42); pos[5 * i + 4] = pt(2.15, 0)
draw(R, pos, "cameron-mol-necklace.png", colors={v: INK for i in range(3) for v in (5 * i, 5 * i + 1)}, size=(4.2, 4.2))
print("drawn")
