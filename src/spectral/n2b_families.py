# N2b: LE >= 2(n - alpha). Exact families with closed-form Laplacian spectra.
import itertools, sys
from fractions import Fraction
def LE_from(mu, n, m):
    d = 2*m/n
    return sum(abs(x-d) for x in mu)
best = (1e9, None)
# 1) threshold graphs: creation word w[1..n-1] in {0 isolated, 1 dominating}, last must be 1 (connected)
nmax = int(sys.argv[1])
for n in range(3, nmax+1):
    bn = (1e9, None)
    for code in range(1 << (n-2)):
        w = [(code >> i) & 1 for i in range(n-2)] + [1]
        deg = [0]*n
        for j, b in enumerate(w, start=1):  # vertex j added
            if b:
                for i in range(j): deg[i] += 1
                deg[j] = j
        m = sum(deg)//2
        mu = [sum(1 for x in deg if x >= j) for j in range(1, n+1)]  # Merris: conjugate partition (n entries, last 0)
        alpha = 1 + w.count(0)
        slack = LE_from(mu, n, m) - 2*(n - alpha)
        if slack < bn[0]: bn = (slack, ''.join(map(str, w)))
    print('threshold n=%d min slack %.6f word %s' % (n, bn[0], bn[1]), flush=True)
    if bn[0] < best[0]: best = bn
# 2) complete multipartite graphs: Laplacian eigenvalues 0, n^(p-1), (n - n_i)^(n_i - 1)
def parts(n, maxp=None):
    if n == 0: yield []; return
    for k in range(min(n, maxp or n), 0, -1):
        for r in parts(n-k, k): yield [k]+r
for n in range(3, 61):
    bn = (1e9, None)
    for P in parts(n):
        if len(P) < 2: continue
        m = (n*n - sum(x*x for x in P))//2
        mu = [0] + [n]*(len(P)-1) + [x for ni in P for x in [n-ni]*(ni-1)]
        slack = LE_from(mu, n, m) - 2*(n - max(P))
        if slack < bn[0]: bn = (slack, P)
    if n % 10 == 0 or bn[0] < 1e-9: print('multipartite n=%d min slack %.6f at %s' % (n, bn[0], bn[1]), flush=True)
