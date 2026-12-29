# r/rho for blown-up cycles C_L[a_1..a_L] (consecutive positions completely joined, each position a clique), a_i in {1,2}
import itertools, sys
from fractions import Fraction as F
def val(a):
    L = len(a); n = sum(a)
    r = L // 2   # every vertex has eccentricity floor(L/2) when L >= 4
    tr = 0
    for i in range(L):
        t = (a[i]-1)
        for j in range(L):
            if j != i: t += a[j]*min(abs(i-j), L-abs(i-j))
        tr = max(tr, t)
    return F(r*(n-1), tr), r, tr
for n in range(7, int(sys.argv[1])+1, 2):
    best = None
    for dbl in range(0, 7):
        L = n - dbl
        if L < 4: continue
        for S in itertools.combinations(range(1, L), dbl - 1) if dbl > 0 else [()]:
            a = [1]*L
            if dbl > 0:
                a[0] = 2
                for s in S: a[s] = 2
            v = val(a)
            if best is None or v[0] > best[0]: best = (v[0], v[1], v[2], tuple(a))
    bnd = F(2) - F(4, n+1)
    print(n, float(best[0]), best[0], 'r', best[1], 'Tr', best[2], 'sizes', ''.join(map(str,best[3])), 'bound', bnd, 'EXCEEDS' if best[0] > bnd else '', flush=True)
