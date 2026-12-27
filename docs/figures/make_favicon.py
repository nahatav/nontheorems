"""Writes the project page's tab icon: site/favicon.svg, plus PNG copies for browsers and phones that want them.
A small graph, five vertices and seven edges, in white on the site's blue.
usage: python docs/figures/make_favicon.py"""
import os
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BLUE, WHITE = "#1a73e8", "#ffffff"
V = {"a": (16, 7.5), "b": (8, 13), "c": (24, 13), "d": (11, 24), "e": (21, 24)}
E = [("a", "b"), ("a", "c"), ("b", "c"), ("b", "d"), ("c", "e"), ("d", "e"), ("a", "d")]
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">',
       f'<rect width="32" height="32" rx="7" fill="{BLUE}"/>',
       f'<g stroke="{WHITE}" stroke-width="1.9" stroke-linecap="round">']
svg += [f'<line x1="{V[u][0]}" y1="{V[u][1]}" x2="{V[v][0]}" y2="{V[v][1]}"/>' for u, v in E]
svg += ['</g>', f'<g fill="{WHITE}">'] + [f'<circle cx="{x}" cy="{y}" r="3"/>' for x, y in V.values()] + ['</g>', '</svg>']
with open(os.path.join(ROOT, "site", "favicon.svg"), "w", encoding="utf8", newline="\n") as f: f.write("".join(svg) + "\n")
def png(size, name):
    k = 8; S = size * k; s = S / 32; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, S - 1, S - 1], radius=7 * s, fill=BLUE)
    for u, v in E: d.line([tuple(c * s for c in V[u]), tuple(c * s for c in V[v])], fill=WHITE, width=round(1.9 * s))
    for x, y in V.values(): d.ellipse([(x - 3) * s, (y - 3) * s, (x + 3) * s, (y + 3) * s], fill=WHITE)
    im.resize((size, size), Image.LANCZOS).save(os.path.join(ROOT, "site", name))
png(32, "favicon-32.png"); png(180, "apple-touch-icon.png")
print("wrote site/favicon.svg, site/favicon-32.png, site/apple-touch-icon.png")
