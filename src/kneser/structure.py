# Is there a maximum r-independent set of K_{n:k} NOT of the form in Conjecture A (n >= 2k+r) or B (n = 2k+r-1)
# of arXiv 2612.43430?  All labelled conjectured families of size alpha are forbidden by nogoods; CP-SAT then
# looks for another r-independent set of size alpha.  usage: struct.py n k r alpha tlimit workers
import sys, itertools, math
from ortools.sat.python import cp_model
n, k, r, alpha, tlim, W = map(int, sys.argv[1:7])
V = list(itertools.combinations(range(n), k)); idx = {v: i for i, v in enumerate(V)}
def set_partitions(elems, r):
    if r == 1: yield [list(elems)]; return
    if len(elems) < r: return
    first, rest = elems[0], elems[1:]
    # first element starts a block
    for sub in range(0, len(rest) + 1):
        for comb in itertools.combinations(rest, sub):
            remaining = [e for e in rest if e not in comb]
            for p in set_partitions(remaining, r - 1): yield [[first] + list(comb)] + p
fams = set()
if n >= 2 * k + r:
    for blocks in set_partitions(list(range(n)), r):
        choices = []
        for B in blocks:
            m = len(B); ch = []
            for z in B:
                for h in range(1, (m + 1) // 2 + 1): ch.append((set(B), m, z, h))
            choices.append(ch)
        for combo in itertools.product(*choices):
            F = frozenset(i for i, K in enumerate(V) if any(len(set(K) & B) >= m - h + 1 or (z in K and len(set(K) & B) >= h) for B, m, z, h in combo))
            if len(F) == alpha: fams.add(F)
elif n == 2 * k + r - 1:
    base = [(k - 1) // r + (1 if i < (k - 1) % r else 0) for i in range(r)]
    for a in set(itertools.permutations(base)):
        sizes = [2 * a[0] + 2] + [2 * ai + 1 for ai in a[1:]]
        for perm in itertools.permutations(range(n)):
            pass
            break
        # labelled ordered blocks: choose S1, then the rest as ordered blocks of given sizes (order irrelevant later)
        def ordered_blocks(elems, sizes):
            if not sizes: yield []; return
            for B in itertools.combinations(elems, sizes[0]):
                rest = [e for e in elems if e not in B]
                for p in ordered_blocks(rest, sizes[1:]): yield [list(B)] + p
        for blocks in ordered_blocks(list(range(n)), sizes):
            S1 = blocks[0]; a1 = a[0]
            pairs = []; seen = set()
            for T in itertools.combinations(S1, a1 + 1):
                Tc = tuple(sorted(set(S1) - set(T)))
                if T not in seen and Tc not in seen: pairs.append((T, Tc)); seen.add(T); seen.add(Tc)
            for pick in itertools.product(*[(0, 1) for _ in pairs]):
                H = set(p[s] for p, s in zip(pairs, pick))
                F = set()
                for i, K in enumerate(V):
                    Ks = set(K); t1 = tuple(sorted(Ks & set(S1)))
                    if len(t1) >= a1 + 2 or t1 in H: F.add(i); continue
                    if any(len(Ks & set(B)) >= ai + 1 for B, ai in zip(blocks[1:], a[1:])): F.add(i)
                if len(F) == alpha: fams.add(frozenset(F))
print(f"n={n} k={k} r={r} alpha={alpha}: {len(fams)} conjectured families of size alpha", flush=True)
m = cp_model.CpModel(); x = [[m.NewBoolVar('') for c in range(r)] for v in V]; y = [m.NewBoolVar('') for v in V]
for i in range(len(V)): m.Add(sum(x[i]) == y[i])
for i, u in enumerate(V):
    for j in range(i + 1, len(V)):
        if not set(u) & set(V[j]):
            for c in range(r): m.AddBoolOr([x[i][c].Not(), x[j][c].Not()])
m.Add(sum(y) == alpha)
for F in fams: m.AddBoolOr([y[i].Not() for i in F] + [y[i] for i in range(len(V)) if i not in F])
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tlim; s.parameters.num_workers = W
st = s.Solve(m); print("status", s.StatusName(st), flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    fam = [V[i] for i in range(len(V)) if s.Value(y[i])]
    cols = [[V[i] for i in range(len(V)) if s.Value(x[i][c])] for c in range(r)]
    print("FAMILY", fam); print("COLOURS", cols)
