"""Forsgård–Shapiro conjectures (arXiv 1503.05295, Conjectures 8, 9, 10): for f = sum a_k z^k with a_k > 0, the number of
real zeros is at most (8) the number of corners of max_k(log a_k + k x + log C(n,k)), (9) v(f) built from
(k+1) a_k^2 - k a_{k-1} a_{k+1} > 0, (10) v(f) built from a_k^2 - a_{k-1} a_{k+1} >= 0. Random log-coefficients plus hill
climbing on (real zeros - bound), real zeros counted as sign changes on a grid (a lower bound); hits are rechecked with exact Sturm counts (src/forsgard/exact.py).
usage: python search.py CONJ NMIN NMAX SECONDS SEED"""
import sys, time, numpy as np
from math import comb, log
C, N0, N1, SECS, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
rng = np.random.default_rng(seed)
def nreal_L(L):
    """sign changes of f(-e^t) on a fine grid (a lower bound for the number of real zeros, all of which are negative);
    terms scaled by the largest one at each t, so wide coefficient ranges do not overflow"""
    k = np.arange(len(L)); T = np.max(np.abs(L - L[-1])) + np.max(np.abs(L - L[0])) + 2
    t = np.linspace(-T, T, 6000); E = L[None, :] + k[None, :] * t[:, None]; m = E.max(1, keepdims=True)
    val = (np.where(k % 2, -1.0, 1.0)[None, :] * np.exp(E - m)).sum(1)
    sg = np.sign(val[np.abs(val) > 1e-12]); return int((sg[1:] != sg[:-1]).sum())
def corners(a):
    n = len(a) - 1; P = [(k, log(a[k]) + log(comb(n, k))) for k in range(n + 1)]
    H = []                                                    # upper hull
    for p in P:
        while len(H) >= 2 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1]) - (H[-1][1]-H[-2][1])*(p[0]-H[-2][0]) >= 0: H.pop()
        H.append(p)
    return len(H) - 1
def v(a, which):
    n = len(a) - 1; A = lambda k: a[k] if 0 <= k <= n else 0.0
    if which == 9: ks = [k for k in range(n + 1) if (k+1)*A(k)**2 - k*A(k-1)*A(k+1) > 0]
    else: ks = [k for k in range(n + 1) if A(k)**2 - A(k-1)*A(k+1) >= 0]
    return sum(1 for x, y in zip(ks, ks[1:]) if (x - y) % 2)
bound = corners if C == 8 else (lambda a: v(a, C))
def score(L): a = np.exp(L); return nreal_L(L) - bound(a)
t0 = time.time(); best = -99; tries = 0
while time.time() - t0 < SECS:
    n = int(rng.integers(N0, N1 + 1)); L = rng.normal(0, rng.uniform(0.5, 6), n + 1) + rng.uniform(-1, 1) * np.arange(n + 1) ** 1.0
    s = score(L); tries += 1
    for it in range(400):
        M = L + rng.normal(0, 0.4, n + 1) * (rng.random(n + 1) < 0.3); sm = score(M)
        if sm >= s: L, s = M, sm
    if s > best:
        best = s; print(f"conj {C} n={n} best real zeros - bound = {s}  log a = {np.round(L, 4).tolist()}", flush=True)
print(f"conj {C} tries={tries} best real zeros - bound = {best}")
