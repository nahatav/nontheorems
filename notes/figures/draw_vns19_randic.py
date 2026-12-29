"""Figure for the note on VNS 19 Conjecture 4 (R * a): the unbalanced double comet DC(8, 7) on 37 vertices (top) and
the best balanced one, DC(7, 7) (bottom). usage: python notes/figures/draw_vns19_randic.py"""
import os, math, networkx as nx, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = os.path.dirname(os.path.abspath(__file__))
BLUE, GREY, INK = "#1a73e8", "#9aa0a6", "#202124"


def comet(a, b, n, y):
    l = n - a - b
    G = nx.path_graph(l); pos = {i: (i * 0.42, y) for i in range(l)}
    for i in range(a):
        t = math.pi / 2 + math.pi * (i + 0.5) / a
        G.add_edge(0, l + i); pos[l + i] = (0.75 * math.cos(t), y + 0.75 * math.sin(t))
    for i in range(b):
        t = -math.pi / 2 + math.pi * (i + 0.5) / b
        G.add_edge(l - 1, l + a + i); pos[l + a + i] = ((l - 1) * 0.42 + 0.75 * math.cos(t), y + 0.75 * math.sin(t))
    return G, pos


fig, ax = plt.subplots(figsize=(7.6, 3.2), dpi=200)
for (a, b, y, text) in ((8, 7, 1.15, "DC(8, 7): R · a ≈ 0.1221867"), (7, 7, -1.15, "DC(7, 7): R · a ≈ 0.1222091")):
    G, pos = comet(a, b, 37, y)
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color=GREY, width=1.1)
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=BLUE, node_size=22, linewidths=0)
    ax.text(4.2, y - 0.95, text, ha="center", fontsize=9, color=INK)
ax.set_aspect("equal"); ax.set_axis_off()
fig.savefig(os.path.join(OUT, "vns19-randic-algebraic-connectivity.png"), facecolor="white", bbox_inches="tight", pad_inches=0.08)
