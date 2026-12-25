"""Disjoint unions against Conjecture 6.4 of arXiv 2603.27434: median eigenvalues of a graph of average degree <= d (d >= 2)
are at most sqrt(d-1) in absolute value. A union of c_H copies of each connected graph H has N = sum c_H n_H eigenvalues
(the multiset union of the spectra) and average degree sum c_H 2m_H / N. For a threshold t > 1, the lower median is <= -t once
at least N/2 eigenvalues are <= -t, and the bound is < t once average degree < 1 + t^2. With a_H = k_H - n_H/2 and
b_H = (1+t^2) n_H - 2 m_H (k_H = eigenvalues <= -t, or >= t for the upper side), a counterexample exists iff some
nonnegative combination has sum a >= 0 and sum b > 0; with two components that is a 2x2 cone test.
usage: nauty-geng -cq N | python3 median_mixtures.py     (reads all connected graphs of the given orders)"""
import sys, numpy as np
graphs = []
for line in sys.stdin:
    s = line.strip(); n = ord(s[0]) - 63; A = np.zeros((n, n)); k = 0
    for j in range(n):
        for i in range(j):
            if (ord(s[1 + k // 6]) - 63) >> (5 - k % 6) & 1: A[i, j] = A[j, i] = 1
            k += 1
    graphs.append((s, n, int(A.sum()) // 2, np.linalg.eigvalsh(A)))
ts = sorted({round(abs(x), 7) for _, _, _, ev in graphs for x in ev if abs(x) > 1 + 1e-9})
N = max(g[1] for g in graphs); E = np.full((len(graphs), N), np.nan)
for r, g in enumerate(graphs): E[r, :g[1]] = g[3]
nv = np.array([g[1] for g in graphs], float); mv = np.array([g[2] for g in graphs], float)
best = None
for side in (-1, 1):
    for t in ts:
        tt = t - 1e-7
        k = np.sum(E <= -tt, axis=1) if side < 0 else np.sum(E >= tt, axis=1)
        a = k - nv / 2; b = (1 + t * t) * nv - 2 * mv
        single = np.where((a >= 0) & (b > 1e-9))[0]
        if len(single): print("single", side, t, graphs[single[0]][0]); continue
        P = np.where((a > 0) & (b <= 1e-9))[0]; Q = np.where((a < 0) & (b > 1e-9))[0]
        if not len(P) or not len(Q): continue
        r1 = np.abs(b[P]) / a[P]; r2 = b[Q] / np.abs(a[Q]); i, j = np.argmin(r1), np.argmax(r2)
        gap = r2[j] - r1[i]
        if best is None or gap > best[0]: best = (gap, side, t, graphs[P[i]][0], graphs[Q[j]][0])
        if gap > 1e-9: print("PAIR side", side, "t", t, graphs[P[i]][0], graphs[Q[j]][0], "gap", gap)
print("thresholds tried:", len(ts))
print("closest pair: gap %.6g side %d t %.6f %s + %s" % best if best else "no pair candidates")
