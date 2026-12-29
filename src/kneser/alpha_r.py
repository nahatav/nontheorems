# alpha_r(K_{n:k}) (largest union of r intersecting k-uniform families on [n]) by CP-SAT, against the
# constructions of Conjectures A and B of arXiv 2612.43430.
import sys, itertools, math, time
from ortools.sat.python import cp_model
def partitions(n, r, mn=1):
    if r == 1:
        if n >= mn: yield (n,)
        return
    for a in range(mn, n // r + 1):
        for rest in partitions(n - a, r - 1, a): yield (a,) + rest
def conjA_best(n, k, r):
    V = list(itertools.combinations(range(n), k)); best = (0, None)
    for sizes in partitions(n, r):
        blocks = []; s = 0
        for m in sizes: blocks.append(list(range(s, s + m))); s += m
        for hs in itertools.product(*[range(1, (m + 1) // 2 + 1) for m in sizes]):
            cnt = 0
            for K in V:
                Ks = set(K)
                for B, m, h in zip(blocks, sizes, hs):
                    t = len(Ks.intersection(B))
                    if t >= m - h + 1 or (B[0] in Ks and t >= h): cnt += 1; break
            if cnt > best[0]: best = (cnt, (sizes, hs))
    return best
def alpha_r(n, k, r, tlim, lb):
    V = list(itertools.combinations(range(n), k)); idx = {v: i for i, v in enumerate(V)}
    m = cp_model.CpModel(); x = [[m.NewBoolVar('') for c in range(r)] for v in V]
    for i in range(len(V)): m.Add(sum(x[i]) <= 1)
    for i, u in enumerate(V):
        su = set(u)
        for j in range(i + 1, len(V)):
            if not su.intersection(V[j]):
                for c in range(r): m.AddBoolOr([x[i][c].Not(), x[j][c].Not()])
    # break colour symmetry: colour c's smallest member index increases with c (weak: x[0][0] if used)
    m.Maximize(sum(x[i][c] for i in range(len(V)) for c in range(r)))
    m.Add(sum(x[i][c] for i in range(len(V)) for c in range(r)) >= lb)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tlim; s.parameters.num_workers = int(sys.argv[5]) if len(sys.argv) > 5 else 2
    st = s.Solve(m)
    return s.StatusName(st), int(s.ObjectiveValue()) if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None, int(s.BestObjectiveBound())
n, k, r, tlim = map(int, sys.argv[1:5])
t = time.time(); cA = conjA_best(n, k, r) if n >= 2 * k + r else (None, None)
if n == 2 * k + r - 1:
    a = [(k - 1) // r + (1 if i < (k - 1) % r else 0) for i in range(r)]
    cB = math.comb(n, k) - math.prod(math.comb(2 * ai + 1, ai) for ai in a)
else: cB = None
lb = max(x for x in (cA[0], cB, math.comb(n, k) - math.comb(n - r, k)) if x is not None)
res = alpha_r(n, k, r, tlim, lb)
print(f"n={n} k={k} r={r} N={math.comb(n,k)} stars={math.comb(n,k)-math.comb(n-r,k)} conjA={cA} conjB={cB} alpha_r={res} ({time.time()-t:.0f}s)", flush=True)
