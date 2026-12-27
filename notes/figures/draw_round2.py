"""Figures for the notes on s-partitions, attacking cops, r-good primes, the Aouchiche-Hansen equality cases and the
Lin-Das-Wu star. usage: python notes/figures/draw_round2.py"""
import math, os, sys, networkx as nx, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# the shared helpers of draw.py (its header, before the figures it draws)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "draw.py"), encoding="utf8").read().split("\n# WOWII")[0])


def ring_of_blocks(k):
    """k copies of the block B (two copies of K4 - e whose degree-2 vertices are joined in pairs to u and v), with v of
    each block joined to u of the next."""
    G = nx.Graph()
    for i in range(k):
        o = 10 * i
        for a, b in [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]:
            G.add_edge(o + a, o + b); G.add_edge(o + 4 + a, o + 4 + b)
        G.add_edges_from([(o + 8, o), (o + 8, o + 4), (o + 9, o + 1), (o + 9, o + 5), (o + 9, (o + 18) % (10 * k))])
    return G


def ring_layout(k, R=3.4):
    local = {0: (-0.6, 0.75), 1: (0.6, 0.75), 2: (0, 1.15), 3: (0, 0.35), 4: (-0.6, -0.75), 5: (0.6, -0.75),
             6: (0, -1.15), 7: (0, -0.35), 8: (-1.3, 0), 9: (1.3, 0)}
    pos = {}
    for i in range(k):
        phi = math.radians(90 - 360 * i / k)
        c = (R * math.cos(phi), R * math.sin(phi)); t = (math.sin(phi), -math.cos(phi)); nrm = (math.cos(phi), math.sin(phi))
        for v, (x, y) in local.items():
            pos[10 * i + v] = (c[0] + x * t[0] + y * nrm[0], c[1] + x * t[1] + y * nrm[1])
    return pos


if __name__ == "__main__":
    G = ring_of_blocks(3)
    draw(G, ring_layout(3), "cubic-s-partitions.png", colors={v: INK for v in G if v % 10 >= 8}, labels=False,
         size=(4.6, 4.6), node=120)

    E13 = [(0, 5), (0, 7), (0, 8), (0, 12), (1, 6), (1, 7), (1, 11), (2, 6), (2, 8), (2, 10), (3, 7), (3, 9), (3, 10),
           (4, 8), (4, 9), (4, 11), (5, 10), (5, 11), (5, 12), (6, 9), (6, 12), (9, 12), (10, 11)]
    H = nx.Graph(E13)
    draw(H, clear_layout(H), "cops-attacking-robbers.png", colors={12: RED, 10: INK, 11: INK})

    S = nx.star_graph(5)
    pos = circle(list(range(1, 6))); pos[0] = (0.0, 0.0)
    draw(S, pos, "lin-das-wu-star.png", colors={0: INK}, size=(3.2, 3.2))

    T = nx.Graph([(0, 1), (1, 2), (2, 3), (3, 4), (10, 11), (10, 12), (10, 13), (13, 14)])
    pos = {i: (i - 2.0, 0.9) for i in range(5)}
    pos.update({11: (-2.0, -0.4), 12: (-2.0, -1.4), 10: (-1.0, -0.9), 13: (0.0, -0.9), 14: (1.0, -0.9)})
    draw(T, pos, "aouchiche-hansen.png", colors={10: INK}, labels=False, size=(4.2, 2.6), node=260)

    from rgood_small import residues
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.6), dpi=200, gridspec_kw={"width_ratios": [1, 4]})
    for ax, m in zip(axes, (5, 61)):
        seen = residues(2, m, 60 if m == 5 else 400)
        counts = [seen.count(v) for v in range(m)]
        ax.bar(range(m), counts, width=0.8, color=[BLUE if c else RED for c in counts])
        for v, c in enumerate(counts):
            if not c: ax.plot([v], [0.4], marker="x", color=RED, markersize=7, mew=2)
        ax.set_title(f"m = {m}", fontsize=9, color=INK)
        ax.set_xlabel("residue", fontsize=8, color=INK); ax.tick_params(labelsize=7, colors=INK)
        for side in ("top", "right"): ax.spines[side].set_visible(False)
    axes[0].set_ylabel("count", fontsize=8, color=INK)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, "rgood-primes.png"), facecolor="white", bbox_inches="tight", pad_inches=0.08)
