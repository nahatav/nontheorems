"""Figure for the note on minimum algebraic connectivity: the two-triangle graph (left) and the only path-complete graph
with the same order and size (right), n = 7, m = 8. usage: python notes/figures/draw_belhaiza.py"""
import os, networkx as nx, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = os.path.dirname(os.path.abspath(__file__))
BLUE, GREY, INK = "#1a73e8", "#9aa0a6", "#202124"
fig, ax = plt.subplots(figsize=(7.6, 2.4), dpi=200)
G = nx.Graph([(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (4, 6)])
pos = {0: (-1.7, .55), 1: (-1.7, -.55), 2: (-0.9, 0), 3: (0, 0), 4: (0.9, 0), 5: (1.7, .55), 6: (1.7, -.55)}
H = nx.Graph([(0, 1), (1, 2), (0, 2), (0, 3), (1, 3), (3, 4), (4, 5), (5, 6)])   # triangle 0 1 2, v1 = 3 joined to 0 and 1, path 3 4 5 6
hpos = {2: (4.0, 0), 0: (4.65, .55), 1: (4.65, -.55), 3: (5.3, 0), 4: (6.1, 0), 5: (6.9, 0), 6: (7.7, 0)}
for g, p in ((G, pos), (H, hpos)):
    nx.draw_networkx_edges(g, p, ax=ax, edge_color=GREY, width=1.4)
    nx.draw_networkx_nodes(g, p, ax=ax, node_color=BLUE, node_size=80, linewidths=0)
ax.text(0, -1.05, "two triangles and a middle vertex: a = 2 − √3 ≈ 0.2679", ha="center", fontsize=9, color=INK)
ax.text(5.85, -1.05, "path-complete graph: a ≈ 0.2765", ha="center", fontsize=9, color=INK)
ax.set_xlim(-2.1, 8.1); ax.set_ylim(-1.3, 0.9); ax.set_aspect("equal"); ax.set_axis_off()
fig.savefig(os.path.join(OUT, "belhaiza-algebraic-connectivity.png"), facecolor="white", bbox_inches="tight", pad_inches=0.08)
