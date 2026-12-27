"""Figure for the note on median eigenvalues: the Petersen graph and the 4 x 4 rook's graph K4 x K4, drawn side by side
as the two components of one graph. usage: python notes/figures/draw_median.py"""
import math, os, networkx as nx, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = os.path.dirname(os.path.abspath(__file__))
BLUE, GREY, RED, INK = "#1a73e8", "#9aa0a6", "#d93025", "#202124"

fig, ax = plt.subplots(figsize=(7.4, 3.4), dpi=200)
# Petersen graph: outer pentagon, inner pentagram
P = nx.petersen_graph(); pos = {}
for k in range(5):
    a = math.radians(90 - 72 * k)
    pos[k] = (1.45 * math.cos(a), 1.45 * math.sin(a)); pos[k + 5] = (0.72 * math.cos(a), 0.72 * math.sin(a))
nx.draw_networkx_edges(P, pos, ax=ax, edge_color=GREY, width=1.3)
nx.draw_networkx_nodes(P, pos, ax=ax, node_color=BLUE, node_size=150, linewidths=0)
# rook's graph on a 4 x 4 grid; neighbours in a row or column, with arcs for the edges that skip a vertex
R = nx.cartesian_product(nx.complete_graph(4), nx.complete_graph(4))
off, s = 3.2, 0.95
rp = {(i, j): (off + s * j, 1.42 - s * i) for i in range(4) for j in range(4)}
for (a, b) in R.edges():
    gap = abs(a[0] - b[0]) + abs(a[1] - b[1])
    rad = 0 if gap == 1 else (0.35 if gap == 2 else 0.28) * (1 if (a[0] + a[1]) % 2 == 0 else -1)
    (x0, y0), (x1, y1) = rp[a], rp[b]
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-", color=GREY, lw=1.1, shrinkA=0, shrinkB=0, connectionstyle=f"arc3,rad={rad}"))
ax.scatter([p[0] for p in rp.values()], [p[1] for p in rp.values()], s=150, color=BLUE, zorder=3, linewidths=0)
ax.text(0, -1.95, "Petersen graph", ha="center", fontsize=9, color=INK)
ax.text(off + 1.5 * s, -1.95, "K₄ □ K₄", ha="center", fontsize=9, color=INK)
ax.set_xlim(-1.9, off + 3 * s + 0.55); ax.set_ylim(-2.2, 1.9); ax.set_aspect("equal"); ax.set_axis_off()
fig.savefig(os.path.join(OUT, "median-eigenvalues.png"), facecolor="white", bbox_inches="tight", pad_inches=0.08)
