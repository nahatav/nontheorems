"""Lew's Conjecture 7.1 (arXiv 2508.04209), a strengthening of Brouwer's conjecture: for a graph G and 1 <= k <= n,

    sum of the k largest Laplacian eigenvalues  <=  |E| + k/2 + (1/2) sum_{i<=k} min(d_i, k),

d_1 >= d_2 >= ... the degrees. The paper also says a signless version (the same bound for the signless Laplacian
Q = D + A) is plausible; with --signless that is tested instead. Reads graph6 on stdin, evaluates in batches with numpy,
prints CANDIDATE lines (slack below -TOL; to be rechecked exactly) and a summary with the tightest graph.

usage: geng -c N | python src/spectral/lew71.py [--signless]
"""
import sys
import numpy as np

TOL = 1e-9


def decode(s):
    n = ord(s[0]) - 63; A = np.zeros((n, n)); bits = []
    for ch in s[1:]:
        x = ord(ch) - 63; bits.extend((x >> (5 - i)) & 1 for i in range(6))
    k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A


def main():
    signless = "--signless" in sys.argv
    batch, names = [], []
    stats = {"graphs": 0, "fail": 0, "tight": 0}
    best = [np.inf, None, None]

    def flush():
        if not batch: return
        A = np.stack(batch); n = A.shape[1]
        deg = A.sum(2)
        L = (np.einsum("bi,ij->bij", deg, np.eye(n)) + (A if signless else -A))
        ev = np.linalg.eigvalsh(L)[:, ::-1]
        S = np.cumsum(ev, axis=1)
        m = deg.sum(1) / 2
        ds = -np.sort(-deg, axis=1)
        ks = np.arange(1, n + 1)
        minsum = np.cumsum(np.minimum(ds[:, None, :], ks[None, :, None]) *
                           (np.arange(n)[None, None, :] < ks[None, :, None]), axis=2)[:, np.arange(n), np.arange(n)]
        bound = m[:, None] + ks[None, :] / 2 + minsum / 2
        sl = bound - S
        j = sl.argmin(1); v = sl[np.arange(len(sl)), j]
        stats["graphs"] += len(v)
        stats["tight"] += int((np.abs(v) <= TOL).sum())
        for t in np.nonzero(v < -TOL)[0]:
            stats["fail"] += 1
            if stats["fail"] <= 30:
                print("CANDIDATE n=%d k=%d slack=%.9f %s" % (n, j[t] + 1, v[t], names[t]), flush=True)
        t = int(v.argmin())
        if v[t] < best[0]: best[:] = [float(v[t]), int(j[t]) + 1, names[t]]
        batch.clear(); names.clear()

    cur_n = None
    for line in sys.stdin:
        s = line.strip()
        if not s: continue
        A = decode(s)
        if cur_n is not None and A.shape[0] != cur_n: flush()
        cur_n = A.shape[0]; batch.append(A); names.append(s)
        if len(batch) == 50000: flush()
    flush()
    print("%s: graphs=%d failures=%d with equality=%d closest slack=%.9f at k=%s graph %s" %
          ("signless" if signless else "laplacian", stats["graphs"], stats["fail"], stats["tight"], best[0], best[1], best[2]))


if __name__ == "__main__":
    main()
