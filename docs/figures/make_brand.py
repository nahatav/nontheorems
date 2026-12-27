"""Draw the project page's icon and link preview.

The mark is the symbol for "does not prove", a turnstile struck through. The preview shows it beside the project's
name and the nine counterexamples, drawn from the same data as the page.

usage: python docs/figures/make_brand.py   (writes site/favicon.svg, site/apple-touch-icon.png, site/preview.png)"""
import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "site"
INK, SOFT, BLUE, EDGE, PANEL, GREY = "#202124", "#5f6368", "#1a73e8", "#80868b", "#f8f9fa", "#9aa0a6"

# the mark in a 32 by 32 box: stem, bar, and a stroke through the bar
STEM, BAR, SLASH = ((9.5, 8), (9.5, 24)), ((9.5, 16), (24.5, 16)), ((15.5, 22.5), (20.5, 9.5))


def favicon_svg():
    path = " ".join(f"M{a[0]} {a[1]}L{b[0]} {b[1]}" for a, b in (STEM, BAR, SLASH))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
            f'<rect width="32" height="32" rx="7" fill="{INK}"/>'
            f'<path d="{path}" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>\n')


def draw_mark(ax, x, y, size, lw):
    """The mark with its lower left corner at (x, y), in axes units where 1 unit = 1 pixel."""
    k = size / 32
    ax.add_patch(FancyBboxPatch((x, y), size, size, boxstyle=f"round,pad=0,rounding_size={7 * k}", fc=INK, ec="none"))
    for (a, b) in (STEM, BAR, SLASH):
        ax.plot([x + a[0] * k, x + b[0] * k], [y + size - a[1] * k, y + size - b[1] * k], color="#fff", lw=lw,
                solid_capstyle="round")


def font(weight):
    win = Path("C:/Windows/Fonts")
    names = {"regular": "segoeui.ttf", "semilight": "segoeuisl.ttf", "semibold": "seguisb.ttf"}
    f = win / names[weight]
    return {"fontproperties": matplotlib.font_manager.FontProperties(fname=str(f))} if f.exists() else {}


def graphs():
    s = (SITE / "data.js").read_text(encoding="utf8")
    return json.loads(re.search(r"const NAMED = (\{.*?\});", s, re.S)[1])


def draw_thumb(ax, key, cx, cy, w, h, named):
    """One counterexample, centred at (cx, cy) in a w by h box, as the page draws it."""
    if key in named:
        G = named[key]
        X = [p[0] for p in G["pos"]]
        Y = [p[1] for p in G["pos"]]
        a, b, c, d = min(X), max(X), min(Y), max(Y)
        s = min(w / (b - a or 1), h / (d - c or 1))
        P = [(cx + (x - (a + b) / 2) * s, cy - (y - (c + d) / 2) * s) for x, y in G["pos"]]
        for i, j in G["edges"]:
            ax.plot([P[i][0], P[j][0]], [P[i][1], P[j][1]], color=EDGE, lw=1.1, zorder=1)
        ax.scatter([p[0] for p in P], [p[1] for p in P], s=34, color=BLUE, zorder=2, linewidths=0)
    elif key == "terms":
        pts = [(cx - w / 2 + (i % 53) * w / 52, cy + h / 2 - (i // 53) * h / 29) for i in range(1590)]
        ax.scatter([p[0] for p in pts], [p[1] for p in pts], s=0.5, color=GREY, linewidths=0)
        ax.scatter([pts[1588][0]], [pts[1588][1]], s=30, color=BLUE, linewidths=0)
    else:  # the parts diagram of the intersecting-partitions counterexample
        cols = [4, 4, 4, 4, 4, 4, 3, 2]
        step = min(w / 8, h / 4)
        x0, y0 = cx - 3.5 * step, cy - 1.5 * step
        pts = [(x0 + i * step, y0 + j * step) for i, k in enumerate(cols) for j in range(k)]
        ax.scatter([p[0] for p in pts], [p[1] for p in pts], s=40, color=BLUE, linewidths=0)


def apple_icon():
    fig = plt.figure(figsize=(1.8, 1.8), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 180)
    ax.set_ylim(0, 180)
    ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 180, 180, fc=INK))
    k = 180 / 32
    for (a, b) in (STEM, BAR, SLASH):
        ax.plot([a[0] * k, b[0] * k], [180 - a[1] * k, 180 - b[1] * k], color="#fff", lw=11, solid_capstyle="round")
    fig.savefig(SITE / "apple-touch-icon.png", dpi=100)
    plt.close(fig)


def preview():
    W, H = 1200, 630
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), W, H, fc="#fff"))
    draw_mark(ax, 72, 392, 76, 4.8)
    ax.text(70, 292, "Nontheorems", fontsize=54, color=INK, va="baseline", **font("semibold"))
    ax.text(72, 232, "Counterexamples to published", fontsize=27, color=SOFT, va="baseline", **font("regular"))
    ax.text(72, 192, "conjectures, found with AI", fontsize=27, color=SOFT, va="baseline", **font("regular"))
    ax.text(72, 82, "nahatav.github.io/nontheorems", fontsize=18, color=BLUE, va="baseline", **font("regular"))
    px, py, pw, ph = 606, 50, 544, 530
    ax.add_patch(FancyBboxPatch((px, py), pw, ph, boxstyle="round,pad=0,rounding_size=22", fc=PANEL, ec="none"))
    named = graphs()
    keys = ["bowtie", "tree", "comb", "smith", "wowii", "agf", "wocjan", "parts", "terms"]
    for n, key in enumerate(keys):
        r, c = divmod(n, 3)
        draw_thumb(ax, key, px + pw * (c + 0.5) / 3, py + ph - ph * (r + 0.5) / 3, 130, 92, named)
    fig.savefig(SITE / "preview.png", dpi=100)
    plt.close(fig)


if __name__ == "__main__":
    (SITE / "favicon.svg").write_text(favicon_svg(), encoding="utf8", newline="\n")
    apple_icon()
    preview()
    print("wrote site/favicon.svg, site/apple-touch-icon.png, site/preview.png")
