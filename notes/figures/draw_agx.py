"""Figure for the note on two AutoGraphiX conjectures: two copies of K7 joined by an edge (left) and the 6-cycle with
every other vertex doubled (right). usage: python notes/figures/draw_agx.py"""
import math, os, itertools, networkx as nx, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = os.path.dirname(os.path.abspath(__file__))
BLUE, GREY, RED, INK = "#1a73e8", "#9aa0a6", "#d93025", "#202124"

fig, ax = plt.subplots(figsize=(7.6, 3.2), dpi=200)
# left: two K7, joined by the edge u v (red)
G = nx.Graph(); pos = {}
for c, cx in ((0, 0.0), (1, 3.1)):
    vs = [7 * c + i for i in range(7)]
    for i, v in enumerate(vs):
        a = math.pi * (0 if c == 1 else 1) + 2 * math.pi * i / 7
        pos[v] = (cx + 1.05 * math.cos(a), 1.05 * math.sin(a))
    G.add_edges_from(itertools.combinations(vs, 2))
nx.draw_networkx_edges(G, pos, ax=ax, edge_color=GREY, width=0.8)
nx.draw_networkx_edges(nx.Graph([(0, 7)]), pos, ax=ax, edge_color=RED, width=2.2)
nx.draw_networkx_nodes(G, pos, ax=ax, node_color=BLUE, node_size=70, linewidths=0)
ax.text(1.55, -1.55, "two copies of K₇ and one edge", ha="center", fontsize=9, color=INK)
# right: C6 with positions 0, 2, 4 doubled
H = nx.Graph(); hp = {}; cx = 6.9; groups = []
for i in range(6):
    a = math.radians(90 - 60 * i); size = 2 if i % 2 == 0 else 1; g = []
    for j in range(size):
        t = a + (0.22 if j else -0.22) * (size == 2)
        hp[(i, j)] = (cx + 1.15 * math.cos(t), 1.15 * math.sin(t)); g.append((i, j))
    groups.append(g)
for i in range(6):
    H.add_edges_from(itertools.combinations(groups[i], 2))
    H.add_edges_from((a, b) for a in groups[i] for b in groups[(i + 1) % 6])
nx.draw_networkx_edges(H, hp, ax=ax, edge_color=GREY, width=1.0)
nx.draw_networkx_nodes(H, hp, ax=ax, node_color=BLUE, node_size=70, linewidths=0)
ax.text(cx, -1.55, "C₆ with every other vertex doubled", ha="center", fontsize=9, color=INK)
ax.set_xlim(-1.4, cx + 1.6); ax.set_ylim(-1.8, 1.4); ax.set_aspect("equal"); ax.set_axis_off()
fig.savefig(os.path.join(OUT, "autographix-survey.png"), facecolor="white", bbox_inches="tight", pad_inches=0.08)
