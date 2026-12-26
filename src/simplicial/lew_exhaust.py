"""Exhaustive test of Lew's conjecture (arXiv 2508.04209, Conjecture 1.5) for small complexes:

    sum of the k largest eigenvalues of L_{r-1}^+(X)  <=  f_r(X) + C(k, 2) + r k      for all k >= 1.

The nonzero spectrum of L_{r-1}^+ = d_r d_r^T is that of L_r^- = d_r^T d_r, which depends only on the r-faces, and
f_r is their number. So it is enough to try every set of r-faces (every (r+1)-subset family) on n vertices; lower faces
do not change either side. Every family is tried (no isomorphism reduction), in batches of equal size, with numpy's
batched symmetric eigensolver. A family whose slack is below -TOL is printed as CANDIDATE with its faces; candidates
must be rechecked exactly (verify/check_lew.py). The closest families to equality are reported too.

usage: python src/simplicial/lew_exhaust.py r n [part parts]
"""
import itertools, sys
from math import comb
import numpy as np

TOL = 1e-7


def ridge_tables(r, n):
    faces = list(itertools.combinations(range(n), r + 1))
    # S[a, b] = sign product for faces a, b sharing an r-subset (ridge), 0 otherwise
    m = len(faces); S = np.zeros((m, m))
    for a, b in itertools.combinations(range(m), 2):
        fa, fb = faces[a], faces[b]
        common = sorted(set(fa) & set(fb))
        if len(common) == r:
            ia = [i for i, v in enumerate(fa) if v not in common][0]
            ib = [i for i, v in enumerate(fb) if v not in common][0]
            S[a, b] = S[b, a] = (-1) ** ia * (-1) ** ib
    return faces, S


def run(r, n, part=0, parts=1):
    faces, S = ridge_tables(r, n); M = len(faces)
    worst = (np.inf, None, None); fails = 0; tested = 0
    bound_k = lambda m: np.array([m + comb(k, 2) + r * k for k in range(1, m + 1)], float)
    for m in range(1, M + 1):
        B = bound_k(m)
        batch, subsets = [], []
        def flush():
            nonlocal worst, fails, tested
            if not batch: return
            A = np.stack(batch)
            ev = np.linalg.eigvalsh(A)[:, ::-1]
            sl = (B[None, :] - np.cumsum(ev, axis=1))
            j = sl.argmin(axis=1); v = sl[np.arange(len(sl)), j]
            tested += len(sl)
            for t in np.nonzero(v < -TOL)[0]:
                fails += 1
                if fails <= 20:
                    print("CANDIDATE r=%d n=%d k=%d slack=%.6f faces=%s" % (r, n, j[t] + 1, v[t],
                          [faces[i] for i in subsets[t]]), flush=True)
            t = int(v.argmin())
            if v[t] < worst[0]: worst = (float(v[t]), int(j[t]) + 1, [faces[i] for i in subsets[t]])
            batch.clear(); subsets.clear()
        for idx, sub in enumerate(itertools.combinations(range(M), m)):
            if idx % parts != part: continue
            sub = list(sub)
            A = S[np.ix_(sub, sub)] + (r + 1) * np.eye(m)
            batch.append(A); subsets.append(sub)
            if len(batch) == 20000: flush()
        flush()
        print("r=%d n=%d m=%d done, tested so far %d, failures %d" % (r, n, m, tested, fails), flush=True)
    print("r=%d n=%d part %d/%d: families=%d failures=%d closest slack=%.6f at k=%s faces=%s"
          % (r, n, part, parts, tested, fails, worst[0], worst[1], worst[2]))


if __name__ == "__main__":
    a = [int(x) for x in sys.argv[1:]]
    run(*a)
