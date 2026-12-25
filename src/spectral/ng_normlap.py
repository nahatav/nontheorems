"""Faught-Kempton-Knudson (Appl. Math. Comput. 480 (2024)), Conjecture 1, open for 5 <= n <= 487 after arXiv 2612.39064:
every graph G of order n >= 5 has max{lambda2(G), lambda2(complement G)} >= 2/(n-1), lambda2 = second smallest eigenvalue of the
normalized Laplacian (isolated vertex: zero diagonal of D^{-1/2}). Streams graph6 from stdin; prints per n the minimum of the
max, the graphs attaining it, and any graph below 2/(n-1) - 1e-9 (a candidate, to be confirmed exactly).
usage: geng N | python ng_normlap.py N"""
import sys, numpy as np

def parse(line):
    b = [c - 63 for c in line.strip().encode()]; n = b[0]; bits = []
    for x in b[1:]:
        bits += [(x >> (5 - i)) & 1 for i in range(6)]
    A = np.zeros((n, n)); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return n, A

def lam2(As):
    d = As.sum(axis=2); inv = np.where(d > 0, 1 / np.sqrt(np.where(d > 0, d, 1)), 0.0)
    n = As.shape[1]; I = np.eye(n)
    L = (d > 0)[:, :, None] * I - inv[:, :, None] * As * inv[:, None, :]
    return np.linalg.eigvalsh(L)[:, 1]

def main():
    n = int(sys.argv[1]); bound = 2 / (n - 1); best = (9, []); bad = []; batch = []; names = []; total = 0
    def flush():
        nonlocal best
        if not batch: return
        As = np.array(batch); C = 1 - As - np.eye(n)
        m = np.maximum(lam2(As), lam2(C))
        for v, g in zip(m, names):
            if v < best[0] - 1e-9: best = (v, [g])
            elif abs(v - best[0]) <= 1e-9 and len(best[1]) < 10: best[1].append(g)
            if v < bound - 1e-9: bad.append((v, g))
        batch.clear(); names.clear()
    for line in sys.stdin:
        if not line.strip(): continue
        batch.append(parse(line)[1]); names.append(line.strip()); total += 1
        if len(batch) == 20000: flush()
    flush()
    print(f"n={n}: {total} graphs; 2/(n-1) = {bound:.6f}; min of max = {best[0]:.6f} at {best[1][:6]}; below bound: {len(bad)}")
    for v, g in sorted(bad)[:20]: print("  candidate", g, f"{v:.6f}")

main()
