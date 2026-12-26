"""Draws notes/figures/caterpillar-margin.png: for uniform caterpillars with l = 1 and 2 leaves on every spine vertex,
the largest excess max_r (U_r - W - C(r+2, 3)) against the number of spine vertices (l = 1 is drawn; l = 2 is only
checked, since it is far below zero). Positive means Theorem 3.2 of
Alali et al. (2026) fails. Floating-point eigenvalues, for the picture only; verify/check_dl_brouwer.py certifies the
failures exactly.
usage: python notes/figures/draw_caterpillar_margin.py"""
import os
from math import comb
import numpy as np, networkx as nx, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = os.path.dirname(os.path.abspath(__file__))
BLUE, GREY, RED, INK = "#1a73e8", "#9aa0a6", "#d93025", "#202124"


def caterpillar(spine, leaves):
    """A path on `spine` vertices with `leaves` pendant vertices at each one."""
    G = nx.path_graph(spine)
    for v in range(spine):
        for _ in range(leaves): G.add_edge(v, G.number_of_nodes())
    return G


def excess(G):
    D = nx.floyd_warshall_numpy(G); W = D.sum() / 2
    ev = np.sort(np.linalg.eigvalsh(np.diag(D.sum(1)) - D))[::-1]
    U = np.cumsum(ev)
    return max(U[r - 1] - W - comb(r + 2, 3) for r in range(1, len(ev)))


spines = list(range(5, 13))
one = [excess(caterpillar(s, 1)) for s in spines]
two = [excess(caterpillar(s, 2)) for s in spines]
assert [round(x, 2) for x in one[:5]] == [8.74, 10.11, 9.32, 5.45, 1.89], one[:5]   # the table on the page
assert all(x < 0 for x in one[5:]) and all(x < 0 for x in two)

fig, ax = plt.subplots(figsize=(6.4, 2.8), dpi=200)
ax.axhline(0, color=GREY, lw=0.8)
ax.axhspan(0, 13, color=RED, alpha=0.05, lw=0)
ax.text(12.4, 11.6, "theorem fails", ha="right", va="center", fontsize=8, color=RED)
ax.text(12.4, -3.2, "theorem holds", ha="right", va="center", fontsize=8, color=INK)
ax.plot(spines, one, "-", color=BLUE, lw=1.6, zorder=2)
ax.scatter(spines, one, s=22, color=BLUE, zorder=3, linewidths=0)
bad = [(s, y) for s, y in zip(spines, one) if y > 0]
ax.scatter(*zip(*bad), s=26, color=RED, zorder=3, linewidths=0)
ax.annotate("the comb on 10 vertices", (5, one[0]), xytext=(5.25, 3.2), fontsize=8, color=INK, va="center", ha="left",
            arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8, shrinkA=0, shrinkB=4))
ax.set_ylim(min(one) - 2, 13); ax.set_xlim(4.6, 12.5); ax.set_xticks(spines)
ax.set_xlabel("spine vertices", fontsize=9, color=INK)
ax.set_ylabel(r"largest $U_r - W - \binom{r+2}{3}$", fontsize=9, color=INK)
for s in ("top", "right"): ax.spines[s].set_visible(False)
for s in ("left", "bottom"): ax.spines[s].set_color(GREY)
ax.tick_params(colors=INK, labelsize=8, length=3, color=GREY)
ax.grid(axis="y", color="#e8eaed", lw=0.6); ax.set_axisbelow(True)
fig.tight_layout(pad=0.4); fig.savefig(os.path.join(OUT, "caterpillar-margin.png"), facecolor="white"); plt.close(fig)
print("drawn; l = 1 excess:", [round(x, 2) for x in one]); print("l = 2:", [round(x, 2) for x in two])
