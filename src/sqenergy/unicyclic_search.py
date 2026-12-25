"""Local search for Conjecture 9.1 of arXiv 2506.07264 (unicyclic graph, odd cycle length k: k = 3 mod 4 => s+ > n;
k = 1 mod 4 => s+ < n; for unicyclic graphs s+ + s- = 2n so both halves reduce to the sign of s+ - n).
Fixed cycle C_k; trees hang from cycle vertices. Moves: add a leaf anywhere, delete a leaf off the cycle, move a leaf.
Objective: signed margin  sgn * (s+ - n)  with sgn = +1 for k = 3 mod 4, -1 for k = 1 mod 4; a violation is margin <= 0.
usage: python unicyclic_search.py K NMAX SECONDS SEED"""
import sys, time, random, numpy as np
k, NMAX, SECS, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
random.seed(seed); sgn = 1 if k % 4 == 3 else -1
def margin(par):                      # par[v] = parent of tree vertex v (index >= k); cycle 0..k-1
    n = k + len(par); A = np.zeros((n, n))
    for i in range(k): A[i, (i+1) % k] = A[(i+1) % k, i] = 1
    for v, p in enumerate(par): A[k+v, p] = A[p, k+v] = 1
    ev = np.linalg.eigvalsh(A); return sgn * ((ev[ev > 1e-10]**2).sum() - n)
def leaves(par):
    has_child = set(par); return [v for v in range(len(par)) if (k+v) not in has_child]
def remove(par, v):                    # remove tree vertex k+v (a leaf), relabel
    out = []
    for i, p in enumerate(par):
        if i == v: continue
        out.append(p if p < k+v else p-1)
    return out
best = (9, None); t0 = time.time(); runs = 0
while time.time() - t0 < SECS:
    runs += 1; par = [random.randrange(k) for _ in range(random.randint(0, k))]
    cur = margin(par); T = 0.02
    for it in range(3000):
        mv = random.random(); new = list(par)
        if (mv < 0.4 or not new) and k + len(new) < NMAX: new.append(random.randrange(k + len(new)))
        elif mv < 0.7 and new: new = remove(new, random.choice(leaves(new)))
        elif new:
            v = random.choice(leaves(new)); cand = [u for u in range(k + len(new)) if u != k+v]
            new[v] = random.choice(cand)
            if new[v] > k+v: continue   # keep parents earlier (tree property)
        m = margin(new)
        if m <= cur or random.random() < np.exp((cur - m) / T): par, cur = new, m
        if cur < best[0]:
            best = (cur, list(par))
            if cur <= 1e-9: print(f"CANDIDATE k={k} n={k+len(par)} margin={cur:.12f} par={par}", flush=True)
        T *= 0.999
print(f"k={k} NMAX={NMAX} runs={runs} best margin={best[0]:.12f} n={k+len(best[1])} par={best[1]}")
