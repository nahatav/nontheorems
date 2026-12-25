"""Independent check of Conjecture 5.38 (arXiv 2605.13003) for small n, using C_n(q,t) = sum q^area t^bounce over
Dyck paths given as up/down words (Haglund's original statistics, no area sequences).  usage: check_small.py NMAX"""
import sys
from collections import Counter
def paths(n):
    def go(w, u, d):
        if u == n and d == n: yield w; return
        if u < n: yield from go(w + 'N', u + 1, d)
        if d < u: yield from go(w + 'E', u, d + 1)
    yield from go('', 0, 0)
def area(w):
    n = len(w) // 2; h = x = s = 0          # full squares between path and diagonal, row by row
    for c in w:
        if c == 'N': h += 1; s += h - 1 - x
        else: x += 1
    return s
def bounce(w):
    n = len(w) // 2; hs, y = [], 0                  # hs[x] = height of the path over column x
    for c in w:
        if c == 'N': y += 1
        else: hs.append(y)
    x, pts = 0, []
    while x < n:                                    # bounce path: go up to the path, then right to the diagonal
        y = hs[x]; pts.append(y); x = y
    return sum(n - p for p in pts[:-1])
for n in range(2, int(sys.argv[1]) + 1):
    C = Counter((area(w), bounce(w)) for w in paths(n)); M = n * (n - 1) // 2
    sym = all(C[(a, b)] == C[(b, a)] for a, b in list(C))
    bad = [(d, j) for d in range(M // 3 + 1) for j in range(d, M - 2 * d + 1) if C[(j, M - d - j)] != C[(d, M - 2 * d)]]
    print(f"n={n} paths={sum(C.values())} symmetric={sym} failures={len(bad)} rows=" +
          ";".join(','.join(str(C[(j, M - d - j)]) for j in range(d, M - 2 * d + 1)) for d in range(min(3, M // 3 + 1))))
