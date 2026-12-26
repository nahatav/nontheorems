"""Draws the graph pictures used in notes/. usage: python notes/figures/draw.py"""
import math, os, networkx as nx, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = os.path.dirname(os.path.abspath(__file__))
BLUE, GREY, RED, INK = "#1a73e8", "#9aa0a6", "#d93025", "#202124"

def draw(G, pos, name, colors=None, labels=True, size=(4.2, 4.2), node=340):
    fig, ax = plt.subplots(figsize=size, dpi=200)
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color=GREY, width=1.3)
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=[(colors or {}).get(v, BLUE) for v in G], node_size=node, linewidths=0)
    if labels: nx.draw_networkx_labels(G, pos, ax=ax, font_color="white", font_size=8, font_family="DejaVu Sans")
    ax.set_axis_off(); ax.set_aspect("equal"); fig.tight_layout(pad=0.2)
    fig.savefig(os.path.join(OUT, name), transparent=False, facecolor="white"); plt.close(fig)

def circle(vs, r=1.0, start=90):
    return {v: (r * math.cos(math.radians(start - 360 * k / len(vs))), r * math.sin(math.radians(start - 360 * k / len(vs)))) for k, v in enumerate(vs)}

# WOWII 425e: K_??ww[XJNNd. Pendant vertex 0 (in no triangle) hangs from vertex 1.
G = nx.from_graph6_bytes(b"K_??ww[XJNNd")
pos = nx.kamada_kawai_layout(G)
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
fig, axes = plt.subplots(7, 3, figsize=(4.6, 9.4), dpi=200)
for k, reps in enumerate(rows):
    for j in range(3):
        ax = axes[k][j]; ax.set_axis_off()
        if j < len(reps):
            g = reps[j]; p = nx.kamada_kawai_layout(g) if len(g) > 2 else {v: (v, 0) for v in g}
            if len(g) == 1: p = {0: (0, 0)}
            nx.draw_networkx_edges(g, p, ax=ax, edge_color=GREY, width=1.2)
            nx.draw_networkx_nodes(g, p, ax=ax, node_color=BLUE, node_size=40, linewidths=0)
            ax.set_aspect("equal"); ax.margins(0.25)
    axes[k][0].text(-0.35, 0.5, (f"1 vertex: {len(reps)}" if k == 0 else f"{k + 1} vertices: {len(reps)}"), transform=axes[k][0].transAxes, ha="right", va="center", fontsize=12, color=INK)
fig.subplots_adjust(left=0.40, right=0.98, top=0.99, bottom=0.01, hspace=0.25)
fig.savefig(os.path.join(OUT, "smith-poset-subgraphs.png"), facecolor="white"); plt.close(fig)

# Wocjan-Elphick: KCOapYS^Txzr.
W = nx.from_graph6_bytes(b"KCOapYS^Txzr")
draw(W, nx.kamada_kawai_layout(W), "wocjan-elphick.png")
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
print("drawn")
