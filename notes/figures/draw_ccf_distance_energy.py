"""Figure for the note on distance energy: the graph F_9, a clique K_6, a vertex x joined to four of its vertices, and
the path x y z (9 vertices, 21 edges). usage: python notes/figures/draw_ccf_distance_energy.py"""
import os, math, networkx as nx, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = os.path.dirname(os.path.abspath(__file__))
BLUE, GREY, INK = "#1a73e8", "#9aa0a6", "#202124"
n = 9
G = nx.complete_graph(n - 3); a, b, c = n - 3, n - 2, n - 1
G.add_edges_from((a, i) for i in range(n - 5)); G.add_edges_from([(a, b), (b, c)])
order = [4, 5, 0, 1, 2, 3]   # clique vertices 0..3 face x, 4 and 5 away from it
pos = {v: (math.cos(math.pi * (0.5 + k) / 3 + math.pi / 2 + math.pi / 6), math.sin(math.pi * (0.5 + k) / 3 + math.pi / 2 + math.pi / 6)) for k, v in enumerate(order)}
pos.update({a: (2.0, 0), b: (2.9, 0), c: (3.8, 0)})
fig, ax = plt.subplots(figsize=(5.6, 2.6), dpi=200)
nx.draw_networkx_edges(G, pos, ax=ax, edge_color=GREY, width=1.2)
nx.draw_networkx_nodes(G, pos, ax=ax, node_color=BLUE, node_size=80, linewidths=0)
for v, t in ((a, "x"), (b, "y"), (c, "z")):
    ax.text(pos[v][0], pos[v][1] + 0.2, t, ha="center", fontsize=9, color=INK, style="italic")
ax.text(1.4, -1.35, "ED ≈ 28.6718, bound 360/13 ≈ 27.6923", ha="center", fontsize=9, color=INK)
ax.set_aspect("equal"); ax.set_axis_off()
fig.savefig(os.path.join(OUT, "ccf-distance-energy.png"), facecolor="white", bbox_inches="tight", pad_inches=0.08)
