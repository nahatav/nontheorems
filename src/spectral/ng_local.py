"""Local search around the extremal graphs of FKK Conjecture 1 (K1 + K_{s,s}, K1 v 2K_s, and even-n analogues):
evaluate max{lambda2(G), lambda2(Gc)} for every graph within edit distance <= 2 of a seed and report the minimum
relative to 2/(n-1). usage: python ng_local.py nmin nmax"""
import sys, itertools, numpy as np

def lam2(A):
    d = A.sum(1); inv = np.where(d > 0, 1 / np.sqrt(np.where(d > 0, d, 1)), 0.0)
    return np.linalg.eigvalsh(np.diag((d > 0) * 1.0) - inv[:, None] * A * inv[None, :])[1]

def score(A):
    n = len(A); return max(lam2(A), lam2(1 - A - np.eye(n)))

def seeds(n):
    out = {}
    for a in range(1, n):            # K1 plus K_{a,b}, a + b = n - 1
        b = n - 1 - a
        if b < a: continue
        A = np.zeros((n, n)); A[1:1 + a, 1 + a:] = 1; A[1 + a:, 1:1 + a] = 1; out[f"K1+K{a},{b}"] = A
    for a in range(1, n - 1):        # K1 v (K_a + K_b)
        b = n - 1 - a
        if b < a: continue
        A = np.zeros((n, n)); A[1:1 + a, 1:1 + a] = 1; A[1 + a:, 1 + a:] = 1; A[0, :] = A[:, 0] = 1
        np.fill_diagonal(A, 0); out[f"K1v(K{a}+K{b})"] = A
    return out

for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    bound = 2 / (n - 1); best = (9, None)
    pairs = list(itertools.combinations(range(n), 2))
    for name, A in seeds(n).items():
        s0 = score(A)
        if s0 < best[0]: best = (s0, name)
        for (i, j) in pairs:
            A[i, j] = A[j, i] = 1 - A[i, j]
            s1 = score(A)
            if s1 < best[0] - 1e-12: best = (s1, f"{name} flip {i}{j}")
            if n <= 15:
                for (k, l) in pairs:
                    if (k, l) <= (i, j): continue
                    A[k, l] = A[l, k] = 1 - A[k, l]
                    s2 = score(A)
                    if s2 < best[0] - 1e-12: best = (s2, f"{name} flip {i},{j} and {k},{l}")
                    A[k, l] = A[l, k] = 1 - A[k, l]
            A[i, j] = A[j, i] = 1 - A[i, j]
    print(f"n={n}: bound {bound:.6f}, best {best[0]:.6f} ({best[1]}), margin {best[0]-bound:+.2e}", flush=True)
