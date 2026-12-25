"""Structured graph families at sizes far beyond exhaustive search.

Many conjectured inequalities hold on every small graph and fail only on large, regular structures: Cazenave
(arXiv 2611.03879) reports that 2,480 of 16,630 statements left open by a prover were false on large structured graphs, for
example R <= diam * mu1 on the complete binary tree with 255 vertices. `families(nmax)` yields (name, n, adj) for the
families below, with n up to nmax, as adjacency bitmasks (Python integers, so n is not limited to 64).

    python -m nontheorems graphcheck "R <= diam*mu1" --families 300
"""

def _graph(n, edges):
    adj = [0] * n
    for u, v in edges:
        if u != v: adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def path(n): return _graph(n, [(i, i + 1) for i in range(n - 1)])
def cycle(n): return _graph(n, [(i, (i + 1) % n) for i in range(n)])
def star(n): return _graph(n, [(0, i) for i in range(1, n)])
def complete(n): return _graph(n, [(i, j) for i in range(n) for j in range(i)])
def complete_bipartite(a, b): return _graph(a + b, [(i, a + j) for i in range(a) for j in range(b)])
def wheel(n): return _graph(n, [(0, i) for i in range(1, n)] + [(i, i % (n - 1) + 1) for i in range(1, n)])

def kary_tree(k, depth):
    n = (k ** (depth + 1) - 1) // (k - 1); return _graph(n, [((v - 1) // k, v) for v in range(1, n)])

def spider(legs, length):                                   # centre joined to `legs` paths of `length` vertices
    e, v = [], 1
    for _ in range(legs):
        prev = 0
        for _ in range(length): e.append((prev, v)); prev = v; v += 1
    return _graph(v, e)

def broom(handle, bristles):                                # path of `handle` vertices, star at the end
    e = [(i, i + 1) for i in range(handle - 1)] + [(handle - 1, handle + j) for j in range(bristles)]
    return _graph(handle + bristles, e)

def lollipop(k, tail):                                      # K_k with a pendant path
    e = [(i, j) for i in range(k) for j in range(i)] + [(k - 1 + i, k + i) for i in range(tail)]
    return _graph(k + tail, e)

def dumbbell(k, length):                                    # two copies of K_k joined by a path with `length` inner vertices
    e = [(i, j) for i in range(k) for j in range(i)] + [(k + i, k + j) for i in range(k) for j in range(i)]
    chain = [0] + [2 * k + i for i in range(length)] + [k]
    e += list(zip(chain, chain[1:]))
    return _graph(2 * k + length, e)

def grid(a, b): return _graph(a * b, [(i * b + j, i * b + j + 1) for i in range(a) for j in range(b - 1)] +
                              [(i * b + j, (i + 1) * b + j) for i in range(a - 1) for j in range(b)])
def hypercube(d): return _graph(1 << d, [(v, v ^ (1 << i)) for v in range(1 << d) for i in range(d) if v < v ^ (1 << i)])
def friendship(k): return _graph(2 * k + 1, [(0, i) for i in range(1, 2 * k + 1)] + [(2 * i - 1, 2 * i) for i in range(1, k + 1)])
def comet(k, tail): return broom(tail, k)
def complete_split(clique, indep): return _graph(clique + indep, [(i, j) for i in range(clique) for j in range(i)] +
                                                 [(i, clique + j) for i in range(clique) for j in range(indep)])

SMALL = (1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 50)            # parameter values for the dense two-parameter families

def families(nmax, nmin=4):
    """Yield (name, n, adj) for every family member with nmin <= n <= nmax. One-parameter families take every size;
    dense two-parameter families take one parameter from SMALL (plus the balanced case), so the count stays near 10^4."""
    def ok(n): return nmin <= n <= nmax
    for n in range(nmin, nmax + 1):
        for name, f in (("P", path), ("C", cycle), ("S", star), ("K", complete), ("W", wheel)):
            if name != "K" or n <= 60: yield f"{name}{n}", n, f(n)
    for a in range(1, nmax):
        for b in range(a, nmax - a + 1):
            if ok(a + b) and (a in SMALL or a == b): yield f"K{a},{b}", a + b, complete_bipartite(a, b)
    for k in range(2, 6):
        d = 1
        while ok_n := (k ** (d + 1) - 1) // (k - 1):
            if ok_n > nmax: break
            if ok(ok_n): yield f"T{k}^{d}", ok_n, kary_tree(k, d)
            d += 1
    for legs in range(3, nmax):
        for length in range(1, nmax):
            n = 1 + legs * length
            if n > nmax: break
            if ok(n): yield f"spider{legs}x{length}", n, spider(legs, length)
    for h in range(2, nmax):
        for b in (2, 3, 5, 10, 20, 40):
            if ok(h + b): yield f"broom{h}+{b}", h + b, broom(h, b)
    for k in (3, 4, 5, 6, 8, 10, 15, 20, 30):
        for t in range(1, nmax):
            if ok(k + t): yield f"lollipop{k}+{t}", k + t, lollipop(k, t)
            if ok(2 * k + t): yield f"dumbbell{k}+{t}", 2 * k + t, dumbbell(k, t)
    for a in range(2, nmax):
        for b in range(a, nmax // a + 1):
            if ok(a * b): yield f"grid{a}x{b}", a * b, grid(a, b)
    for d in range(2, 12):
        if ok(1 << d): yield f"Q{d}", 1 << d, hypercube(d)
    for k in range(2, nmax):
        if ok(2 * k + 1): yield f"F{k}", 2 * k + 1, friendship(k)
    for c in (2, 3, 4, 5, 6, 8, 10, 15, 20, 30):
        for i in range(1, nmax):
            if ok(c + i): yield f"split{c}+{i}", c + i, complete_split(c, i)
