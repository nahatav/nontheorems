"""OEIS A402918: area (cells with nonzero winding number) of the 90-degree spirolateral of order k, k not divisible by 4.
Conjectured closed form in n (k = n-th positive integer not divisible by 4). Exact: walk the lattice path, then count cells by
winding number with a sweep over columns (crossings of horizontal segments above each cell centre).
usage: python a402918.py NMAX"""
import sys
from fractions import Fraction
def walk(k):
    dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    x = y = h = 0; segs = []
    for step in range(4 * k):
        L = step % k + 1; dx, dy = dirs[h]; nx, ny = x + L * dx, y + L * dy
        segs.append((x, y, nx, ny)); x, y = nx, ny; h = (h + 1) % 4
        if (x, y) == (0, 0) and h == 0 and (step + 1) % k == 0: return segs
    return None
def area(k):
    segs = walk(k)
    # winding number of cell (ix, iy) = sum over horizontal segments crossing column ix above iy of the direction sign
    from collections import defaultdict
    cols = defaultdict(list)
    for x1, y1, x2, y2 in segs:
        if y1 == y2 and x1 != x2:
            s = 1 if x2 > x1 else -1
            for ix in range(min(x1, x2), max(x1, x2)): cols[ix].append((y1, s))
    tot = 0
    for ix, lst in cols.items():
        lst.sort(); w = 0; prev = None
        # sweep from bottom: winding below the lowest segment is 0; crossing a segment at height y changes w by -s
        for y, s in lst:
            if prev is not None and w != 0: tot += y - prev
            w -= s; prev = y
    return tot
def conj(n):
    r = n % 3
    if r == 1: v = Fraction(16 * n * n - 24 * n + 11, 3)
    elif r == 2: v = Fraction(28 * n * n - 82 * n + 70, 9)
    else: v = Fraction(16 * n * n - 56 * n + 48, 3)
    return v
N = int(sys.argv[1]); ks = [k for k in range(1, 10 * N) if k % 4][:N]
data = [1,2,8,57,40,96,209,134,280,457,284,560,801,490,936,1241,752,1408,1777,1070,1976,2409,1444,2640,3137,1874,3400,3961,2360,4256,4881,2902,5208,5897,3500,6256,7009,4154,7400,8217,4864,8640,9521,5630,9976]
bad = []
for n, k in enumerate(ks, 1):
    a = area(k)
    if n <= len(data) and a != data[n - 1]: print("data mismatch", n, k, a, data[n - 1])
    if a != conj(n): bad.append((n, k, a, conj(n)))
print("checked n <=", N, "; formula failures:", bad[:12], len(bad))
