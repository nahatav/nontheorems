"""Writes the project page's icons from the logo, docs/figures/logo.png (256 x 256): site/logo.png for browsers that
take a large icon, site/favicon-32.png for the tab, and site/apple-touch-icon.png for phones.
usage: python docs/figures/make_favicon.py"""
import os
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
logo = Image.open(os.path.join(ROOT, "docs", "figures", "logo.png")).convert("RGBA")
for size, name in ((256, "logo.png"), (32, "favicon-32.png"), (180, "apple-touch-icon.png")):
    logo.resize((size, size), Image.LANCZOS).save(os.path.join(ROOT, "site", name))
print("wrote site/logo.png, site/favicon-32.png, site/apple-touch-icon.png")
