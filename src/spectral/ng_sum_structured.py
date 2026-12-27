"""Liu-Sun-Das Conjecture 5.1 beyond the exhaustive range: is K1 v (K_s u K_{s+1}) still the minimiser of
lambda2(G) + lambda2(complement) (normalized Laplacian) at even orders 12 to 20?  Floating point; a lower value would need
exact confirmation.

    python src/spectral/ng_sum_structured.py joins          # K_t v (union of cliques), every t and partition, n <= 20
    python src/spectral/ng_sum_structured.py flips N        # every connected graph 1 or 2 edge changes from the conjecture
    python src/spectral/ng_sum_structured.py anneal N SEEDS STEPS
"""
import itertools, math, random, sys
import numpy as np, networkx as nx
def lam2(A):
    d = A.sum(1)
    if (d == 0).any(): return 0.0          # isolated vertex: disconnected
    r = 1 / np.sqrt(d); N = np.eye(len(A)) - A * r[:, None] * r[None, :]
    return np.linalg.eigvalsh(N)[1]
def score(A):
    C = 1 - A - np.eye(len(A)); return lam2(A) + lam2(C)
def conj(s):
    n = 2 * s + 2; A = np.zeros((n, n)); A[0, 1:] = A[1:, 0] = 1
    for blk in (range(1, s + 1), range(s + 1, n)):
        for i, j in itertools.combinations(blk, 2): A[i, j] = A[j, i] = 1
    return A
def partitions(n, maxp=None):
    if maxp is None: maxp = n
    if n == 0: yield []; return
    for p in range(min(n, maxp), 0, -1):
        for q in partitions(n - p, p): yield [p] + q
def join_cliques(t, parts):
    n = t + sum(parts); A = np.ones((n, n)) - np.eye(n); v = t; blocks = []
    for p in parts: blocks.append(range(v, v + p)); v += p
    for a, b in itertools.combinations(blocks, 2):
        for i in a:
            for j in b: A[i, j] = A[j, i] = 0
    return A

def run(n, seed, steps, start):
    rng = random.Random(seed); s = (n - 2) // 2
    if start == "conj":
        A = conj(s)
        for _ in range(rng.randint(1, 6)):
            i, j = rng.sample(range(n), 2); A[i, j] = A[j, i] = 1 - A[i, j]
    else:
        A = np.zeros((n, n))
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.5: A[i, j] = A[j, i] = 1
    cur = score(A); best = (cur, A.copy()); T0 = 0.05
    for it in range(steps):
        T = T0 * (1 - it / steps) + 1e-6
        i, j = rng.sample(range(n), 2); A[i, j] = A[j, i] = 1 - A[i, j]
        v = score(A)
        if v <= 1e-12: v = 9          # G or complement disconnected: excluded unless both connected? see below
        if v < cur or rng.random() < math.exp((cur - v) / T): cur = v
        else: A[i, j] = A[j, i] = 1 - A[i, j]
        if cur < best[0]: best = (cur, A.copy())
    return best

def joins():
    for s in range(1, 10):
        n = 2 * s + 2; c = score(conj(s)); best = (9, None)
        for t in range(1, n - 1):
            for parts in partitions(n - t):
                if len(parts) >= 2 and (t, parts) != (1, [s + 1, s]):
                    v = score(join_cliques(t, parts))
                    if v < best[0]: best = (v, (t, parts))
        print(f"n={n} conjectured {c:.10f}  best other join of cliques {best[0]:.10f} {best[1]}")

def flips(n):
    s = (n - 2) // 2; A0 = conj(s); c = score(A0); pairs = list(itertools.combinations(range(n), 2)); best = 9; cnt = 0
    for k in (1, 2):
        for F in itertools.combinations(pairs, k):
            A = A0.copy()
            for i, j in F: A[i, j] = A[j, i] = 1 - A[i, j]
            if not nx.is_connected(nx.from_numpy_array(A)): continue
            v = score(A); cnt += 1; best = min(best, v)
            if v < c - 1e-9: print("LOWER", F, v)
    print(f"n={n}: {cnt} connected graphs; smallest {best:.10f} against {c:.10f}")

def anneal(n, seeds, steps):
    s = (n - 2) // 2; C = nx.from_numpy_array(conj(s)); out = []
    for sd in range(seeds):
        v, A = run(n, sd, steps, "conj" if sd % 2 else "random"); G = nx.from_numpy_array(A)
        out.append((round(float(v), 10), nx.is_connected(G) and nx.is_isomorphic(G, C), nx.is_connected(G)))
    print(f"n={n} conjectured {score(conj(s)):.10f}; best runs (value, is the conjectured graph, connected):", sorted(out)[:5])

if __name__ == "__main__":
    m = sys.argv[1]
    if m == "joins": joins()
    elif m == "flips": flips(int(sys.argv[2]))
    else: anneal(*map(int, sys.argv[2:5]))
