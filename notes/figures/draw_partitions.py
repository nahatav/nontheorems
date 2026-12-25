"""Draws notes/figures/intersecting-partitions.png: the 30 partitions of 29 into 8 parts that the family gains over the
star (no part 1, but parts 2, 3 and 4), as Ferrers diagrams with the parts 2, 3, 4 highlighted.
usage: python notes/figures/draw_partitions.py"""
import os, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
OUT = os.path.dirname(os.path.abspath(__file__))
BLUE, LIGHT, INK = "#1a73e8", "#c6dafc", "#202124"

def parts(n, k, mx):
    if k == 0:
        if n == 0: yield ()
        return
    for p in range(min(n - (k - 1), mx), 0, -1):
        yield from ((p,) + r for r in parts(n - p, k - 1, p))

gain = [p for p in parts(29, 8, 29) if 1 not in p and {2, 3, 4} <= set(p)]
assert len(gain) == 30
cols, rows, W, H = 6, 5, 13, 9
fig, ax = plt.subplots(figsize=(7.2, 5.0), dpi=200)
for i, p in enumerate(gain):
    ox, oy = (i % cols) * (W + 1), -(i // cols) * (H + 2)
    marked = set()
    for r, part in enumerate(p):
        key = part in (2, 3, 4) and part not in marked
        if key: marked.add(part)
        for c in range(part):
            ax.add_patch(Rectangle((ox + c, oy - r), 0.9, 0.9, color=BLUE if key else LIGHT, lw=0))
    ax.text(ox, oy + 1.4, " ".join(map(str, p)), fontsize=4.6, color=INK, family="DejaVu Sans")
ax.set_xlim(-0.5, cols * (W + 1)); ax.set_ylim(-(rows - 1) * (H + 2) - 8.5, 3)
ax.set_aspect("equal"); ax.set_axis_off(); fig.tight_layout(pad=0.2)
fig.savefig(os.path.join(OUT, "intersecting-partitions.png"), facecolor="white"); print("wrote intersecting-partitions.png")
