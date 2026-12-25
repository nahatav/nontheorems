"""Conjecture 9.5 of arXiv 2506.07264: (i) maximal planar G, n >= 10: s+(G) >= 3n; (ii) maximal outerplanar G, n >= 8:
s+(G) >= 2n. Search by simulated annealing over triangulations with edge flips (a flip keeps the class: interior edges of
a planar triangulation, diagonals of a polygon triangulation), minimising s+ - c n.
usage: python triang_search.py planar|outer N SECONDS SEED"""
import sys, time, random, numpy as np
kind, N, SECS, seed = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); random.seed(seed)
c = 3 if kind == 'planar' else 2
def start():
    if kind == 'outer': return [tuple(sorted((0, i, i + 1))) for i in range(1, N - 1)]               # fan of an N-gon
    m = N - 2; T = []                                                                            # bipyramid over C_m
    for i in range(m): j = (i + 1) % m; T += [tuple(sorted((i, j, m))), tuple(sorted((i, j, m + 1)))]
    return T
def edges(T):
    E = {}
    for t in T:
        for e in ((t[0], t[1]), (t[0], t[2]), (t[1], t[2])): E.setdefault(e, []).append(t)
    return E
def score(T):
    A = np.zeros((N, N))
    for t in T:
        for a, b in ((t[0], t[1]), (t[0], t[2]), (t[1], t[2])): A[a, b] = A[b, a] = 1
    ev = np.linalg.eigvalsh(A); return (ev[ev > 1e-10] ** 2).sum() - c * N
def flip(T):
    E = edges(T); inner = [e for e, ts in E.items() if len(ts) == 2]
    for _ in range(20):
        e = random.choice(inner); t1, t2 = E[e]
        a = [x for x in t1 if x not in e][0]; b = [x for x in t2 if x not in e][0]
        if tuple(sorted((a, b))) in E: continue
        if kind == 'planar' and min(len(E[(min(e[0],x),max(e[0],x))]) for x in (a,b)) < 1: continue
        new = [t for t in T if t not in (t1, t2)] + [tuple(sorted((a, b, e[0]))), tuple(sorted((a, b, e[1])))]
        if kind == 'planar':                                   # keep minimum degree >= 3 (degree drops at e's ends)
            deg = {}
            for t in new:
                for x in t: deg[x] = deg.get(x, 0) + 1
            if min(deg.get(e[0], 0), deg.get(e[1], 0)) < 3: continue
        return new
    return T
T = start(); cur = score(T); best = (cur, T); t0 = time.time(); Temp = 0.5; it = 0
while time.time() - t0 < SECS:
    new = flip(T); s = score(new); it += 1
    if s <= cur or random.random() < np.exp((cur - s) / Temp): T, cur = new, s
    if cur < best[0]:
        best = (cur, list(T))
        if cur < -1e-9: print(f"CANDIDATE {kind} n={N} s+-{c}n={cur:.10f} triangles={T}", flush=True)
    Temp = max(0.01, Temp * 0.9995)
    if it % 4000 == 0: T = start(); cur = score(T); Temp = 0.5      # restart
print(f"{kind} n={N} iterations={it} best s+ - {c}n = {best[0]:.10f}")
