"""Hamilton path s -> t by SAT (CaDiCaL). Arc variables x[u,v]; exactly one out-arc for v != t, none for t; exactly one
in-arc for v != s, none for s; order-encoded positions o[v][i] = [pos(v) >= i] with x[u,v] -> (o[u][i] <-> o[v][i+1]),
pos(s) = 0, pos(t) = n - 1. A model is decoded into a path and checked.
Usage: hpsat.py edgefile name t1 t2 ...   (s = 0)"""
import sys, subprocess, tempfile, os, itertools
def load(f, name):
    for l in open(f):
        t = l.split()
        if t[0] == name:
            n = int(t[1]); e = list(map(int, t[3:])); adj = [[] for _ in range(n)]
            for u, v in zip(e[::2], e[1::2]): adj[u].append(v); adj[v].append(u)
            return n, adj
def solve(n, adj, s, t):
    var = {}; cl = []
    def V(k):
        if k not in var: var[k] = len(var) + 1
        return var[k]
    def exactly_one(lits):
        cl.append(lits[:])
        for a, b in itertools.combinations(lits, 2): cl.append([-a, -b])
    for v in range(n):
        outs = [V(('x', v, w)) for w in adj[v]]; ins = [V(('x', w, v)) for w in adj[v]]
        if v == t: cl.extend([[-a] for a in outs])
        else: exactly_one(outs)
        if v == s: cl.extend([[-a] for a in ins])
        else: exactly_one(ins)
    O = lambda v, i: V(('o', v, i))   # pos(v) >= i, i = 1 .. n-1
    for v in range(n):
        for i in range(1, n - 1): cl.append([-O(v, i + 1), O(v, i)])
    for i in range(1, n): cl.append([-O(s, i)]); cl.append([O(t, i)])
    for u in range(n):
        for v in adj[u]:
            x = V(('x', u, v))
            # pos(v) = pos(u) + 1:  o[v][1] true; o[v][i+1] <-> o[u][i]
            cl.append([-x, O(v, 1)])
            for i in range(1, n - 1):
                cl.append([-x, -O(u, i), O(v, i + 1)]); cl.append([-x, O(u, i), -O(v, i + 1)])
            cl.append([-x, -O(u, n - 1)])
    fd, fn = tempfile.mkstemp(suffix='.cnf'); 
    with os.fdopen(fd, 'w') as f:
        f.write(f'p cnf {len(var)} {len(cl)}\n'); f.write(''.join(' '.join(map(str, c)) + ' 0\n' for c in cl))
    o = subprocess.run(['cadical', '-q', fn], capture_output=True, text=True).stdout; os.unlink(fn)
    if 's UNSATISFIABLE' in o: return 'NONE', None
    if 's SATISFIABLE' not in o: return 'ERR', None
    true = {int(x) for l in o.splitlines() if l.startswith('v') for x in l.split()[1:] if int(x) > 0}
    succ = {}
    for k, i in var.items():
        if k[0] == 'x' and i in true: succ[k[1]] = k[2]
    p = [s]
    while p[-1] in succ and len(p) <= n: p.append(succ[p[-1]])
    ok = len(p) == n and p[-1] == t and len(set(p)) == n and all(p[i + 1] in adj[p[i]] for i in range(n - 1))
    return ('PATH' if ok else 'BADMODEL'), p
def parse(line):
    t = line.split(); n = int(t[1]); e = list(map(int, t[3:])); adj = [[] for _ in range(n)]
    for u, v in zip(e[::2], e[1::2]): adj[u].append(v); adj[v].append(u)
    return n, adj
