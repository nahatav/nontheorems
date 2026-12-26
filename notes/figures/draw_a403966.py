"""Draws notes/figures/oeis-a403966.png: a(n) mod 1709^2 for 7 <= n < 1709, scaled to [0, 1).
usage: python notes/figures/draw_a403966.py (about a minute)"""
import os
from math import comb
import sympy, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = os.path.dirname(os.path.abspath(__file__))
BLUE, GREY, RED, INK = "#1a73e8", "#9aa0a6", "#d93025", "#202124"
p = 1709; M = p * p; N = p - 1                       # B_k for k < 1708 has no factor 1709 in its denominator
B = [1]
for m in range(1, N):
    B.append(-sum(comb(m + 1, j) % M * B[j] for j in range(m)) * pow(m + 1, -1, M) % M)
B[1] = (-B[1]) % M                                    # B(1, 1) = +1/2
primes = set(sympy.primerange(2, p))
prim, S, xs, ys = 1, 0, [], []
for n in range(1, N + 1):
    S = (S + prim * B[n - 1]) % M                     # S = sum_{k < n} k# B(k, 1), prim = (n-1)#
    if n in primes: prim = prim * n % M
    if n >= 7: xs.append(n); ys.append((prim * S % M) / M)
hits = [x for x, y in zip(xs, ys) if y == 0]
assert hits == [1589, 1590], hits
fig, ax = plt.subplots(figsize=(6.4, 2.6), dpi=200)
ax.scatter(xs, ys, s=2.2, color=BLUE, linewidths=0, alpha=0.75)
ax.scatter(hits, [0, 0], s=28, color=RED, zorder=3, linewidths=0)
ax.annotate("the only zeros: n = 1589, 1590", (1589, 0), xytext=(1530, 0.13), ha="right", color=INK, fontsize=8,
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=GREY, lw=0.6),
            arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8, shrinkA=0, shrinkB=3))
ax.set_xlim(0, p); ax.set_ylim(-0.03, 1.0)
ax.set_xlabel("n", fontsize=9, color=INK); ax.set_ylabel("a(n) mod 1709², scaled", fontsize=9, color=INK)
for s in ("top", "right"): ax.spines[s].set_visible(False)
for s in ("left", "bottom"): ax.spines[s].set_color(GREY)
ax.tick_params(colors=INK, labelsize=8, length=3, color=GREY)
fig.tight_layout(pad=0.4); fig.savefig(os.path.join(OUT, "oeis-a403966.png"), facecolor="white"); plt.close(fig)
print("drawn; zeros at", hits)
