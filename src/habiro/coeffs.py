"""Exact Taylor coefficients of Habiro-type q-series after the substitutions q -> 1-x, 1/(1+x), (1-x)/(1+x)
(Goswami, Jha, Kim, Osburn, Math. Z. 304 (2023), arXiv 2204.02628, Conjecture 4.1 parts (2) and (3)).
All arithmetic is in Z[[x]]/(x^(N+1)); only factors (q;q)_k or (q;q^2)_k have positive x-valuation, which bounds the sums."""
import sys
from functools import lru_cache
from math import comb
N = 30
SUB = "inv"
def mul(a, b):
    c = [0] * (N + 1)
    for i, ai in enumerate(a):
        if ai:
            for j in range(N + 1 - i): c[i + j] += ai * b[j]
    return c
def addto(a, b):
    for i in range(N + 1): a[i] += b[i]
ONE = lambda: [1] + [0] * N
@lru_cache(maxsize=None)
def qpow(e):
    """q^e as a series in x."""
    if SUB == "1-x": return tuple((-1) ** j * comb(e, j) if j <= e else 0 for j in range(N + 1))
    if SUB == "inv": return tuple((-1) ** j * comb(e + j - 1, j) if e else int(j == 0) for j in range(N + 1))
    # (1-x)/(1+x)
    a = [(-1) ** j * comb(e, j) if j <= e else 0 for j in range(N + 1)]
    b = [(-1) ** j * comb(e + j - 1, j) if e else int(j == 0) for j in range(N + 1)]
    return tuple(mul(a, b))
def one_minus(e): s = [-v for v in qpow(e)]; s[0] += 1; return s
@lru_cache(maxsize=None)
def qbin(a, b, base):
    """Gaussian binomial [a choose b] in q^base."""
    if b < 0 or b > a: return tuple([0] * (N + 1))
    if b == 0 or b == a: return tuple(ONE())
    s = list(qbin(a - 1, b - 1, base)); addto(s, mul(list(qpow(base * b)), list(qbin(a - 1, b, base)))); return tuple(s)
def G(k):
    """G_k(q) = sum over n_k >= ... >= n_1 >= 0 of q^(n_k + sum_{i<k} (2 n_i^2 + c_i n_i)) (q;q^2)_{n_k} prod [n_{i+1} choose n_i]_{q^2},
    with c_i = 2 for every i < k. (3.19) as printed reads 2n_{k-1}^2 + n_{k-1}; only c_i = 2 reproduces the paper's
    Table 8 (k = 3: 1, 6, 42, 518, 9674, 239302)."""
    # H[m] = sum over chains n_{j} <= ... below the top, with top value m
    H = [ONE() for m in range(N + 1)]          # level 0: empty product
    for j in range(1, k):                       # add n_j, j = 1 .. k-1
        c = 2
        Hn = []
        for m in range(N + 1):
            s = [0] * (N + 1)
            for n in range(m + 1):
                addto(s, mul(mul(list(qbin(m, n, 2)), list(qpow(2 * n * n + c * n))), H[n]))
            Hn.append(s)
        H = Hn
    tot = [0] * (N + 1); poch = ONE()
    for nk in range(N + 1):
        addto(tot, mul(mul(list(qpow(nk)), poch), H[nk]))
        poch = mul(poch, one_minus(2 * nk + 1))
    return tot
def X(m, l):
    """X_m^(l)(q) = sum (q)_{k_m} q^(k_1^2+...+k_{m-1}^2 + k_{l+1}+...+k_{m-1}) prod_{i=1}^{m-1} [k_{i+1}+delta_{i,l} choose k_i]."""
    D = [ONE() for a in range(N + 2)]           # D_0(a) = 1
    for i in range(1, m):
        e = 1 if i >= l + 1 else 0
        Dn = []
        for a in range(N + 2):
            s = [0] * (N + 1)
            sh = 1 if i - 1 == l and i - 1 >= 1 else 0      # D_{i-1} is evaluated at k_i + delta_{i-1,l}
            for ki in range(min(a, N + 1) + 1):
                addto(s, mul(mul(list(qbin(a, ki, 1)), list(qpow(ki * ki + e * ki))), D[min(ki + sh, N + 1)]))
            Dn.append(s)
        D = Dn
    tot = [0] * (N + 1); poch = ONE()
    for km in range(N + 1):
        top = km + (1 if l == m - 1 and m > 1 else 0)
        addto(tot, mul(poch, D[top] if m > 1 else ONE()))
        poch = mul(poch, one_minus(km + 1))
    return tot
if __name__ == "__main__":
    N = int(sys.argv[2]); SUB = sys.argv[1]
    for k in range(1, 4): print("G", k, G(k)[:9])
    for l in range(0, 5): print("X5", l, X(5, l)[:8])
