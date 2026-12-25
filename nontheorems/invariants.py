"""Exact graph invariants by name, and a checker for conjectured relations between them.

    python -m nontheorems graphcheck "alpha <= n - nu" --orders 3-9 --connected
    python -m nontheorems graphcheck "gamma <= n/2" --orders 4-10 --connected --geng "-d1"

Invariants work on (n, adjacency bitmasks) as produced by nontheorems.graphs. All values are exact integers, used as
Fractions in expressions (so n/2 is exact), except those marked approximate (eigenvalues), which are floats: a violation
that involves them is reported as approximate and must be confirmed exactly (e.g. with sympy) before it counts."""
import ast, math, operator
from fractions import Fraction
from functools import lru_cache

def _bits(x):
    while x:
        b = x & -x; yield b.bit_length() - 1; x ^= b

def degrees(n, adj): return [bin(a).count("1") for a in adj]

def bfs(n, adj, s):
    d = [-1] * n; d[s] = 0; fr = 1 << s; seen = fr; k = 0
    while fr:
        k += 1; nf = 0
        for v in _bits(fr): nf |= adj[v]
        nf &= ~seen; seen |= nf
        for v in _bits(nf): d[v] = k
        fr = nf
    return d

def components(n, adj):
    seen, c = 0, 0
    for v in range(n):
        if not seen >> v & 1:
            c += 1; d = bfs(n, adj, v); seen |= sum(1 << u for u in range(n) if d[u] >= 0)
    return c

def ecc(n, adj):
    out = []
    for v in range(n):
        d = bfs(n, adj, v)
        out.append(math.inf if min(d) < 0 else max(d))
    return out

def max_clique(n, adj):
    best = 0
    def grow(r, P):
        nonlocal best
        if not P: best = max(best, r); return
        if r + bin(P).count("1") <= best: return
        for v in _bits(P):
            grow(r + 1, P & adj[v]); P &= ~(1 << v)
            if r + bin(P).count("1") <= best: return
    grow(0, (1 << n) - 1); return best

def complement(n, adj):
    full = (1 << n) - 1
    return [(full ^ adj[v]) & ~(1 << v) for v in range(n)]

def chromatic(n, adj):
    if n == 0: return 0
    for k in range(1, n + 1):
        col = [-1] * n
        order = sorted(range(n), key=lambda v: -bin(adj[v]).count("1"))
        def place(i):
            if i == n: return True
            v = order[i]; used = {col[u] for u in _bits(adj[v]) if col[u] >= 0}
            for c in range(min(k, max(col) + 2)):
                if c not in used:
                    col[v] = c
                    if place(i + 1): return True
            col[v] = -1; return False
        if place(0): return k

def domination(n, adj, independent=False, total=False):
    from itertools import combinations
    full = (1 << n) - 1
    closed = [adj[v] | (1 << v) for v in range(n)]
    for k in range(1, n + 1):
        for S in combinations(range(n), k):
            cov = 0
            for v in S: cov |= adj[v] if total else closed[v]
            if cov != full: continue
            if independent and any(adj[u] >> v & 1 for u in S for v in S): continue
            return k
    return math.inf

def matching(n, adj):
    import networkx as nx
    from .graphs import to_networkx
    return len(nx.max_weight_matching(to_networkx(n, adj), maxcardinality=True))

def girth(n, adj):
    best = math.inf
    for s in range(n):
        d = [-1] * n; par = [-1] * n; d[s] = 0; q = [s]
        for v in q:
            for u in _bits(adj[v]):
                if d[u] < 0: d[u] = d[v] + 1; par[u] = v; q.append(u)
                elif par[v] != u: best = min(best, d[u] + d[v] + 1)
    return best

def triangles(n, adj): return sum(bin(adj[u] & adj[v]).count("1") for u in range(n) for v in _bits(adj[u]) if v > u) // 3

def vertex_connectivity(n, adj):
    import networkx as nx
    from .graphs import to_networkx
    return nx.node_connectivity(to_networkx(n, adj)) if n > 1 else 0

def eigen(n, adj):
    import numpy as np
    A = np.array([[adj[i] >> j & 1 for j in range(n)] for i in range(n)], dtype=float)
    return sorted(np.linalg.eigvalsh(A))

def laplacian_eigs(n, adj, normalized=False):
    import numpy as np
    A = np.array([[adj[i] >> j & 1 for j in range(n)] for i in range(n)], dtype=float); d = A.sum(1)
    if not normalized:
        return sorted(np.linalg.eigvalsh(np.diag(d) - A))
    inv = np.where(d > 0, 1 / np.sqrt(np.where(d > 0, d, 1)), 0.0)
    return sorted(np.linalg.eigvalsh(np.diag((d > 0).astype(float)) - inv[:, None] * A * inv[None, :]))

