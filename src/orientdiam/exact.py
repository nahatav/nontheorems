"""Exact check for graphs that src/orientdiam/heur.c left open.  For each "OPEN g6 B" line: is there a strong orientation
of diameter <= D?  SAT (cadical) for D = B, B-1, ... down to the optimum; a SAT answer is decoded and its diameter
recomputed by BFS.  Also tests Hamiltonicity (bitmask DP).  usage: exact.py < open.txt   (run where cadical is on PATH)"""
import sys, subprocess, tempfile, os
def g6(s):
    n = ord(s[0]) - 63; bits = []
    for ch in s[1:]: bits += [(ord(ch) - 63) >> (5 - i) & 1 for i in range(6)]
    E, k = [], 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: E.append((i, j))
            k += 1
    return n, E
def hamiltonian(n, E):
    A = [0] * n
    for u, v in E: A[u] |= 1 << v; A[v] |= 1 << u
    R = [0] * (1 << n); R[1] = 1                      # R[S] = set of end vertices of paths from 0 covering S
    for S in range(1, 1 << n):
        if not S & 1 or not R[S]: continue
        for v in range(n):
            if R[S] >> v & 1:
                for w in range(n):
                    if A[v] >> w & 1 and not S >> w & 1: R[S | 1 << w] |= 1 << w
    return any(R[(1 << n) - 1] >> v & 1 and A[v] & 1 for v in range(1, n))
def diameter(n, arcs):
    out = [[] for _ in range(n)]
    for u, v in arcs: out[u].append(v)
    dm = 0
    for s in range(n):
        d = {s: 0}; q = [s]
        for x in q:
            for y in out[x]:
                if y not in d: d[y] = d[x] + 1; q.append(y)
        if len(d) < n: return None
        dm = max(dm, max(d.values()))
    return dm
def solve(n, E, D):
    nv = [0]; new = lambda: (nv.__setitem__(0, nv[0] + 1), nv[0])[1]
    x = {e: new() for e in E}                         # x[(u,v)] true: arc u->v, false: v->u
    arc = lambda a, b: x[(a, b)] if (a, b) in x else -x[(b, a)]
    nb = [[] for _ in range(n)]
    for u, v in E: nb[u].append(v); nb[v].append(u)
    r = {}; cl = []
    for s in range(n):
        for t in range(1, D + 1):
            for v in range(n):
                if v == s: continue
                r[s, v, t] = new()
                ors = [r[s, v, t - 1]] if t > 1 else []
                for w in nb[v]:
                    if w == s:
                        ors.append(arc(s, v))
                    elif t > 1:
                        a = new(); cl += [[-a, r[s, w, t - 1]], [-a, arc(w, v)]]; ors.append(a)
                cl.append([-r[s, v, t]] + ors)
            for v in range(n):
                pass
        for v in range(n):
            if v != s: cl.append([r[s, v, D]])
    with tempfile.NamedTemporaryFile('w', suffix='.cnf', delete=False) as f:
        f.write(f"p cnf {nv[0]} {len(cl)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in cl)); fn = f.name
    o = subprocess.run(['cadical', '-q', fn], capture_output=True, text=True).stdout; os.unlink(fn)
    if 's UNSATISFIABLE' in o: return None
    assert 's SATISFIABLE' in o, o[:200]
    val = {abs(int(t)): int(t) > 0 for l in o.split('\n') if l.startswith('v') for t in l.split()[1:] if t != '0'}
    return [(u, v) if val[x[(u, v)]] else (v, u) for u, v in E]
for line in sys.stdin:
    t = line.split()
    if not t or t[0] != 'OPEN': continue
    s, B = t[1], int(t[2]); n, E = g6(s); ham = hamiltonian(n, E)
    D, best = B, None
    while D >= 1:
        o = solve(n, E, D)
        if o is None: break
        dm = diameter(n, o); assert dm is not None and dm <= D, (s, D, dm); best, D = dm, dm - 1
    od = best if best is not None else f">{B}"
    print(f"{s} n={n} m={len(E)} B={B} od={od} hamiltonian={ham}" + ("  COUNTEREXAMPLE CANDIDATE" if best is None and ham else ""), flush=True)
