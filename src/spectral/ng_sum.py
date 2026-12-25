"""Liu-Sun-Das (arXiv 2612.32121) Conjecture 5.1: for n = 2s+2, K1 v (K_s u K_{s+1}) uniquely minimizes
lambda2(G) + lambda2(complement G) over connected G (lambda2 = second smallest normalized Laplacian eigenvalue).
Streams connected graph6 from stdin (geng -c N); prints the minimum, all graphs within 1e-9 of it, and the conjectured value.
usage: geng -c N | python ng_sum.py N"""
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


def conj_graph(s):
    n = 2 * s + 2; A = np.zeros((n, n))
    for i in range(1, n): A[0, i] = A[i, 0] = 1
    for blk in (range(1, s + 1), range(s + 1, n)):
        for i in blk:
            for j in blk:
                if i != j: A[i, j] = 1
    return A

def main():
    n = int(sys.argv[1]); s = (n - 2) // 2; A0 = conj_graph(s); C0 = 1 - A0 - np.eye(n)
    target = lam2(np.array([A0]))[0] + lam2(np.array([C0]))[0]
    vals = []; names = []; batch = []; total = 0
    def flush():
        if not batch: return
        As = np.array(batch); C = 1 - As - np.eye(n)
        v = lam2(As) + lam2(C); vals.extend(v.tolist()); batch.clear()
    keep = []; best = 9.0
    for line in sys.stdin:
        _, A = parse(line); batch.append(A); names.append(line.strip()); total += 1
        if len(batch) == 4096:
            start = len(vals); flush()
            for i in range(start, len(vals)):
                if vals[i] < best + 1e-6: keep.append((vals[i], names[i]))
            best = min(best, min(vals[start:])); vals.clear(); names.clear(); keep = [k for k in keep if k[0] < best + 1e-6]
    start = len(vals); flush()
    for i in range(start, len(vals)):
        if vals[i] < best + 1e-6: keep.append((vals[i], names[i]))
    if vals: best = min(best, min(vals))
    keep = sorted(k for k in keep if k[0] < best + 1e-6)
    print(f"n={n}: {total} connected graphs; min sum {best:.10f}; conjectured graph {target:.10f}; below-conjecture: "
          f"{sum(1 for v, _ in keep if v < target - 1e-9)}; minimizers within 1e-6: {[(round(v, 10), g) for v, g in keep[:8]]}", flush=True)

if __name__ == "__main__":
    main()