def randic(n, adj):
    d = degrees(n, adj); return sum(1 / math.sqrt(d[u] * d[v]) for u in range(n) for v in _bits(adj[u]) if v > u)

def laplacian_energy(n, adj):
    m2 = sum(degrees(n, adj)) / n; return sum(abs(x - m2) for x in laplacian_eigs(n, adj))

# name: (function of (n, adj), exact?, description)
INVARIANTS = {
    "n": (lambda n, a: n, True, "order"),
    "m": (lambda n, a: sum(degrees(n, a)) // 2, True, "size (edges)"),
    "delta": (lambda n, a: min(degrees(n, a)), True, "minimum degree"),
    "Delta": (lambda n, a: max(degrees(n, a)), True, "maximum degree"),
    "dbar": (lambda n, a: Fraction(sum(degrees(n, a)), n), True, "average degree"),
    "alpha": (lambda n, a: max_clique(n, complement(n, a)), True, "independence number"),
    "omega": (max_clique, True, "clique number"),
    "chi": (chromatic, True, "chromatic number"),
    "gamma": (domination, True, "domination number"),
    "i": (lambda n, a: domination(n, a, independent=True), True, "independent domination number"),
    "gamma_t": (lambda n, a: domination(n, a, total=True), True, "total domination number"),
    "nu": (matching, True, "matching number"),
    "diam": (lambda n, a: max(ecc(n, a)), True, "diameter"),
    "rad": (lambda n, a: min(ecc(n, a)), True, "radius"),
    "girth": (girth, True, "girth (inf if acyclic)"),
    "t": (triangles, True, "number of triangles"),
    "c": (components, True, "number of components"),
    "kappa": (vertex_connectivity, True, "vertex connectivity"),
    "W": (lambda n, a: sum(sum(bfs(n, a, v)) for v in range(n)) // 2, True, "Wiener index (connected graphs)"),
    "lambda1": (lambda n, a: eigen(n, a)[-1], False, "largest adjacency eigenvalue (approximate)"),
    "lambdan": (lambda n, a: eigen(n, a)[0], False, "smallest adjacency eigenvalue (approximate)"),
    "mu2": (lambda n, a: laplacian_eigs(n, a)[1], False, "algebraic connectivity (approximate)"),
    "mu2c": (lambda n, a: laplacian_eigs(n, complement(n, a))[1], False, "algebraic connectivity of the complement (approximate)"),
    "nl2": (lambda n, a: laplacian_eigs(n, a, True)[1], False, "second smallest normalized Laplacian eigenvalue (approximate)"),
    "nl2c": (lambda n, a: laplacian_eigs(n, complement(n, a), True)[1], False, "nl2 of the complement (approximate)"),
    "mu1": (lambda n, a: laplacian_eigs(n, a)[-1], False, "largest Laplacian eigenvalue (approximate)"),
    "R": (lambda n, a: randic(n, a), False, "Randic index, sum over edges of 1/sqrt(d(u)d(v)) (approximate)"),
    "E": (lambda n, a: sum(abs(x) for x in eigen(n, a)), False, "energy, sum of |adjacency eigenvalues| (approximate)"),
    "LE": (lambda n, a: laplacian_energy(n, a), False, "Laplacian energy, sum of |mu_i - 2m/n| (approximate)"),
}
FUNCS = {"min": min, "max": max, "floor": math.floor, "ceil": math.ceil, "sqrt": math.sqrt, "log": math.log, "abs": abs}
_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow,
        ast.USub: operator.neg, ast.Lt: operator.lt, ast.LtE: operator.le, ast.Gt: operator.gt, ast.GtE: operator.ge, ast.Eq: operator.eq, ast.NotEq: operator.ne}

def names_in(expr):
    return sorted({x.id for x in ast.walk(ast.parse(expr, mode="eval")) if isinstance(x, ast.Name) and x.id not in FUNCS})

_TOL = {ast.Lt: lambda a, b, e: a < b + e, ast.LtE: lambda a, b, e: a <= b + e, ast.Gt: lambda a, b, e: a + e > b,
        ast.GtE: lambda a, b, e: a + e >= b, ast.Eq: lambda a, b, e: abs(a - b) <= e, ast.NotEq: lambda a, b, e: abs(a - b) > e}

def evaluate(expr, env, tol=1e-9):
    """Evaluate a comparison like 'alpha <= n - nu' safely (numbers, invariant names, + - * / **, min/max/floor/ceil/sqrt/log/abs, and/or).
    When either side of a comparison is a float (approximate invariants, sqrt, log), the comparison allows a relative tolerance
    tol, so exact equality cases such as R = rad + sqrt(2) - 3/2 on even paths are not reported as violations."""
    def ev(x):
        if isinstance(x, ast.Expression): return ev(x.body)
        if isinstance(x, ast.Constant): return Fraction(x.value) if isinstance(x.value, int) else x.value
        if isinstance(x, ast.Name): return env[x.id]
        if isinstance(x, ast.BinOp): return _OPS[type(x.op)](ev(x.left), ev(x.right))
        if isinstance(x, ast.UnaryOp): return _OPS[type(x.op)](ev(x.operand))
        if isinstance(x, ast.Call) and isinstance(x.func, ast.Name) and x.func.id in FUNCS: return FUNCS[x.func.id](*[ev(a) for a in x.args])
        if isinstance(x, ast.Compare):
            left = ev(x.left)
            for op, r in zip(x.ops, x.comparators):
                right = ev(r)
                if isinstance(left, float) or isinstance(right, float):
                    e = tol * (1 + abs(float(left)) + abs(float(right)))
                    if not _TOL[type(op)](float(left), float(right), e): return False
                elif not _OPS[type(op)](left, right): return False
                left = right
            return True
        if isinstance(x, ast.BoolOp):
            vals = [ev(v) for v in x.values]; return all(vals) if isinstance(x.op, ast.And) else any(vals)
        raise ValueError(f"not allowed in a conjecture: {ast.dump(x)[:60]}")
    return ev(ast.parse(expr, mode="eval"))

def values(expr, n, adj):
    return {k: (INVARIANTS[k][0](n, adj) if k in INVARIANTS else None) for k in names_in(expr)}

def violates(expr, n, adj):
    """Top-level predicate for nontheorems.graphs.search: True if the graph is a counterexample to expr."""
    env = values(expr, n, adj)
    if any(v is None for v in env.values()):
        raise KeyError(f"unknown invariant in {expr}: {[k for k, v in env.items() if v is None]}; known: {sorted(INVARIANTS)}")
    try:
        return not evaluate(expr, env)
    except (ZeroDivisionError, ValueError, OverflowError):
        return False

def margin_function(expr):
    """For 'L <= R' (or <, >=, >) return a function of (n, adj) giving how far the graph is from violating it:
    positive means a counterexample. Used to optimise beyond exhaustive sizes (Wagner, arXiv 2104.14516)."""
    tree = ast.parse(expr, mode="eval").body
    if not (isinstance(tree, ast.Compare) and len(tree.ops) == 1):
        raise ValueError("optimisation needs a single comparison, like 'L <= R'")
    L, R = ast.unparse(tree.left), ast.unparse(tree.comparators[0]); op = type(tree.ops[0])
    sign = 1 if op in (ast.LtE, ast.Lt) else -1
    strict = op in (ast.Lt, ast.Gt)
    def margin(n, adj):
        env = values(expr, n, adj)
        try:
            d = float(evaluate(L, env) - evaluate(R, env)) * sign
        except (ZeroDivisionError, ValueError, TypeError, OverflowError):
            return -math.inf
        return d + (1e-9 if strict else 0.0)
    return margin

def optimise(expr, n, steps=20000, seed=0, connected=True, start_p=0.3, log=None):
    """Simulated annealing over graphs on n vertices by edge flips, maximising the margin of expr.
    Returns (best margin, graph6). A positive margin is a candidate counterexample, still to be checked exactly."""
    import random
    from .anneal import anneal
    from .graphs import to_graph6
    rng = random.Random(seed); mf = margin_function(expr)
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < start_p: adj[i] |= 1 << j; adj[j] |= 1 << i
    if connected:
        for i in range(n - 1): adj[i] |= 1 << (i + 1); adj[i + 1] |= 1 << i
    def score(state):
        if connected and components(n, list(state)) > 1: return -math.inf
        return mf(n, list(state))
    def nb(state, r):
        s = list(state); i, j = r.sample(range(n), 2); s[i] ^= 1 << j; s[j] ^= 1 << i; return tuple(s)
    best, v = anneal(tuple(adj), score, nb, steps=steps, t0=1.0, t1=0.01, seed=seed, log=log)
    return v, to_graph6(n, list(best))
