"""Reproduce the Euclidean-search table for Tang and Wang's Conjecture 1.6 (arXiv 2612.38194): one call of
euclidean_search.py per (s, d), with fixed seeds, 1,230 restarts in all. Prints one summary line per call and the
largest F_s for each s.

usage: python euclidean_table.py"""
import os, re, subprocess, sys
from collections import defaultdict

RUNS = [  # (s, d, restarts)
    (1, 1, 10),
    (2, 1, 67), (2, 2, 67), (2, 4, 66),
    (3, 1, 83), (3, 2, 83), (3, 3, 82), (3, 6, 82),
    (4, 1, 75), (4, 2, 75), (4, 4, 75), (4, 8, 75),
    (5, 2, 80), (5, 5, 80),
    (6, 2, 60), (6, 6, 60),
    (8, 3, 40), (8, 8, 40),
    (10, 4, 30),
]

here = os.path.dirname(os.path.abspath(__file__))
best = defaultdict(float)
viol = False
for seed, (s, d, r) in enumerate(RUNS, 1):
    out = subprocess.run([sys.executable, os.path.join(here, "euclidean_search.py"), str(s), str(d), str(r), str(seed)],
                         capture_output=True, text=True, check=True).stdout
    print(out.strip(), flush=True)
    viol |= "VIOL" in out
    m = re.search(r"max_F=([0-9.eE+-]+)", out)
    best[s] = max(best[s], float(m.group(1)))
print(f"restarts: {sum(r for _, _, r in RUNS)}")
for s in sorted(best):
    print(f"s = {s}: max F_s = {best[s]:.14f}, best R = {best[s] * 2**s:.12g} (2^s = {2**s})")
print("VIOLATION FOUND" if viol else "no violation: no run exceeds 2^s beyond rounding (every F_s <= 1 + 1e-9), so no candidate reached the exact check")
