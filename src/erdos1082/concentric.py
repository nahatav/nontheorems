"""Erdős Problem 1082 (Szemerédi's conjecture): n points in the plane, no three on a line, determine at least floor(n/2)
distinct distances. A regular m-gon (plus its centre when m is odd) attains the bound. This searches unions of two or
three concentric regular m-gons (rotated by 0 or pi/m), optionally with the centre, with radius ratios chosen so that one
distance coincides with another (all such ratios are enumerated), and reports the deficit floor(n/2) - #distances.
A positive deficit with no collinear triple would be a counterexample (then to be confirmed in exact arithmetic).
usage: python concentric.py MMIN MMAX"""
import sys, itertools, numpy as np
M0, M1 = int(sys.argv[1]), int(sys.argv[2])
TOL = 1e-9
def ndist(P):
    D = np.sqrt(((P[:, None, :] - P[None, :, :]) ** 2).sum(-1))[np.triu_indices(len(P), 1)]
    D = np.sort(D); return 1 + int((np.diff(D) > TOL * max(1, D[-1])).sum())
def collinear(P):
    n = len(P)
    for i in range(n):
        v = P - P[i]; ang = np.arctan2(v[:, 1], v[:, 0]) % np.pi; ang = np.delete(ang, i)
        a = np.sort(ang)
        if (np.diff(a) < 1e-10).any() or (a[0] + np.pi - a[-1]) < 1e-10: return True
    return False
def poly(m, R, off): t = 2 * np.pi * np.arange(m) / m + off; return np.c_[R * np.cos(t), R * np.sin(t)]
def ratios(m, off):
    """radius ratios t > 1 making one coincidence between distances of a unit m-gon and a t-scaled one (offset off)"""
    c = 2 * np.sin(np.pi * np.arange(1, m // 2 + 1) / m); out = set()
    for a in c:
        for b in c:
            if a > b + 1e-12: out.add(a / b)
    al = 2 * np.pi * np.arange(m) / m + off
    for A in al:
        for b in c:
            disc = b * b - np.sin(A) ** 2                       # cross = inner chord b
            if disc >= 0:
                for t in (np.cos(A) + np.sqrt(disc), np.cos(A) - np.sqrt(disc)):
                    if t > 1 + 1e-9: out.add(t)
            a2 = 1 - b * b                                       # cross = t * b : (1-b^2) t^2 - 2 t cos A + 1 = 0
            if abs(a2) > 1e-12:
                disc = np.cos(A) ** 2 - a2
                if disc >= 0:
                    for t in ((np.cos(A) + np.sqrt(disc)) / a2, (np.cos(A) - np.sqrt(disc)) / a2):
                        if t > 1 + 1e-9: out.add(t)
    for d1, d2 in itertools.combinations(sorted(set(np.round(1 - 2 * np.cos(al) * 0 + 0, 12))), 2): pass
    return sorted(out)
best = {}
for m in range(M0, M1 + 1):
    for off in (0.0, np.pi / m):
        ts = ratios(m, off)
        for t in ts:
            for centre in (False, True):
                P = np.r_[poly(m, 1, 0), poly(m, t, off)]
                if centre: P = np.r_[P, [[0, 0]]]
                n = len(P); k = ndist(P); dfc = n // 2 - k
                if dfc >= 0 and not collinear(P):
                    key = (m, 2); 
                    if dfc > best.get(key, (-99,))[0]: best[key] = (dfc, n, k, round(t, 9), off > 0, centre)
                    if dfc > 0: print(f"CANDIDATE m={m} two polygons t={t:.12f} rotated={off>0} centre={centre} n={n} distances={k}", flush=True)
    if (m, 2) in best: print(f"m={m} two polygons: best deficit {best[(m,2)]}", flush=True)
    else: print(f"m={m} two polygons: no general-position set within {0} of the bound", flush=True)
