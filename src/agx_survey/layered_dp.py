# Exact optimum of the Wiener index over "layered" graphs with min degree >= delta:
# layers V_1..V_L, consecutive layers completely joined, no edges between non-consecutive layers,
# inside layer i any graph whose min degree is >= t_i = delta - a_{i-1} - a_{i+1}; missing inner pairs are at distance 2
# (they have a common neighbour in an adjacent layer, L >= 2).  W = sum_cuts P(n-P) + sum_i [C(a_i,2) + missing_i].
import sys
from fractions import Fraction as F
from functools import lru_cache

def min_edges(a, t):
    # min number of edges of a graph on a vertices with min degree >= t (None if impossible)
    if t <= 0: return 0
    if t > a - 1: return None
    return (a * t + 1) // 2

def inner(a, t):
    me = min_edges(a, t)
    if me is None: return None
    tot = a*(a-1)//2
    return tot + (tot - me)   # pairs at distance 1 count 1, missing pairs count 2

def best(n, d, cap=None):
    cap = cap or n
    sys.setrecursionlimit(10000)
    # state: P = vertices used through current layer, aprev, acur ; returns best additional W from cut after current layer onward
    @lru_cache(maxsize=None)
    def f(P, aprev, acur):
        # option: current layer is last
        res = None; arg = None
        v = inner(acur, d - aprev)
        if P == n and v is not None:
            res = v; arg = ()
        if P < n:
            for anext in range(1, min(cap, n - P) + 1):
                v = inner(acur, d - aprev - anext)
                if v is None: continue
                r = f(P + anext, acur, anext)
                if r[0] is None: continue
                val = v + P*(n-P) + r[0]
                if res is None or val > res:
                    res = val; arg = (anext,) + r[1]
        return (res, arg)
    bestv = None
    for a1 in range(1, min(cap, n) + 1):
        r = f(a1, 0, a1)
        if r[0] is not None and (bestv is None or r[0] > bestv[0]):
            bestv = (r[0], (a1,) + r[1])
    return bestv

def B2(n,d): return F(n+1,d+1) - F(4*d,n) + F(4*d*d-d-2,(d+1)*(n-1))
def B3(n,d): return F(n+1,d+1) - F(2*d*d-14*d+36,n) + F(12*d*d-75*d+150,(d+1)*(n-1))

if __name__ == '__main__':
    dmin, dmax, nmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    for d in range(dmin, dmax+1):
        for n in range(2*(d+1), nmax+1):
            W, seq = best(n, d, cap=2*d+2)
            l = F(2*W, n*(n-1))
            tag = ''
            if n % (d+1) == 0:
                tag += f' B2diff={float(l-B2(n,d)):+.5f}'
            tag += f' B3diff={float(l-B3(n,d)):+.5f}'
            print(f'd={d} n={n} l={float(l):.6f} layers={seq}{tag}', flush=True)
